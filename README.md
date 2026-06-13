# 🤖 Decode Labs — Project 1: Rule-Based Chatbot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)
![Project](https://img.shields.io/badge/Decode%20Labs-Project%201-purple?style=flat-square)

> A clean, well-structured **rule-based chatbot** built with pure Python — no external libraries required. It uses a dictionary-driven knowledge base, input sanitization, intent matching, and a graceful exit strategy.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Supported Intents](#supported-intents)
- [Getting Started](#getting-started)
- [Example Session](#example-session)
- [Key Concepts](#key-concepts)

---

## Overview

This is **Project 1** of the Decode Labs series. The goal is to build a foundational AI chatbot using only control-flow logic and Python dictionaries — introducing core AI concepts such as intent recognition, knowledge bases, and rule-based response selection without any ML framework.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📖 **Dictionary Knowledge Base** | 10+ intents stored as a structured Python dict |
| 🔄 **Continuous Input Loop** | `while True` loop that keeps the conversation alive |
| 🧹 **Input Sanitization** | Lowercasing + whitespace trimming before lookup |
| 🎲 **Random Responses** | Multiple responses per intent, selected randomly |
| ⏰ **Dynamic Time Response** | Returns the real current time when asked |
| 🚪 **Clean Exit Strategy** | Multiple exit keywords (`quit`, `exit`, `q`, …) |
| 🤷 **Fallback Response** | Graceful default reply for unrecognized inputs |
| ⌨️ **Keyboard Interrupt Handling** | `Ctrl+C` / EOF handled without crashing |

---

## 📁 Project Structure

```
Decode Labs Project 1/
│
├── chatbot.py      ← Main chatbot source code
└── README.md       ← This file
```

---

## ⚙️ How It Works

```
User types input
      │
      ▼
  sanitize()          ← lowercase + strip whitespace
      │
      ▼
 Exit trigger?  ──YES──► Print goodbye & break loop
      │ NO
      ▼
get_response()         ← scan KNOWLEDGE_BASE dict
      │
  Match found? ──YES──► random.choice(responses)
      │ NO
      ▼
fallback_response()    ← default "I don't understand" reply
      │
      ▼
  Print response & loop back
```

---

## 🧠 Supported Intents

| Intent | Example Triggers | Notes |
|---|---|---|
| `greeting` | hello, hi, hey, good morning | Multiple variants |
| `farewell` | bye, goodbye, see you, later | |
| `thanks` | thanks, thank you, thx, cheers | |
| `about` | who are you, your name | Self-description |
| `help` | help, what can you do, menu | Lists capabilities |
| `joke` | joke, make me laugh, funny | 4 jokes in rotation |
| `time` | time, what time is it | **Dynamic** — real system time |
| `feeling` | how are you, you good | Small-talk |
| `weather` | weather, forecast, sunny | Graceful "no data" reply |
| `age` | how old are you, when were you born | |

**Exit keywords:** `quit`, `exit`, `q`, `stop`, `end`, `leave`, `close`

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+** (uses `str | None` union type hint)
- No external packages required

### Run the chatbot

```bash
python chatbot.py
```

That's it — no `pip install` needed!

---

## 💬 Example Session

```
╔══════════════════════════════════════════════════════╗
║          🤖  DecodeBot — Rule-Based Chatbot          ║
║              Decode Labs · Project 1                 ║
╠══════════════════════════════════════════════════════╣
║  Type 'help' for a list of things I can do.          ║
║  Type 'quit' or 'exit' to leave.                     ║
╚══════════════════════════════════════════════════════╝

You: Hello!
DecodeBot: Hey there! 👋  How can I help you today?

You: What time is it?
DecodeBot: The current time is 08:45 PM on Thursday, June 12, 2025 🕐

You: tell me a joke
DecodeBot: Why do programmers prefer dark mode? Because light attracts bugs! 🐛

You: What can you do?
DecodeBot: Here's what I can do:
  • Greet you 👋
  • Answer questions about myself 🤖
  • Chat & respond to small-talk 💬
  • Tell you a joke 😄
  • Report the current time 🕐
  • Say farewell 👋
  Type 'quit' or 'exit' to leave.

You: quit
DecodeBot: Goodbye! Thanks for chatting with DecodeBot. See you next time! 👋
```

---

## 🔑 Key Concepts

### Control Flow & Decision-Making
The chatbot uses `if/elif/else` logic wrapped inside a `while True` loop to continuously process input and route to the correct intent handler.

### Dictionary-Based Knowledge Base
All intents, their keyword triggers, and possible responses are stored in a single nested dictionary (`KNOWLEDGE_BASE`). This makes it trivially easy to add new intents — just append a new key.

### Input Sanitization
```python
def sanitize(text: str) -> str:
    return text.lower().strip()
```
Before any lookup, all input is lowercased and stripped of whitespace, making the bot case-insensitive and robust to leading/trailing spaces.

### Intent Matching
Trigger matching uses Python's `in` operator:
```python
if any(trigger in clean for trigger in triggers):
```
This checks whether any trigger keyword is a **substring** of the user's input, allowing natural phrasing.

### Fallback Strategy
If no intent matches, `fallback_response()` returns a randomly selected "I don't understand" message, keeping the conversation polite and user-friendly.

---

## 📄 License

MIT License — feel free to use, modify, and distribute.

---

*Part of the **Decode Labs** project series — building AI foundations one project at a time. 🚀*
