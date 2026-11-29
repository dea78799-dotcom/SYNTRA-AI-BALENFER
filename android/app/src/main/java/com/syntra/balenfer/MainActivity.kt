package com.syntra.balenfer

import android.app.Activity
import android.os.Bundle
import android.view.View
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.EditText
import android.widget.ScrollView
import android.widget.Spinner
import android.widget.TextView
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.io.IOException
import java.io.InputStream
import java.net.HttpURLConnection
import java.net.URI
import java.net.URL
import java.util.concurrent.Executors

class MainActivity : Activity() {
    private val executor = Executors.newSingleThreadExecutor()
    private val session = ChatSession()

    private lateinit var messages: TextView
    private lateinit var status: TextView
    private lateinit var input: EditText
    private lateinit var sendButton: Button
    private lateinit var newChatButton: Button
    private lateinit var modeSpinner: Spinner
    private lateinit var chatScroll: ScrollView

    private var requestInFlight = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        messages = findViewById(R.id.chat_messages)
        status = findViewById(R.id.status_text)
        input = findViewById(R.id.message_input)
        sendButton = findViewById(R.id.send_button)
        newChatButton = findViewById(R.id.new_chat_button)
        modeSpinner = findViewById(R.id.mode_spinner)
        chatScroll = findViewById(R.id.chat_scroll)

