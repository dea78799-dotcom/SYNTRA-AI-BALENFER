package com.syntra.balenfer

import java.util.UUID

/** Holds only the active correlation ID in memory; it is not authentication. */
internal class ChatSession {
    var id: String? = null
        private set

    fun updateFromResponse(value: String) {
        id = UUID.fromString(value).toString()
    }

    fun reset() {
        id = null
    }
}
