
const API_BASE_URL = "http://127.0.0.1:8000";

// Application state
let sessionId = null;
let isSending = false;
let isDeleting = false;

// HTML elements
const chatMessages = document.getElementById("chat-messages");
const messageInput = document.getElementById("message-input");
const sendButton = document.getElementById("send-btn");
const newChatButton = document.getElementById("new-chat-btn");
const conversationList = document.getElementById("conversation-list");


// Display a message safely
function addMessage(content, sender, showRegenerate = false) {
    const element = document.createElement("div");

    element.classList.add("message");
    element.classList.add(
        sender === "user" ? "user-message" : "bot-message"
    );

    if (sender === "user") {
        element.textContent = content;
    } else {
        const messageContent = document.createElement("div");
        messageContent.className = "message-content";

        if (
            typeof marked !== "undefined" &&
            typeof DOMPurify !== "undefined"
        ) {
            messageContent.innerHTML =
                DOMPurify.sanitize(marked.parse(content));
        } else {
            messageContent.textContent = content;
        }

        // Message action buttons
        const actions = document.createElement("div");
        actions.className = "message-actions";

        // Copy button
        const copyButton = document.createElement("button");
        copyButton.className = "copy-response-btn";
        copyButton.textContent = "📋 Copy";
        copyButton.type = "button";

        copyButton.addEventListener("click", async () => {
            try {
                await navigator.clipboard.writeText(content);

                copyButton.textContent = "✓ Copied";

                setTimeout(() => {
                    copyButton.textContent = "📋 Copy";
                }, 2000);

            } catch (error) {
                console.error("Copy failed:", error);
                copyButton.textContent = "Copy failed";
            }
        });

        actions.appendChild(copyButton);

        // Regenerate button
        if (showRegenerate) {
            const regenerateButton = document.createElement("button");

            regenerateButton.className = "regenerate-response-btn";
            regenerateButton.textContent = "↻ Regenerate";
            regenerateButton.type = "button";

            regenerateButton.addEventListener("click", () => {
                regenerateResponse(element, regenerateButton);
            });

            actions.appendChild(regenerateButton);
        }

        element.append(messageContent, actions);
    }

    chatMessages.appendChild(element);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return element;
}


// Show welcome screen
function showWelcomeScreen() {
    chatMessages.replaceChildren();

    const welcome = document.createElement("div");
    welcome.className = "welcome-screen";
    welcome.id = "welcome-screen";

    const icon = document.createElement("div");
    icon.className = "welcome-icon";
    icon.textContent = "✦";

    const heading = document.createElement("h1");
    heading.textContent = "How can I help you today?";

    const paragraph = document.createElement("p");
    paragraph.textContent =
        "Ask questions, explore ideas, learn something new or create something amazing.";

    welcome.append(icon, heading, paragraph);
    chatMessages.appendChild(welcome);
}


// Display loading indicator
function showLoading() {
    const loading = document.createElement("div");

    loading.className = "loading-message";
    loading.textContent = "✦ Thinking...";

    chatMessages.appendChild(loading);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return loading;
}


// Load conversation history
async function loadConversationHistory() {
    try {
        const response = await fetch(
            `${API_BASE_URL}/chat/history`
        );

        if (!response.ok) {
            throw new Error("Unable to load conversation history.");
        }

        const conversations = await response.json();

        conversationList.replaceChildren();

        if (conversations.length === 0) {
            const empty = document.createElement("p");
            empty.className = "history-empty";
            empty.textContent = "No conversations yet";

            conversationList.appendChild(empty);
            return;
        }

        conversations.forEach((conversation) => {
            const item = document.createElement("div");
            item.className = "conversation-item";

            if (conversation.session_id === sessionId) {
                item.classList.add("active");
            }

            // Conversation title
            const title = document.createElement("button");
            title.className = "conversation-title";
            title.textContent =
                conversation.title || "New conversation";
            title.title = conversation.title || "New conversation";

            title.addEventListener("click", () => {
                openConversation(conversation.session_id);
            });

            // Delete button
            const deleteButton = document.createElement("button");
            deleteButton.className = "delete-conversation-btn";
            deleteButton.textContent = "🗑";
            deleteButton.title = "Delete conversation";
            deleteButton.setAttribute(
                "aria-label",
                "Delete conversation"
            );

            deleteButton.addEventListener("click", (event) => {
                event.stopPropagation();
                deleteConversation(conversation.session_id);
            });

            item.append(title, deleteButton);
            conversationList.appendChild(item);
        });

    } catch (error) {
        console.error("History error:", error);

        conversationList.replaceChildren();

        const errorMessage = document.createElement("p");
        errorMessage.className = "history-empty";
        errorMessage.textContent = "Unable to load history.";

        conversationList.appendChild(errorMessage);
    }
}


// Create a new conversation session
async function createConversationSession() {
    const response = await fetch(
        `${API_BASE_URL}/chat/start`,
        {
            method: "POST"
        }
    );

    if (!response.ok) {
        throw new Error("Could not start a conversation.");
    }

    const data = await response.json();

    sessionId = data.session_id;

    return sessionId;
}


