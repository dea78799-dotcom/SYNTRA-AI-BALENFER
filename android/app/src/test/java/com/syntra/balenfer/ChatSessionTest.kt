package com.syntra.balenfer

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test
import java.util.UUID

class ChatSessionTest {
    @Test
    fun startsWithoutSession() {
        assertNull(ChatSession().id)
    }

    @Test
    fun acceptsServerUuid() {
        val session = ChatSession()
        val id = UUID.randomUUID().toString()

        session.updateFromResponse(id)

        assertEquals(id, session.id)
    }

    @Test(expected = IllegalArgumentException::class)
    fun rejectsMalformedSessionId() {
        ChatSession().updateFromResponse("not-a-uuid")
    }

    @Test
    fun resetClearsSession() {
        val session = ChatSession()
        session.updateFromResponse(UUID.randomUUID().toString())

        session.reset()

        assertNull(session.id)
    }
}
