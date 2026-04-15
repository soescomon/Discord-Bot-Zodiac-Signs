# Zodiac Discord Bot

This project is a Discord bot developed in Python that provides information about zodiac signs. Users can interact with the bot using a command to receive details such as date range, element, description, and a fun fact about their zodiac sign.

---

## Features

* Get detailed information about all 12 zodiac signs 
* Displays:

  * Name
  * Date range
  * Element (Fire, Water, Earth, Air)
  * Description
  * Fun fact
* Command-based interaction (`!zodiac`)
* Built using Object-Oriented Programming (OOP)
* Secure token management using `.env`

---

## Technologies Used
* Python
* discord.py
* python-dotenv
* Object-Oriented Programming (OOP) 

## Concepts Used

* Classes and Inheritance
* Abstract Base Classes (ABC)
* Dictionaries for data mapping
* Discord bot development
* Environment variables

---

## Project Structure

```
project/
│── zodiac_bot.py
│── zodiac_signs.py
│── Aquarius.py
│── Aries.py
│── Cancer.py
│── Capricorn.py
│── Gemini.py
│── Leo.py
│── Libra.py
│── Pisces.py
│── Sagittarius.py
│── Scorpio.py
│── Taurus.py
│── Virgo.py
│── requirements.txt
```

---

## How to Set Up the Discord Bot

### 1. Go to Discord Developer Portal

https://discord.com/developers/applications

### 2. Create a New Application

* Click **"New Application"**
* Give it a name

### 3. Create a Bot

* Go to **"Bot" tab**
* Click **"Add Bot"**

### 4. Get Your Token

* Click **"Reset Token"**
* Copy it (you will need it for your `.env` file)

### 5. Enable Intents

* In **Privileged Gateway Intents**, enable:

  * Message Content Intent
  * Server Members Intent (optional)

### 6. Invite Bot to Your Server

* Go to **OAuth2 → URL Generator**
* Select:

  * `bot`
* Permissions:

  * Administrator (or basic permissions)
* Open the generated URL and invite the bot

---

##  How to Run the Project

### 1. Clone the repository

```bash
git https://github.com/soescomon/Discord-Bot-Zodiac-Signs.git
cd Discord-Bot-Zodiac-Signs
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Create a `.env` file

```
DISCORD_TOKEN=your_discord_token
```

---

### 4. Run the bot

```bash
python zodiac_bot.py
```

---

## How to Use

In your Discord server, type:

```
!zodiac <zodiac-sign>
!zodiac Virgo
```

The bot will respond with information about the selected zodiac sign.

---

##  Notes

* Do NOT upload your `.env` file to GitHub
* Make sure the bot is online before using commands
* Zodiac names must match the dictionary (case-sensitive)

---

## Future Improvements

* Make input case-insensitive
* Use an external API for real-time horoscope data

---

## Author

Sofia Escobar Monsalve