// Start a new conversation
async function startNewConversation() {
    if (isSending || isDeleting) {
        return;
    }

    try {
        await createConversationSession();

        showWelcomeScreen();

        messageInput.value = "";
        messageInput.style.height = "auto";
        messageInput.focus();

        await loadConversationHistory();

    } catch (error) {
        console.error("New conversation error:", error);

        addMessage(
            "Unable to start a conversation. Please check whether the backend is running.",
            "bot"
        );
    }
}


// Open an existing conversation
async function openConversation(id) {
    if (isSending || isDeleting) {
        return;
    }

    try {
        const response = await fetch(
            `${API_BASE_URL}/chat/history/${encodeURIComponent(id)}`
        );

        if (!response.ok) {
            throw new Error("Could not retrieve this conversation.");
        }

        const data = await response.json();

        sessionId = data.session_id;

        chatMessages.replaceChildren();

        const messages = Array.isArray(data.messages)
            ? data.messages
            : [];

        if (messages.length === 0) {
            showWelcomeScreen();
        } else {
            // Find the latest assistant response
            const lastAssistantIndex = messages.reduce(
                (lastIndex, message, index) =>
                    message.role === "assistant"
                        ? index
                        : lastIndex,
                -1
            );

            messages.forEach((message, index) => {
                addMessage(
                    message.content,
                    message.role === "user" ? "user" : "bot",
                    index === lastAssistantIndex
                );
            });
        }

        messageInput.value = "";
        messageInput.style.height = "auto";

        await loadConversationHistory();

        messageInput.focus();

    } catch (error) {
        console.error("Open conversation error:", error);

        addMessage(
            "Unable to open this conversation. Please try again.",
            "bot"
        );
    }
}


// Delete an individual conversation
async function deleteConversation(id) {
    if (isSending || isDeleting) {
        return;
    }

    const confirmed = confirm(
        "Are you sure you want to delete this conversation? This action cannot be undone."
    );

    if (!confirmed) {
        return;
    }

    isDeleting = true;

    try {
        const response = await fetch(
            `${API_BASE_URL}/chat/history/${encodeURIComponent(id)}`,
            {
                method: "DELETE"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Unable to delete conversation."
            );
        }

        if (sessionId === id) {
            sessionId = null;
            showWelcomeScreen();

            messageInput.value = "";
            messageInput.style.height = "auto";
        }

        await loadConversationHistory();

    } catch (error) {
        console.error("Delete conversation error:", error);

        alert(
            error.message || "Unable to delete conversation."
        );

    } finally {
        isDeleting = false;
    }
}


// Regenerate the latest AI response
async function regenerateResponse(messageElement, button) {
    if (isSending || isDeleting || !sessionId) {
        return;
    }

    isSending = true;
    button.disabled = true;
    button.textContent = "↻ Regenerating...";

    try {
        const response = await fetch(
            `${API_BASE_URL}/chat/regenerate/${encodeURIComponent(sessionId)}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Regeneration failed."
            );
        }

        messageElement.remove();

        addMessage(data.response, "bot", true);

    } catch (error) {
        console.error("Regeneration error:", error);

        alert(
            error.message || "Unable to regenerate response."
        );

        button.disabled = false;
        button.textContent = "↻ Regenerate";

    } finally {
        isSending = false;

        await loadConversationHistory();

        messageInput.focus();
    }
}


// Send a message to Gemini
async function sendMessage() {
    const message = messageInput.value.trim();

    if (!message || isSending || isDeleting) {
        return;
    }

    isSending = true;
    sendButton.disabled = true;

    const welcome = document.getElementById("welcome-screen");

    if (welcome) {
        welcome.remove();
    }

    addMessage(message, "user");

    messageInput.value = "";
    messageInput.style.height = "auto";

    const loading = showLoading();

    try {
        if (!sessionId) {
            await createConversationSession();
        }

        const response = await fetch(
            `${API_BASE_URL}/chat/message`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    session_id: sessionId,
                    message: message
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Something went wrong."
            );
        }

        loading.remove();

        addMessage(data.response, "bot", true);

    } catch (error) {
        loading.remove();

        console.error("Send message error:", error);

        addMessage(
            "Sorry, I couldn't generate a response. Please try again.",
            "bot"
        );

    } finally {
        isSending = false;
        sendButton.disabled = false;

        await loadConversationHistory();

        messageInput.focus();
    }
}


// Send button
sendButton.addEventListener("click", sendMessage);


// Enter to send, Shift + Enter for newline
messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});


// Automatically resize input
messageInput.addEventListener("input", function () {
    this.style.height = "auto";
    this.style.height = `${this.scrollHeight}px`;
});


// New conversation button
newChatButton.addEventListener("click", startNewConversation);


// Initialize application
async function initializeApp() {
    sessionId = null;

    showWelcomeScreen();

    await loadConversationHistory();
}

initializeApp();