        ArrayAdapter.createFromResource(
            this,
            R.array.chat_modes,
            android.R.layout.simple_spinner_item
        ).also { adapter ->
            adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item)
            modeSpinner.adapter = adapter
        }

        sendButton.setOnClickListener { sendMessage() }
        newChatButton.setOnClickListener { resetConversation() }
    }

    private fun sendMessage() {
        if (requestInFlight) return

        val message = input.text.toString().trim()
        if (message.isEmpty()) {
            status.text = "Hãy nhập tin nhắn trước khi gửi."
            return
        }
        if (message.length > MAX_MESSAGE_LENGTH) {
            status.text = "Tin nhắn vượt quá giới hạn 4.000 ký tự."
            return
        }

        val selectedMode = when (modeSpinner.selectedItemPosition) {
            1 -> "coding"
            2 -> "study"
            else -> "general"
        }
        val currentSessionId = session.id

        appendMessage("Bạn", message)
        input.text.clear()
        setBusy(true)
        status.text = "Đang gửi tới máy chủ..."

        executor.execute {
            try {
                val result = requestChat(message, selectedMode, currentSessionId)
                runOnUiThread {
                    if (isFinishing || isDestroyed) return@runOnUiThread
                    session.updateFromResponse(result.sessionId)
                    appendMessage("BALENFER · ${result.provider}", result.reply)
                    status.text = if (result.demo) {
                        "Demo Provider · Phản hồi mô phỏng, chưa phải AI thật"
                    } else {
                        "Provider: ${result.provider}"
                    }
                    setBusy(false)
                }
            } catch (error: Exception) {
                runOnUiThread {
                    if (isFinishing || isDestroyed) return@runOnUiThread
                    appendMessage(
                        "Thông báo",
                        error.message ?: "Không thể kết nối máy chủ. Hãy kiểm tra cấu hình API."
                    )
                    status.text = "Kết nối thất bại"
                    setBusy(false)
                }
            }
        }
    }

    private fun requestChat(message: String, mode: String, sessionId: String?): ChatResult {
        val configuredBase = BuildConfig.API_BASE_URL.trim()
        val baseUri = try {
            URI(configuredBase)
        } catch (_: Exception) {
            throw IOException("Địa chỉ API chưa hợp lệ. Hãy cấu hình SYNTRA_API_BASE_URL.")
        }

        val apiScheme = baseUri.scheme.orEmpty()
        val apiHost = baseUri.host.orEmpty()
        if (!apiScheme.equals("https", ignoreCase = true) ||
            apiHost.isBlank() ||
            baseUri.userInfo != null ||
            baseUri.query != null ||
            baseUri.fragment != null ||
            apiHost.endsWith(".invalid", ignoreCase = true)
        ) {
            throw IOException("Chưa cấu hình API HTTPS thật. Backend hiện chưa được triển khai.")
        }

        val endpoint = URL("${configuredBase.trimEnd('/')}/api/v1/chat")
        val payload = JSONObject()
            .put("message", message)
            .put("mode", mode)
        if (sessionId != null) payload.put("session_id", sessionId)

        val connection = (endpoint.openConnection() as HttpURLConnection).apply {
            requestMethod = "POST"
            connectTimeout = CONNECT_TIMEOUT_MS
            readTimeout = READ_TIMEOUT_MS
            doOutput = true
            instanceFollowRedirects = false
            setRequestProperty("Content-Type", "application/json; charset=utf-8")
            setRequestProperty("Accept", "application/json")
        }

        try {
            connection.outputStream.use { stream ->
                stream.write(payload.toString().toByteArray(Charsets.UTF_8))
            }

            val statusCode = connection.responseCode
            val responseStream = if (statusCode in 200..299) {
                connection.inputStream
            } else {
                connection.errorStream
            }
            val responseBody = responseStream?.use { readLimited(it) }.orEmpty()

            if (statusCode !in 200..299) {
                throw IOException("Máy chủ trả về HTTP $statusCode.")
            }

            val json = try {
                JSONObject(responseBody)
            } catch (_: Exception) {
                throw IOException("Máy chủ trả về dữ liệu không hợp lệ.")
            }

            val reply = json.optString("reply").trim()
            val provider = json.optString("provider", "unknown")
            val sessionIdResponse = json.optString("session_id")
            val demo = json.optBoolean("demo", true)

            if (reply.isEmpty() || sessionIdResponse.isEmpty()) {
                throw IOException("Phản hồi máy chủ thiếu trường bắt buộc.")
            }

            try {
                java.util.UUID.fromString(sessionIdResponse)
            } catch (_: IllegalArgumentException) {
                throw IOException("Mã phiên do máy chủ trả về không hợp lệ.")
            }

            return ChatResult(reply, provider, demo, sessionIdResponse)
        } finally {
            connection.disconnect()
        }
    }

    private fun readLimited(stream: InputStream): String {
        val output = ByteArrayOutputStream()
        val buffer = ByteArray(4096)
        while (true) {
            val count = stream.read(buffer)
            if (count < 0) break
            if (output.size() + count > MAX_RESPONSE_BYTES) {
                throw IOException("Phản hồi máy chủ vượt quá giới hạn cho phép.")
            }
            output.write(buffer, 0, count)
        }
        return output.toString(Charsets.UTF_8.name())
    }

    private fun appendMessage(speaker: String, text: String) {
        messages.append("\n\n$speaker:\n$text")
        chatScroll.post { chatScroll.fullScroll(View.FOCUS_DOWN) }
    }

    private fun setBusy(busy: Boolean) {
        requestInFlight = busy
        sendButton.isEnabled = !busy
        newChatButton.isEnabled = !busy
        modeSpinner.isEnabled = !busy
        input.isEnabled = !busy
        sendButton.text = if (busy) "Đang gửi..." else getString(R.string.send)
    }

    private fun resetConversation() {
        if (requestInFlight) return
        session.reset()
        messages.text = "Cuộc trò chuyện mới đã sẵn sàng."
        status.text = getString(R.string.demo_notice)
        input.text.clear()
        modeSpinner.setSelection(0)
    }

    override fun onDestroy() {
        executor.shutdownNow()
        super.onDestroy()
    }

    private data class ChatResult(
        val reply: String,
        val provider: String,
        val demo: Boolean,
        val sessionId: String
    )

    companion object {
        private const val MAX_MESSAGE_LENGTH = 4000
        private const val MAX_RESPONSE_BYTES = 65536
        private const val CONNECT_TIMEOUT_MS = 15000
        private const val READ_TIMEOUT_MS = 30000
    }
}
