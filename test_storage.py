
from memory.chat_storage import init_db, save_chat, load_chats


# Step 1: Initialize database
init_db()

print("Database created successfully!")


# Step 2: Sample conversation
test_messages = [
    {
        "role": "user",
        "content": "What is Python?"
    },
    {
        "role": "assistant",
        "content": "Python is a programming language.",
        "details": {
            "technical": "Python is a high-level programming language.",
            "career": "Python is useful for Data Analyst and AI roles.",
            "critical": "Python is easy to learn, but requires practice."
        }
    }
]


# Step 3: Save conversation
save_chat("Test Chat", test_messages)

print("Chat saved successfully!")


# Step 4: Load conversations
saved_chats = load_chats()

print("\nSaved conversations:")
print(saved_chats)


# Step 5: Verify saved data
assert "Test Chat" in saved_chats
assert len(saved_chats["Test Chat"]) == 2

print("\nDatabase test passed successfully!")
