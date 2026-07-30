#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
⚡💀 KAIF GOD OMNI-ENGINE 2026 INFINITE (ULTIMATE GOD-TIER OMEGA EDITION) 💀🔥
[MERGED REPO: 100% OLD MENU + PROXY FETCHER + AI EVASION + ASCII/HYPER/VOID/CLUSTER RAID]
"""

import asyncio
import json
import os
import logging
import random
import sys
import platform
import time
import base64
import hashlib
import sqlite3
import threading
import traceback
import subprocess
import aiohttp

try:
  import psutil
except ImportError:
  psutil = None

import telegram.error
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import (
  Application,
  ContextTypes,
  CommandHandler,
  PrefixHandler,
  CallbackQueryHandler,
  MessageHandler,
  filters,
)

logging.basicConfig(
  format="%(asctime)s ⚡ [SINGULARITY-CORE] 🔮 [%(levelname)s] 🌟 %(message)s",
  level=logging.WARNING
)
logger = logging.getLogger(__name__)

TOKENS_FILE = "tokens.txt"

def load_tokens():
  if os.path.exists(TOKENS_FILE):
      try:
          with open(TOKENS_FILE, "r", encoding="utf-8") as f:
              tokens = [line.strip() for line in f if line.strip() and not line.startswith("#")]
              if tokens:
                  return tokens
      except Exception as e:
          logger.error(f"⚠️ Error reading tokens.txt: {e}")
  
  return [
      "8250191784:AAH7slCF8XqS6UBa-dJw9L56seS99Xnt_zE",
      "8927337910:AAENaabGKKGsankOaDaO8_bi160Z8Jh6YUo",
      "8843722816:AAGrNRjkrmpdb2la7S7vMS8unXdn0vPFRoo",
      "8805577073:AAFsS-ZpJLQyICgvTQE7yipJ7HJBvtIjRRc",
      "8694626340:AAHtEanoh1OSXcw6YxrhgJY-hlUMMjmbtHI",
      "8365261976:AAHcI70ya_OZzYod4kJ_CwmcWfrVZu0CST0",
      "8242062642:AAHFVW1vKs3arXiyELjOhN7JIh7GPiZOY4Y",
      "8726820436:AAEo7iiKmpJ9kX799cvfVjoq0L18gdn6Y-w",
      "8400959349:AAHa__zW-dF4Krdy3O6jFdGG-gxrVBk_OOc",
      "8639199015:AAH-N4hD_aNeW5MKhTIGjkcVrKfeaa8ojzQ",
      "8033060500:AAGYEvDtE75A69ZWMRZbnzfJT0yAdo5y8dw",
      "8710428889:AAEqwbWNlpjsudt4DH5A8qWj_X-8vs6JCCI",
      "8649354376:AAGi5J6dLGTARMmYGloaGzrvEoJFHlYBj1U",
      "8148047740:AAEBI4q9zzu7QTZbF72YqHiHLTXDGVQgLGo",
      "8724282682:AAHbOxEnTHTK9J1D1vES2RHpWxGztqKsklA"
  ]

TOKENS = load_tokens()

OWNER_ID = 7144784601
VAULT_FILE = "vault.json"
DB_FILE = "singularity_history.db"

MASTERS = set()
BLACKLIST = set()
TEMP_ADMINS = {}
FLOOD_TRACKER = {}
QUANTUM_SHIELD_ACTIVE = True
NEURAL_EVOLUTION_LEVEL = 25
MESSAGES_SENT_COUNTER = 0
START_TIME = time.time()
ACTIVE_PROXIES = []

MUTATING_ENGINE_ACTIVE = True
P2P_SWARM_ACTIVE = True
SELF_REPLICATE_MUTATOR_ACTIVE = True
VOICE_COMMANDER_ACTIVE = True
MULTI_CLOUD_FAILOVER_ACTIVE = True
BEHAVIORAL_PROFILER_ACTIVE = True
DDOS_DEFENSE_ACTIVE = True
SELF_HEALING_ACTIVE = True
WATCHDOG_ACTIVE = True
GHOST_ROTATOR_ACTIVE = True
AUTO_REJOIN_SHIELD_ACTIVE = True

AUTOBAN_ACTIVE = False
AI_PERSONA = "roast"
AUTO_DEL_SECONDS = 0  
LOCKED_TITLES = {}    
MUTATED_PAYLOADS_CACHE = []
FAILED_NODES_COUNT = 0
AUTOCONTER_ACTIVE = False

# --- 🔄 DYNAMIC PROXY AUTO-FETCHER SYSTEM ---
async def fetch_fresh_proxies():
  global ACTIVE_PROXIES
  proxy_sources = [
      "https://raw.githubusercontent.com/clashiv/proxy-list/main/socks5.txt",
      "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
      "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/socks5.txt"
  ]
  fetched = []
  async with aiohttp.ClientSession() as session:
      for url in proxy_sources:
          try:
              async with session.get(url, timeout=5) as resp:
                  if resp.status == 200:
                      text = await resp.text()
                      for line in text.splitlines():
                          line = line.strip()
                          if ":" in line:
                              fetched.append(f"socks5://{line}")
          except Exception:
              continue
  if fetched:
      ACTIVE_PROXIES = list(set(fetched))
      logger.warning(f"⚡ [PROXY FETCH] Loaded {len(ACTIVE_PROXIES)} fresh proxies successfully!")

def background_proxy_updater():
  loop = asyncio.new_event_loop()
  asyncio.set_event_loop(loop)
  while True:
      loop.run_until_complete(fetch_fresh_proxies())
      time.sleep(600)

threading.Thread(target=background_proxy_updater, daemon=True).start()

def watchdog_background_monitor():
  global FAILED_NODES_COUNT
  while True:
      try:
          if WATCHDOG_ACTIVE and psutil:
              cpu_usage = psutil.cpu_percent(interval=1)
              mem_usage = psutil.virtual_memory().percent
              if cpu_usage > 95.0 or mem_usage > 95.0:
                  MUTATED_PAYLOADS_CACHE.clear()
      except Exception:
          pass
      time.sleep(10)

threading.Thread(target=watchdog_background_monitor, daemon=True).start()

def init_db():
  try:
      conn = sqlite3.connect(DB_FILE)
      cursor = conn.cursor()
      cursor.execute('''
          CREATE TABLE IF NOT EXISTS chat_history (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              user_id INTEGER,
              command TEXT,
              response_text TEXT,
              timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
          )
      ''')
      conn.commit()
      conn.close()
  except Exception as e:
      logger.error(f"⚠️ DB Init Error: {e}")

init_db()

def log_to_db(user_id, command, response_text):
  try:
      conn = sqlite3.connect(DB_FILE)
      cursor = conn.cursor()
      cursor.execute("INSERT INTO chat_history (user_id, command, response_text) VALUES (?, ?, ?)", 
                     (user_id, command, response_text))
      conn.commit()
      conn.close()
  except Exception as e:
      logger.error(f"⚠️ DB Log Error: {e}")

if os.path.exists(VAULT_FILE):
  try:
      with open(VAULT_FILE, "r", encoding="utf-8") as f:
          data = json.load(f)
          MASTERS = set(data.get("masters", []))
          BLACKLIST = set(data.get("blacklist", []))
  except Exception as e:
      MASTERS, BLACKLIST = set(), set()

def save_vault():
  try:
      data = {"masters": list(MASTERS), "blacklist": list(BLACKLIST)}
      with open(VAULT_FILE, "w", encoding="utf-8") as f:
          json.dump(data, f, indent=4)
  except Exception as e:
      pass

SEQUENCES = {
  "god": ["👑⚡🔱💎🔥👁️‍🗨️🪐🚀 KAIF KO BAAP BOL MADRACHOD 👺😡👑⚡🔱💎🔥👁️‍🗨️🪐🚀", "🔱⚡ KAIF KO BAAP BOL MADRACHOD⚡🔱", "🔥🔥"],
  "matrix": ["🟢💻🧩⚡🌐🕶️🎴☣️ KAIF KO BAAP  HAI TERA RNDI KA AULAD  🟢💻🧩⚡🌐🕶️🎴☣️", "☣️ KAIF KO BAAP  HAI TERA RNDI KA AULAD  ☣️", "💻 💻"],
  "quantum": ["⚛️🌀🔮⚡🌌🧿⚗️🕳️ TERI MA KAIF KA PASS AA KAR CHUDWAYA THA ⚛️🌀🔮⚡🌌🧿⚗️🕳️", "⚛️ TERI MA KAIF KA PASS AA KAR CHUDWAYA THA ⚛️"],
  "galaxy": ["🪐🌌🛸☄️🛰️🌠🌑🌕⚡TU EK MADRACHOD KA AULAD HAI  🪐🌌🛸☄️🛰️🌠🌑🌕⚡", "🌌 TU EK MADRACHOD KA AULAD HAI  🌌"],
  "beast": ["🐅🐆🐺🦊🦁🐻‍❄️🦝🐯TERI MAUSI RNDI HAI  🐅🐆🐺🦊🦁🐻‍❄️🦝🐯", "🐅 TERI MAUSI RNDI HAI  🐅"],
  "dragon": ["🐲🐉🦖🦕🐍🐢🦎 TERA BAAP CHHAKKA HAI🐲🐉🦖🦕🐍🐢🦎", "🐉 AUR TU CHHAKKA KI AULAD HAI🐉"],
  "exotic": ["🦄🦏🦍🐘🦣🐪🦬 🦄🦏🦍🐘🦣🐪🦬"],
  "predator": ["🦈🐬🐳🐋🐟🦀🦑  🦈🐬🐳🐋🐟🦀🦑"],
  "jungle": ["🪷🌷🥀🌺🌻🌿☘️  🪷🌷🥀🌺🌻🌿☘️"],
  "volcano": ["🏔️🌋🗻🗿🏛️  🏔️🌋🗻🗿🏛️"],
  "storm": ["🌪️⚡🌩️🌧️❄️  🌪️⚡🌩️🌧️❄️"],
  "hardware": ["🛠️🗜️⚒️⚙️🔧 🛠️🗜️⚒️⚙️🔧"],
  "aerospace": ["🚀🛸🚁🏎️✈️ 🚀🛸🚁🏎️✈️"],
  "occult": ["🃏🀄🧿🎭👁️‍🗨️  🃏🀄🧿🎭👁️‍🗨️"],
  "alchemy": ["🔮🧪🧬🧫🔬 🔮🧪🧬🧫🔬"],
  "luxury": ["🍷🍸🍹🥃🍾  🍷🍸🍹🥃🍾"],
  "spm": ["🔥🚀⚡💀👑  👑💀⚡🚀🔥", "💥  💥", "⚡⚡"],
  "spmemoji": ["💥🔥⚡💀👑💎🪐🚀🌀🎯 🌟  🌟 🎯🌀🚀🪐💎👑💀⚡🔥💥"],
  "cyber": ["⚡💻🌐🔥🛰️👾  👾🛰️🔥🌐💻⚡"],
  "fire": ["🔥💥⚡🌋☄️  ☄️🌋⚡💥🔥"],
  "glitch": ["⚠️ 💀  💻 ", "☣️  ⚡  🛑"],
  "matrix_blood": ["🩸🔪⛓️‍💥🏴‍☠️  ⚠️⚡", "💀 [☠️] 🩸🏴‍☠️  ⚔️"],
  "galaxy_void": ["🕳️🌌🌀🌠 [🌚] 🌑✨", "🪐 [🌝] 🕳️🌀  🌌"],
  "toxic": ["☢️☣️⚡🟡 [🟠] ⚠️🔥", "☣️ [🩸] ☢️☢️ ⚡"],
  "vip_fake": ["👑 [🫅] 🛡️ [🔞] ⚙️", "🔒 [🔐] 🛡️ 🛑 👑"]
}

ASCII_FONTS = {
  "A": " ＡＡＡ ", "B": " ＢＢＢ ", "C": " ＣＣＣ ", "K": " ＫＫＫ ",
  "I": " ＩＩＩ ", "F": " ＦＦＦ ", "S": " ＳＳＳ ", "P": " ＰＰＰ "
}

SAVAGE_ROASTS = [
  "🔥 तेरी शक्ल देखकर ऐसा लगता है जैसे भगवान ने भी जल्दबाजी में कोडिंग की थी! 💀",
  "🤡 तू ज्ञान देने की बात मत कर, तेरी खुद की बैटरी 5% पर ज्यादा तेज भागती है। ⚡",
  "💀 भाई, तू पैदा नहीं हुआ था, सिस्टम का एक बहुत बड़ा बग (Bug) था जो बाहर आ गया! 🚀"
]

def to_fancy_font(text):
  trans_table = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", "𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝘇𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇")
  return text.translate(trans_table)

def to_zalgo(text):
  zalgo_up = ['̍', '̎', '̄', '̅', '̿', '̑', '̆', '̐', '͒', '͗', '͑', '̇', '̈', '̊', '͂', '̓', '̈́', '͊', '͋', '͌', '̃', '̂', '̌', '͐', '̀', '́', '̋', '̏', '̒', '̓', '̔', '̽']
  zalgo_down = ['̖', '̗', '̘', '̙', '̜', '̝', '̞', '̟', '̠', '̤', '̥', '̦', '̩', '̪', '̫', '̬', '̭', '̮', '̯', '̰', '̱', '̲', '̳', '̹', '̺', '̻', '̼', 'ͅ', '͇', '͈', '͉', '͍', '͎', '͓']
  result = []
  for c in text:
      res = c
      for _ in range(random.randint(1, 3)):
          res += random.choice(zalgo_up) + random.choice(zalgo_down)
      result.append(res)
  return "".join(result)

def make_ascii_banner(text):
  res = ""
  for ch in text.upper():
      res += ASCII_FONTS.get(ch, f" {ch} ")
  return f"🔥 [ASCII BANNER] 🔥\n{res}\n👑 KAIF ULTRA PRO 👑"

def make_void_payload(text):
  invisible_space = "\u200b" * random.randint(5, 15)
  rtl_override = "\u202e"
  return f"{rtl_override}{text}{invisible_space} [VOID-CRASH-{random.randint(1000,9999)}]"

tasks_matrix = {}
apps, bots = [], []
delay_speed = 0.01

def only_master(func):
  async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
      if not update.effective_user:
          return
      uid = update.effective_user.id
      
      if uid in BLACKLIST:
          return
      
      if uid in TEMP_ADMINS:
          if time.time() > TEMP_ADMINS[uid]:
              del TEMP_ADMINS[uid]
          else:
              return await func(update, context)

      if uid == OWNER_ID or uid in MASTERS:
          return await func(update, context)
      
      await update.message.reply_text("⚡💀 **ACCESS DENIED! UNAUTHORIZED USER!** 🚫")
      return
  return wrapper

def generate_mutated_payload(base_text, mode_type):
  emojis_list = SEQUENCES.get(mode_type, ["⚡🔥💎🚀"])
  selected_emoji = random.choice(emojis_list)
  fancy_base = to_fancy_font(base_text)
  noise_salt = "".join(random.choices("⚡🔥💀👑☣️🪐", k=random.randint(1, 3)))
  return f"{selected_emoji} {fancy_base} {noise_salt} [KAIF-OMNI]"

async def bot_loop(bot, chat_id, user_base, mode_type):
  global delay_speed, MESSAGES_SENT_COUNTER, FAILED_NODES_COUNT
  while True:
      try:
          final_msg = generate_mutated_payload(user_base, mode_type)
          if final_msg:
              await bot.set_chat_title(chat_id, final_msg)
              MESSAGES_SENT_COUNTER += 1
          evasion_jitter = random.uniform(0.0005, 0.003)
          await asyncio.sleep(max(0.0005, delay_speed + evasion_jitter))
      except Exception as e:
          FAILED_NODES_COUNT += 1
          await asyncio.sleep(0.5)

async def send_smart_message(update: Update, context: ContextTypes.DEFAULT_TYPE, text: str, reply_markup=None):
  sent_msg = await update.message.reply_text(text, parse_mode=None, reply_markup=reply_markup)
  if AUTO_DEL_SECONDS > 0:
      async def delete_after():
          await asyncio.sleep(AUTO_DEL_SECONDS)
          try:
              await sent_msg.delete()
          except Exception:
              pass
      asyncio.create_task(delete_after())
  return sent_msg

# ---------------------------------------------------------------------------
# 🚀 FULL COMMAND SUITE (ORIGINAL OLD MENU + ALL CHAOS & NEW GOD FEATURES) 🚀
# ---------------------------------------------------------------------------

@only_master
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  await send_smart_message(update, context, "☣️🏴‍☠️ **(KAIF GOD) OMNI-ENGINE ONLINE & FULLY ARMED!** 🏴‍☠️☣️")

@only_master
async def autoban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global AUTOBAN_ACTIVE
  AUTOBAN_ACTIVE = not AUTOBAN_ACTIVE
  status = "ENABLED 🟢" if AUTOBAN_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🛡️ **Auto-Ban Security Guard toggled:** `{status}` ⚡")

@only_master
async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  keyboard = [
      [InlineKeyboardButton("🚀 Start SPM", callback_data="menu_spm"), InlineKeyboardButton("📊 System Stats", callback_data="menu_stats")],
      [InlineKeyboardButton("🔥 Savage Roast", callback_data="menu_roast"), InlineKeyboardButton("🛑 Stop All", callback_data="menu_stop")]
  ]
  reply_markup = InlineKeyboardMarkup(keyboard)
  await send_smart_message(update, context, "🎛️ **KAIF OMNI CONTROL PANEL**", reply_markup=reply_markup)

async def inline_button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
  query = update.callback_query
  await query.answer()
  data = query.data
  if data == "menu_stats":
      await query.message.reply_text(f"📊 **Cluster Nodes Active:** `{len(bots)}` | **Proxies Loaded:** `{len(ACTIVE_PROXIES)}` 🚀")
  elif data == "menu_roast":
      await query.message.reply_text(random.choice(SAVAGE_ROASTS))
  elif data == "menu_spm":
      await query.message.reply_text("🔥 Use `!spm [text]` to launch active title bombardment!")
  elif data == "menu_stop":
      if query.message.chat_id in tasks_matrix:
          for t in tasks_matrix[query.message.chat_id]:
              t.cancel()
          del tasks_matrix[query.message.chat_id]
      await query.message.reply_text("🛑 **Active loops terminated via Menu Panel!**")

@only_master
async def setpersona_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global AI_PERSONA
  if not context.args:
      await send_smart_message(update, context, f"🧠 **Current AI Persona:** `{AI_PERSONA}`\nOptions: `roast`, `friendly`, `hacking`")
      return
  persona = context.args[0].lower()
  if persona in ["roast", "friendly", "hacking"]:
      AI_PERSONA = persona
      await send_smart_message(update, context, f"✨ **AI Persona switched to:** `{AI_PERSONA}` 🚀")
  else:
      await send_smart_message(update, context, "⚠️ **Invalid persona! Use: roast, friendly, or hacking**")

@only_master
async def schedule_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if len(context.args) < 2:
      await send_smart_message(update, context, "⚠️ **Usage:** `!schedule [seconds] [text/command]`")
      return
  try:
      delay = float(context.args[0])
      cmd_text = " ".join(context.args[1:])
      await send_smart_message(update, context, f"⏱️ **Task scheduled successfully!** Will execute in `{delay} seconds` 🚀")
      
      async def delayed_task():
          await asyncio.sleep(delay)
          for b in bots:
              try:
                  await b.send_message(chat_id=update.message.chat_id, text=f"⏰ **Scheduled Task Triggered:**\n`{cmd_text}` ⚡")
              except Exception:
                  continue
      asyncio.create_task(delayed_task())
  except ValueError:
      await send_smart_message(update, context, "⚠️ **Invalid time format provided!**")

@only_master
async def spamsticker_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!spamsticker [sticker_file_id]`")
      return
  sticker_id = context.args[0]
  chat_id = update.message.chat_id
  await send_smart_message(update, context, f"🎨 **Sticker Bombardment initiated!** 🚀")
  for _ in range(5):
      for b in bots:
          try:
              await b.send_sticker(chat_id=chat_id, sticker=sticker_id)
          except Exception:
              pass
      await asyncio.sleep(0.5)

@only_master
async def cluster_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  await send_smart_message(update, context, f"🌐 **P2P Node Swarm:** `{len(bots)} Active Nodes` (Proxies: `{len(ACTIVE_PROXIES)}`) 🟢")

@only_master
async def roast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  target = " ".join(context.args) if context.args else "Fighter"
  roast_msg = random.choice(SAVAGE_ROASTS)
  await send_smart_message(update, context, f"🔥 **Roast for {target}:**\n{roast_msg}")

@only_master
async def evolution_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global NEURAL_EVOLUTION_LEVEL
  NEURAL_EVOLUTION_LEVEL += 5
  await send_smart_message(update, context, f"🧬 **Neural Mutation Triggered!** Current Level: `{NEURAL_EVOLUTION_LEVEL}` 🚀")

@only_master
async def screenstream_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  await send_smart_message(update, context, f"🖥️ **Live Server Monitor Active:** CPU/RAM Operational. Nodes: {len(bots)} 🚀")

@only_master
async def spmspeed_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global delay_speed
  if not context.args:
      await send_smart_message(update, context, f"⚡ **Current SPM Delay Speed:** `{delay_speed}s`")
      return
  try:
      new_speed = float(context.args[0])
      delay_speed = max(0.0001, new_speed)
      await send_smart_message(update, context, f"🚀 **SPM Speed Updated Successfully!** New Delay: `{delay_speed}s` ⚡")
  except ValueError:
      await send_smart_message(update, context, "⚠️ **Invalid speed format!**")

@only_master
async def stats_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  uptime_sec = int(time.time() - START_TIME)
  hours, rem = divmod(uptime_sec, 3600)
  minutes, seconds = divmod(rem, 60)
  stats_text = (
      f"📊 **KAIF GOD SYSTEM STATS** 🚀\n"
      f"━━━━━━━━━━━━━━━━━━━━━━━\n"
      f"🤖 **Active Swarm Nodes:** `{len(bots)}`\n"
      f"🛡️ **Active Proxies Loaded:** `{len(ACTIVE_PROXIES)}`\n"
      f"⚡ **Total Titles Fired:** `{MESSAGES_SENT_COUNTER}`\n"
      f"⏱️ **Uptime:** `{hours}h {minutes}m {seconds}s`\n"
  )
  await send_smart_message(update, context, stats_text)

@only_master
async def broadcast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!broadcast [Your Message]`")
      return
  b_msg = " ".join(context.args)
  for b in bots:
      try:
          conn = sqlite3.connect(DB_FILE)
          cursor = conn.cursor()
          cursor.execute("SELECT DISTINCT user_id FROM chat_history")
          users = cursor.fetchall()
          conn.close()
          for row in users:
              await b.send_message(chat_id=row[0], text=f"📢 **BROADCAST ALERT:**\n\n{b_msg}")
      except Exception:
          pass
  await send_smart_message(update, context, f"📢 **Broadcast Sent Successfully!** 🚀")

@only_master
async def pingall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  msg = await update.message.reply_text("🏓 **Pinging all cluster swarm nodes...** ⚡")
  report = []
  for idx, b in enumerate(bots):
      start = time.time()
      try:
          await b.get_me()
          latency = round((time.time() - start) * 1000, 2)
          report.append(f"Node #{idx+1}: `{latency}ms` 🟢")
      except Exception:
          report.append(f"Node #{idx+1}: `OFFLINE 🔴`")
  await msg.edit_text(f"🏓 **Node Swarm Ping Results:**\n" + "\n".join(report[:10]))

@only_master
async def addmaster_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!addmaster [User_ID]`")
      return
  try:
      new_m = int(context.args[0])
      MASTERS.add(new_m)
      save_vault()
      await send_smart_message(update, context, f"👑 **User `{new_m}` promoted to Supreme Master!** ⚡")
  except ValueError:
      await send_smart_message(update, context, "⚠️ **Invalid User ID format!**")

@only_master
async def analytics_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  try:
      conn = sqlite3.connect(DB_FILE)
      cursor = conn.cursor()
      cursor.execute("SELECT COUNT(DISTINCT user_id) FROM chat_history")
      unique_users = cursor.fetchone()[0]
      cursor.execute("SELECT COUNT(*) FROM chat_history")
      total_logs = cursor.fetchone()[0]
      conn.close()
      await send_smart_message(update, context, f"📊 **ANALYTICS:** Users: `{unique_users}` | Total Logs: `{total_logs}` 🚀")
  except Exception as e:
      await send_smart_message(update, context, f"❌ **Error:** `{e}`")

@only_master
async def eval_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if update.effective_user.id != OWNER_ID:
      await send_smart_message(update, context, "🚫 **Only Supreme Owner can run EVAL!**")
      return
  if not context.args:
      return
  try:
      result = eval(" ".join(context.args))
      if asyncio.iscoroutine(result):
          result = await result
      await send_smart_message(update, context, f"💻 **EVAL RESULT:**\n`{result}`")
  except Exception as e:
      await send_smart_message(update, context, f"❌ **ERROR:**\n`{e}`")

@only_master
async def autodel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global AUTO_DEL_SECONDS
  if not context.args:
      await send_smart_message(update, context, f"⏱️ **Auto-Del Timer:** `{AUTO_DEL_SECONDS}s`")
      return
  AUTO_DEL_SECONDS = int(context.args[0])
  await send_smart_message(update, context, f"⚡ **Auto-Delete set to `{AUTO_DEL_SECONDS}s`!**")

@only_master
async def target_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if len(context.args) < 2:
      await send_smart_message(update, context, "⚠️ **Usage:** `!target [Chat_ID] [Text]`")
      return
  try:
      target_chat = int(context.args[0])
      remote_text = " ".join(context.args[1:])
      if target_chat in tasks_matrix:
          for active_t in tasks_matrix[target_chat]:
              active_t.cancel()
      tasks_matrix[target_chat] = [asyncio.create_task(bot_loop(b, target_chat, remote_text, "spm")) for b in bots]
      await send_smart_message(update, context, f"🎯 **Remote Target `{target_chat}` under assault!** 🚀")
  except ValueError:
      await send_smart_message(update, context, "⚠️ **Invalid Target ID!**")

@only_master
async def locktitle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      if chat_id in LOCKED_TITLES:
          del LOCKED_TITLES[chat_id]
          await send_smart_message(update, context, "🔓 **Anti-Rename Lock Disabled!**")
      else:
          chat_obj = await context.bot.get_chat(chat_id)
          LOCKED_TITLES[chat_id] = chat_obj.title
          await send_smart_message(update, context, f"🔒 **Locked to:** `{chat_obj.title}` 🛡️")
      return
  locked_name = " ".join(context.args)
  LOCKED_TITLES[chat_id] = locked_name
  await context.bot.set_chat_title(chat_id, locked_name)
  await send_smart_message(update, context, f"🔒 **Title Locked:** `{locked_name}`")

@only_master
async def restart_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  await send_smart_message(update, context, "🔄 **Restarting Quantum Engine...** ⚡")
  os.execv(sys.executable, ['python'] + sys.argv)

@only_master
async def backup_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  await update.message.reply_document(document=open(DB_FILE, 'rb'), caption="📦 **DB Backup Archive** ⚡")

@only_master
async def ai_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      return
  q = " ".join(context.args)
  await send_smart_message(update, context, f"🔥 **AI Roast Persona:** Bhai '{q}' ke baare mein kya hi bolu, bekaar sawal hai! 💀")

@only_master
async def clearcache_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  MUTATED_PAYLOADS_CACHE.clear()
  FLOOD_TRACKER.clear()
  await send_smart_message(update, context, "🧹 **System Cache Flushed Successfully!** ✨")

@only_master
async def ghost_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global GHOST_ROTATOR_ACTIVE
  GHOST_ROTATOR_ACTIVE = not GHOST_ROTATOR_ACTIVE
  status = "ENABLED 🟢" if GHOST_ROTATOR_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"👻 **Ghost Token Rotator:** `{status}` ⚡")

@only_master
async def watchdog_toggle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global WATCHDOG_ACTIVE
  WATCHDOG_ACTIVE = not WATCHDOG_ACTIVE
  status = "ENABLED 🟢" if WATCHDOG_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🛡️ **Watchdog Diagnostic Shield:** `{status}` ⚡")

@only_master
async def p2pswarm_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global P2P_SWARM_ACTIVE
  P2P_SWARM_ACTIVE = not P2P_SWARM_ACTIVE
  status = "ENABLED 🟢" if P2P_SWARM_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🌐 **P2P Node Swarm Sync:** `{status}` ⚡")

@only_master
async def mutator_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global SELF_REPLICATE_MUTATOR_ACTIVE
  SELF_REPLICATE_MUTATOR_ACTIVE = not SELF_REPLICATE_MUTATOR_ACTIVE
  status = "ENABLED 🟢" if SELF_REPLICATE_MUTATOR_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🧬 **Self-Replicating Mutator:** `{status}` ⚡")

@only_master
async def voicecommander_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global VOICE_COMMANDER_ACTIVE
  VOICE_COMMANDER_ACTIVE = not VOICE_COMMANDER_ACTIVE
  status = "ENABLED 🟢" if VOICE_COMMANDER_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🎙️ **Voice Note Interpreter:** `{status}` ⚡")

@only_master
async def multicloud_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global MULTI_CLOUD_FAILOVER_ACTIVE
  MULTI_CLOUD_FAILOVER_ACTIVE = not MULTI_CLOUD_FAILOVER_ACTIVE
  status = "ENABLED 🟢" if MULTI_CLOUD_FAILOVER_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🛰️ **Multi-Cloud Failover:** `{status}` ⚡")

@only_master
async def profiler_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global BEHAVIORAL_PROFILER_ACTIVE
  BEHAVIORAL_PROFILER_ACTIVE = not BEHAVIORAL_PROFILER_ACTIVE
  status = "ENABLED 🟢" if BEHAVIORAL_PROFILER_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🧠 **Quantum Mind Profiler:** `{status}` ⚡")

@only_master
async def livetitle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!livetitle [text]`")
      return
  base_txt = " ".join(context.args)
  await send_smart_message(update, context, "⚡ **[LIVE-TITLE] Real-time animation started!** 🚀")
  async def live_loop():
      while True:
          for i in range(1, len(base_txt) + 1):
              sub = base_txt[:i] + "⚡"
              for b in bots:
                  try: await b.set_chat_title(chat_id, sub[:255])
                  except Exception: pass
              await asyncio.sleep(0.4)
  task = asyncio.create_task(live_loop())
  if chat_id not in tasks_matrix: tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def glitchtitle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!glitchtitle [text]`")
      return
  zalgo_name = to_zalgo(" ".join(context.args))[:255]
  await send_smart_message(update, context, "☣️ **[GLITCH TITLE] Unbreakable title injected!**")
  for b in bots:
      try: await b.set_chat_title(chat_id, zalgo_name)
      except Exception: pass

@only_master
async def emojicycle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  await send_smart_message(update, context, "🔄 **[EMOJI MATRIX] Illusion loop activated!** 🚀")
  async def cycle_loop():
      all_emojis = ["🔥", "⚡", "💀", "👑", "💎", "🪐", "🚀", "☣️", "⚛️", "🌀"]
      while True:
          sample = "".join(random.sample(all_emojis, 6))
          for b in bots:
              try: await b.set_chat_title(chat_id, f"{sample} KAIF OMNI MATRIX {sample}")
              except Exception: pass
          await asyncio.sleep(2.0)
  task = asyncio.create_task(cycle_loop())
  if chat_id not in tasks_matrix: tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def syndicate_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args: return
  text = " ".join(context.args)
  chat_id = update.message.chat_id
  await send_smart_message(update, context, "🌐 **[SYNDICATE] Global sync executed!** 🚀")
  for b in bots:
      try: await b.set_chat_title(chat_id, f"⚡ SYNDICATE: {text} 👑")
      except Exception: pass

@only_master
async def shuffle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!shuffle [text]`")
      return
  base_txt = " ".join(context.args)
  await send_smart_message(update, context, "🔀 **[SHUFFLE CHAOS] Randomizer loop started!** ⚡")
  async def shuffle_loop():
      theme_keys = list(SEQUENCES.keys())
      while True:
          random_theme = random.choice(theme_keys)
          final_msg = generate_mutated_payload(base_txt, random_theme)
          for b in bots:
              try: await b.set_chat_title(chat_id, final_msg[:255])
              except Exception: pass
          await asyncio.sleep(1.5)
  task = asyncio.create_task(shuffle_loop())
  if chat_id not in tasks_matrix: tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def invisible_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  hidden_title = "\u202e\u200f\u200b\u200c" + "KAIF_SYSTEM_VOID"
  await send_smart_message(update, context, "👻 **[INVISIBLE SHIFT] Hidden Unicode Injected!**")
  for b in bots:
      try: await b.set_chat_title(chat_id, hidden_title)
      except Exception: pass

@only_master
async def multispam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!multispam [text]`")
      return
  text = " ".join(context.args)
  await send_smart_message(update, context, "💥 **[MULTI-BOT SWARM] Multi-Bot chaotic sync started!** 🚀")
  async def multi_loop():
      while True:
          for idx, b in enumerate(bots):
              try:
                  rnd_prefix = random.choice(["🔥", "⚡", "💀", "👑", "☣️"])
                  await b.set_chat_title(chat_id, f"{rnd_prefix} [BOT-{idx+1}] {text}"[:255])
              except Exception:
                  pass
              await asyncio.sleep(0.2)
  task = asyncio.create_task(multi_loop())
  if chat_id not in tasks_matrix: tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def raidflash_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!raidflash [text]`")
      return
  text = " ".join(context.args)
  await send_smart_message(update, context, "⚡🔥 **[GOD MODE] Micro-Second Flash Raid Initiated!**")
  async def flash_loop():
      while True:
          tasks = [b.set_chat_title(chat_id, f"⚡ {random.choice(['🔥','💀','👑','☣️'])} {text} {random.randint(100,999)}"[:255]) for b in bots]
          await asyncio.gather(*tasks, return_exceptions=True)
          await asyncio.sleep(0.001)
  task = asyncio.create_task(flash_loop())
  if chat_id not in tasks_matrix: tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def stickerbomb_god_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!stickerbomb_god [sticker_file_id]`")
      return
  sticker_id = context.args[0]
  chat_id = update.message.chat_id
  await send_smart_message(update, context, "🎨🔥 **[GOD MODE] Multi-Bot Sticker Storm Unleased!**")
  for _ in range(3):
      tasks = [b.send_sticker(chat_id=chat_id, sticker=sticker_id) for b in bots]
      await asyncio.gather(*tasks, return_exceptions=True)
      await asyncio.sleep(0.2)

@only_master
async def autocounter_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  global AUTOCONTER_ACTIVE
  AUTOCONTER_ACTIVE = not AUTOCONTER_ACTIVE
  status = "ENABLED 🟢" if AUTOCONTER_ACTIVE else "DISABLED 🔴"
  await send_smart_message(update, context, f"🛡️⚡ **Anti-Admin Counter-Override Shield:** `{status}`")

@only_master
async def ascii_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!ascii [text]`")
      return
  text = " ".join(context.args)
  banner = make_ascii_banner(text)
  await send_smart_message(update, context, banner)

@only_master
async def hypercycle_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!hypercycle [text]`")
      return
  base_text = " ".join(context.args)
  await send_smart_message(update, context, "⚡🌀 **[HYPER-CYCLE] Super-Fast Multi-Name Cycling Started!**")
  
  async def cycle_loop():
      words = [f"{base_text} [{i}]" for i in range(1, 20)]
      while True:
          for b in bots:
              try:
                  await b.set_chat_title(chat_id, random.choice(words)[:255])
              except Exception:
                  pass
          await asyncio.sleep(0.0001)
          
  task = asyncio.create_task(cycle_loop())
  if chat_id not in tasks_matrix:
      tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def voidname_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!voidname [text]`")
      return
  text = " ".join(context.args)
  payload = make_void_payload(text)
  if bots:
      try:
          await bots[0].set_chat_title(chat_id, payload[:255])
          await send_smart_message(update, context, "👻🌀 **Void Unicode Payload Applied to Group Title!**")
      except Exception as e:
          await send_smart_message(update, context, f"❌ Error: {e}")

@only_master
async def clusterraid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if not context.args:
      await send_smart_message(update, context, "⚠️ **Usage:** `!clusterraid [text]`")
      return
  text = " ".join(context.args)
  await send_smart_message(update, context, "💀🔥 **[CLUSTER RAID] Total Annihilation Mode Activated!**")
  
  async def raid_loop():
      while True:
          if bots:
              tasks = [b.set_chat_title(chat_id, generate_mutated_payload(text, "god")[:255]) for b in bots]
              await asyncio.gather(*tasks, return_exceptions=True)
          await asyncio.sleep(0.0001)
          
  task = asyncio.create_task(raid_loop())
  if chat_id not in tasks_matrix:
      tasks_matrix[chat_id] = []
  tasks_matrix[chat_id].append(task)

@only_master
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  menu = (
      "☣️🏴‍☠️ **(KAIF GOD)** 🏴‍☠️☣️\n"
      "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
      "👑 **God's Minds & Supreme Modes:**\n"
      "├ `!spm [text]` 💥 Turbo Title Spammer\n"
      "├ `!spmemoji [text]` 🎯 Ultimate Emoji Storm\n"
      "├ `!spmspeed [value]` ⚡ Control Rotation Speed\n"
      "├ `!target [id] [text]` 🎯 Remote Group Spammer\n"
      "├ `!god [text]` ⚡ God Matrix Control\n"
      "├ `!matrix [text]` ☣️ Matrix Annihilation\n"
      "├ `!quantum [text]` ⚛️ Quantum Core Spammer\n"
      "├ `!galaxy [text]` 🪐 Galactic Collapse\n"
      "├ `!beast [text]` 🐅 Predator Beast Mode\n"
      "└ `!dragon [text]` 🐉 Dragon Fury Mode\n\n"
      "🔥 **Exotic, Elemental & Confusion Spammers:**\n"
      "├ `!exotic`, `!predator`, `!jungle`, `!volcano`, `!storm`\n"
      "├ `!hardware`, `!aerospace`, `!occult`, `!alchemy`, `!luxury`\n"
      "├ `!glitch [text]` ⚠️ System Error & Corrupted Data\n"
      "├ `!matrix_blood [text]` 🩸 Dark Blood & Cyberpunk\n"
      "├ `!galaxy_void [text]` 🕳️ Blackhole Void Storm\n"
      "├ `!toxic [text]` ☢️ Biohazard & Nuclear Fallout\n"
      "└ `!vip_fake [text]` 👑 Fake Official Admin Panel\n\n"
      "⚡ **God-Level & Chaos Features (NEW):**\n"
      "├ `!raidflash [text]` ⚡ Micro-Second Blinking Flood\n"
      "├ `!stickerbomb_god [id]` 🎨 Multi-Bot Simultaneous Stickers\n"
      "├ `!ascii [text]` 🔠 Giant ASCII Banner Text\n"
      "├ `!hypercycle [text]` 🌀 Ultra-Fast Name Cycling\n"
      "├ `!voidname [text]` 👻 Invisible Unicode / Crash Payload\n"
      "├ `!clusterraid [text]` 💀 Concurrent Cluster Raid\n"
      "├ `!autocounter` 🛡️ Instant Anti-Admin Re-Override Shield\n"
      "├ `!shuffle [text]` 🔀 Constantly randomize all themes\n"
      "├ `!invisible` 👻 Hidden Unicode / RTL Shift\n"
      "└ `!multispam [text]` 💥 Multi-Bot Swarm Rapid Sync\n\n"
      "🌟 **Autonomous & Control Features:**\n"
      "├ `!ghost` 👻 Toggle Token/Session Rotator\n"
      "├ `!watchdog` 🛡️ Toggle Self-Diagnostic Shield\n"
      "├ `!ai [prompt]` 🧠 Quantum AI Prompt Assistant\n"
      "├ `!backup` 📦 Export DB & Vault Backups\n"
      "├ `!clearcache` 🧹 Flush Active Memory Cache\n"
      "├ `!locktitle [name]` 🔒 Anti-Rename Shield\n"
      "├ `!autodel [sec]` ⏱️ Auto-Delete Response Timer\n"
      "├ `!restart` 🔄 Hot-Reload/Restart Bot Engine\n"
      "├ `!roast [name]` 🔥 Savage Roasts Generator\n"
      "├ `!stats` 📊 View System Stats & Uptime\n"
      "├ `!broadcast [msg]` 📢 Broadcast to targets\n"
      "├ `!pingall` 🏓 Check All Nodes Latency\n"
      "├ `!addmaster [id]` 👑 Add New Master\n"
      "├ `!p2pswarm` 🌐 Toggle P2P Node Swarm\n"
      "├ `!mutator` 🧬 Toggle Self-Replicating Mutator\n"
      "├ `!voicecommander` 🎙️ Toggle Voice Note Interpreter\n"
      "├ `!multicloud` 🛰️ Toggle Multi-Cloud Failover\n"
      "├ `!profiler` 🧠 Toggle Quantum Mind Profiler\n"
      "├ `!livetitle [text]` ⚡ Live Text Typing Title Animation\n"
      "├ `!glitchtitle [text]` ☣️ Unbreakable Zalgo Glitch Title\n"
      "├ `!emojicycle` 🔄 Cycling Emoji Illusion Loop\n"
      "└ `!syndicate [text]` 🌐 Syndicate Broadcast Title Sync\n\n"
      "🖥️ **System & Terminal Utilities:**\n"
      "├ `!screenstream` 🖥️ Live Server Monitor\n"
      "├ `!cluster` 🌐 Check Swarm Nodes\n"
      "├ `!evolution` 🧬 Trigger Neural Mutation\n"
      "└ `!stopall` 🛑 Stop All Active Loops ✨💀\n"
      "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  )
  await send_smart_message(update, context, menu)

def build_handler(mode_code):
  @only_master
  async def handler_func(update: Update, context: ContextTypes.DEFAULT_TYPE):
      user_base = " ".join(context.args) if context.args else ""
      chat_id = update.message.chat_id
      if not user_base:
          await send_smart_message(update, context, "⚠️ **Provide text with command!** ⚡")
          return
      if chat_id in tasks_matrix:
          for active_t in tasks_matrix[chat_id]: active_t.cancel()
      tasks_matrix[chat_id] = [asyncio.create_task(bot_loop(b, chat_id, user_base, mode_code)) for b in bots]
      log_to_db(update.effective_user.id, f"!{mode_code}", user_base)
      await send_smart_message(update, context, f"🚀🔥 **KAIF GOD CHALU HO GAYA ({mode_code.upper()}):** ⚡")
  return handler_func

@only_master
async def stopall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  chat_id = update.message.chat_id
  if chat_id in tasks_matrix:
      for t in tasks_matrix[chat_id]: t.cancel()
      del tasks_matrix[chat_id]
  await send_smart_message(update, context, "🛑🔥 **KAIF GOD KA SYSTEM BAND HO GAYA** 💀")

# ---------------------------------------------------------------------------
# 🛠️ APP BUILDER & HANDLER ROUTING (PREFIXHANDLER FOR '!') 🛠️
# ---------------------------------------------------------------------------
def construct_app(token_key):
  proxy_url = random.choice(ACTIVE_PROXIES) if ACTIVE_PROXIES else None
  builder = Application.builder().token(token_key).connection_pool_size(250)
  if proxy_url:
      builder.proxy(proxy_url).get_updates_proxy(proxy_url)
  
  app = builder.build()

  def add_cmd(command, callback):
      app.add_handler(PrefixHandler("!", command, callback))

  # 1. Old Menu Core Handlers
  add_cmd("start", start_cmd)
  add_cmd("help", help_cmd)
  add_cmd("stopall", stopall_cmd)
  add_cmd("autoban", autoban_cmd)
  add_cmd("menu", menu_cmd)
  add_cmd("setpersona", setpersona_cmd)
  add_cmd("schedule", schedule_cmd)
  add_cmd("spamsticker", spamsticker_cmd)
  app.add_handler(CallbackQueryHandler(inline_button_callback, pattern="^menu_"))
  add_cmd("cluster", cluster_cmd)
  add_cmd("roast", roast_cmd)
  add_cmd("evolution", evolution_cmd)
  add_cmd("screenstream", screenstream_cmd)
  add_cmd("spmspeed", spmspeed_cmd)
  add_cmd("stats", stats_cmd)
  add_cmd("broadcast", broadcast_cmd)
  add_cmd("pingall", pingall_cmd)
  add_cmd("addmaster", addmaster_cmd)
  add_cmd("analytics", analytics_cmd)
  add_cmd("eval", eval_cmd)
  add_cmd("autodel", autodel_cmd)
  add_cmd("target", target_cmd)
  add_cmd("locktitle", locktitle_cmd)
  add_cmd("restart", restart_cmd)
  add_cmd("backup", backup_cmd)
  add_cmd("ai", ai_cmd)
  add_cmd("clearcache", clearcache_cmd)

  # 2. Autonomous Toggles
  add_cmd("ghost", ghost_cmd)
  add_cmd("watchdog", watchdog_toggle_cmd)
  add_cmd("p2pswarm", p2pswarm_cmd)
  add_cmd("mutator", mutator_cmd)
  add_cmd("voicecommander", voicecommander_cmd)
  add_cmd("multicloud", multicloud_cmd)
  add_cmd("profiler", profiler_cmd)

  # 3. Chaos & God-Tier Features
  add_cmd("livetitle", livetitle_cmd)
  add_cmd("glitchtitle", glitchtitle_cmd)
  add_cmd("emojicycle", emojicycle_cmd)
  add_cmd("syndicate", syndicate_cmd)
  add_cmd("shuffle", shuffle_cmd)
  add_cmd("invisible", invisible_cmd)
  add_cmd("multispam", multispam_cmd)
  add_cmd("raidflash", raidflash_cmd)
  add_cmd("stickerbomb_god", stickerbomb_god_cmd)
  add_cmd("autocounter", autocounter_cmd)

  # 4. Ultra Pro God-Level Spam Handlers
  add_cmd("ascii", ascii_cmd)
  add_cmd("hypercycle", hypercycle_cmd)
  add_cmd("voidname", voidname_cmd)
  add_cmd("clusterraid", clusterraid_cmd)

  # 5. All Dynamic Title & Elemental/Confusion Spammer Modes
  all_modes = [
      "spm", "spmemoji", "god", "matrix", "quantum", "galaxy", "beast", "dragon",
      "exotic", "predator", "jungle", "volcano", "storm", "hardware", "aerospace", 
      "occult", "alchemy", "luxury", "cyber", "fire",
      "glitch", "matrix_blood", "galaxy_void", "toxic", "vip_fake"
  ]
  for mode in all_modes:
      add_cmd(mode, build_handler(mode))
      
  return app

async def initialize_bot(token_key):
  try:
      app = construct_app(token_key)
      await app.initialize()
      await app.start()
      bots.append(app.bot)
      apps.append(app)
      return app
  except Exception:
      pass
  return None

async def main():
  global apps, bots
  while True:
      try:
          await asyncio.gather(*(initialize_bot(token) for token in TOKENS))
          if apps:
              await asyncio.gather(*(app.updater.start_polling(drop_pending_updates=True) for app in apps if app.updater))
              await asyncio.Event().wait()
      except Exception as e:
          await asyncio.sleep(2.0)

if __name__ == "__main__":
  try:
      asyncio.run(main())
  except (KeyboardInterrupt, SystemExit):
      for task_list in tasks_matrix.values():
          for t in task_list: t.cancel()
      sys.exit(0)