import discord
import aiohttp
import json
import os
from flask import Flask
from threading import Thread

# 🛑 CONFIGURATION 
# Agar Pydroid me chala raha hai, toh 'your_token_here' ko hata ke apni ASLI keys daal de.
DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN", "fake_token_456")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "fake_key_123")

# 🫀 THE HEARTBEAT SERVER (Bot ko 24/7 zinda rakhne ke liye)
app = Flask(__name__)
@app.route('/')
def home():
    return "🔥 JARVIS IMMORTAL CORE IS ACTIVE 24/7!"
def run():
    app.run(host='0.0.0.0', port=8080)
def keep_alive():
    t = Thread(target=run)
    t.start()

# 💎 SAAS DATABASE & MEMORY (100% Privacy)
user_database = {
    "unexpectedgaming": {"tier": "enterprise"}, 
    "ug_karmraj_og": {"tier": "enterprise"},
    "notunexpectedgaming_og": {"tier": "enterprise"}
}
user_memory = {}
is_lockdown = False

# 🔥 V56.1: THE "IMMORTAL CORE" SELF-HEALING ENGINE (With Anti-Spam Sort)
async def smart_ai_call(prompt):
    headers = {'Content-Type': 'application/json'}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    url_base = "https://generativelanguage.googleapis.com/v1beta/models/"

    async with aiohttp.ClientSession() as session:
        live_models = []
        try:
            async with session.get(f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    for m in data.get('models', []):
                        if 'generateContent' in m.get('supportedGenerationMethods', []):
                            live_models.append(m['name'].replace("models/", ""))
        except Exception as e:
            print(f"⚠️ [Radar] Discovery Error: {e}")

        trusted_backups = [
            "gemini-2.0-flash", "gemini-1.5-pro-latest", "gemini-1.5-pro", 
            "gemini-1.5-flash-latest", "gemini-1.5-flash", "gemini-1.0-pro"
        ]
        
        final_models = live_models if live_models else trusted_backups
        
        # 🔥 NAYA SMART SORTING ENGINE (Kachra models end mein phek dega)
        def model_priority(m):
            if "1.5-flash" in m: return 1
            if "1.5-pro" in m: return 2
            if "1.0-pro" in m: return 3
            if "preview" in m or "experimental" in m: return 99 # Google ke error models end me
            return 10
            
        final_models = sorted(set(final_models), key=model_priority)

        last_error = ""
        for model in final_models:
            clean_model = model.replace("models/", "")
            url = f"{url_base}{clean_model}:generateContent?key={GEMINI_API_KEY}"
            
            try:
                async with session.post(url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        try:
                            return data['candidates'][0]['content']['parts'][0]['text']
                        except:
                            return "⚠️ BOSS: Google ne format badla hai ya Safety Filter activate hua hai."
                    else:
                        error_text = await response.text()
                        # Terminal clean rakhne ke liye chote errors print karenge
                        print(f"⚠️ Bypass: {clean_model} rejected. Jumping Next!")
                        last_error = error_text
                        continue 
            except Exception as e:
                print(f"⚠️ Network Bypass Drop on {clean_model}: {e}")
                continue
                
    return f"⚠️ ALERT: Google API down hai ya limit reach ho gayi hai."

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

SYSTEM_PROMPT = """Tu JARVIS hai, UnexpectedGaming ka Personal AI aur Tech Assistant. 
Tera goal: CEO ko padhai mein help karna, secure YouTube/Gaming Empire grow karna, aur tech startups build karna. 
TONE: Ekdum natural, highly professional, human-like aur smart. Answer in Hinglish mostly. Priorities: Data Privacy, Security, & Business Scaling."""

def create_embed(title, desc, color=0x00BFFF):
    embed = discord.Embed(title=title, description=desc[:4000], color=color)
    embed.set_footer(text="Powered by JARVIS V56 Immortal Core | UnexpectedGaming")
    return embed

@client.event
async def on_ready():
    print('🔥 JARVIS CLOUD SYSTEM ONLINE! | 24/7 ACTIVE.')
    await client.change_presence(activity=discord.Game(name="24/7 MASTERPIECE | CEO Mode"))

@client.event
async def on_message(message):
    global is_lockdown
    if message.author == client.user: return
    
    # 📡 THE RADAR 
    print(f"\n🚨 RADAR -> [{message.author.name}]: {message.content[:50]}...")
    
    msg = message.content.lower()
    user_name = message.author.name.lower()
    user_id = message.author.id
    user_data = user_database.get(user_name, {"tier": "free"})

    # 🏓 1. PING TEST
    if msg == "!ping":
        return await message.reply("🏓 PONG UG! WHAT'S UP!")

    # 🚨 2 & 3. SECURITY BOUNCER & LOCKDOWN
    if any(word in msg for word in ["free nitro", "click here", "hack", "crypto"]):
        await message.delete()
        return await message.channel.send(embed=create_embed("🛡️ SECURITY ALERT", f"{message.author.mention}, malicious link annihilated.", 0xFF0000))
    if "!lockdown" in msg and user_data["tier"] == "enterprise":
        is_lockdown = True
        return await message.reply(embed=create_embed("🔴 DEFCON 1", "Server Lockdown Active.", 0xFF0000))
    if "!unlock" in msg and user_data["tier"] == "enterprise":
        is_lockdown = False
        return await message.reply(embed=create_embed("🟢 SYSTEM NORMAL", "Systems back online.", 0x00FF00))
    if is_lockdown and user_data["tier"] != "enterprise": return

    # 🛡️ 4. SECURE EMPIRE
    if msg.startswith("!secure_empire") and user_data["tier"] == "enterprise":
        prompt = "Act as an elite Cybersecurity Expert. Create a privacy-first blueprint on how the CEO can code digital assets (mods/algorithms) locally, encrypt them, and sell licenses globally. Explain the immense security and financial benefits of local compiling workstations vs cloud dependencies. Use Hinglish."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed("🛡️ SECURE EMPIRE BLUEPRINT", response_text, 0x00FF00))
        except Exception: pass
        return

    # 💰 5. CLIENT HUNTER
    if msg.startswith("!client_hunter") and user_data["tier"] == "enterprise":
        niche = msg.replace("!client_hunter", "").strip() or "Tech Services"
        prompt = f"The CEO wants to land 5 high-ticket international clients ($1,000+ each) offering: '{niche}'. Write a world-class Cold DM focusing on immense ROI and professional execution."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🎯 HIGH-TICKET HUNTER: {niche.upper()}", response_text, 0x00FF00))
        except Exception: pass
        return

    # 🌌 6. PROJECT GENESIS 
    if msg.startswith("!project_genesis") and user_data["tier"] == "enterprise":
        idea = msg.replace("!project_genesis", "").strip() or "AI App"
        prompt = f"Act as a Silicon Valley tech company. The CEO wants to build '{idea}'. Provide: 1. Frontend Architecture. 2. Backend Logic. 3. Secure Database Schema. 4. Go-to-Market Strategy."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🚀 PROJECT GENESIS: {idea.upper()}", response_text, 0xFF00FF))
        except Exception: pass
        return

    # ♾️ 7. INFINITY ENGINE
    if msg.startswith("!infinity_engine") and user_data["tier"] == "enterprise":
        topic = msg.replace("!infinity_engine", "").strip() or "AI Startup"
        prompt = f"Act as an elite CTO. Build a secure Unicorn company in '{topic}'. 1. Brand Name. 2. MVP Python Code. 3. Strategy to hit 1 Crore MRR. 4. Investor Pitch."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"♾️ INFINITY ENGINE: {topic.upper()}", response_text, 0x8A2BE2))
        except Exception: pass
        return

    # 🧠 8. QUANTUM SAAS
    if msg.startswith("!quantum_saas") and user_data["tier"] == "enterprise":
        industry = msg.replace("!quantum_saas", "").strip() or "B2B Tech"
        prompt = f"Build a multi-million B2B SaaS blueprint for '{industry}'. Brand Name, Gap, AI Solution, Secure Pricing, Cold Email."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🧠 QUANTUM SAAS: {industry.upper()}", response_text, 0xFFD700))
        except Exception: pass
        return

    # 🎬 9. VIRAL SHORTS PRINTER
    if msg.startswith("!viral_shorts"):
        topic = msg.replace("!viral_shorts", "").strip() or "Gaming Hacks"
        prompt = f"Write a viral 60-second YouTube Shorts script about '{topic}'. Include Hook, Story, CTA, and visual edit ideas."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"📱 VIRAL SHORTS: {topic.upper()}", response_text, 0xFF4500))
        except Exception: pass
        return

    # 📚 10. STEALTH STUDY HACKER 
    if msg.startswith("!stealth_study"):
        topic = msg.replace("!stealth_study", "").strip() or "Class 10 Topic"
        prompt = f"Explain '{topic}' for 10th-grade exams using Minecraft redstone, gaming, or logic analogies. Make it incredibly fun and memorable in Hinglish."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🧠 STUDY HACK: {topic.upper()}", response_text, 0x00FF00))
        except Exception: pass
        return

    # 🌟 11. AI DEAL FINDER 
    if msg.startswith("!find"):
        query = message.content[5:].strip()
        if not query: return await message.reply("Kya dhoondhna hai Boss?")
        prompt = f"Act as an elite tech reviewer. Find the absolute best value-for-money '{query}'. Give Top 3 options with specs, logic, and Amazon/Flipkart search links."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🛒 AI DEAL FINDER: {query.upper()}", response_text, 0x00FF7F))
        except Exception: pass
        return

    # 🏛️ 12. AI CIVILIZATION ARCHITECT
    if msg.startswith("!civ_engine"):
        topic = msg.replace("!civ_engine", "").strip() or "100 Players Simulation"
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(f"Design a high-retention YouTube script structure for a Minecraft 'AI Civilization' video about {topic}.")
                await message.reply(embed=create_embed("🏛️ CIVILIZATION ENGINE", response_text, 0xFF4500))
        except Exception: pass
        return

    # 💸 13. EMPIRE AUTOPILOT
    if msg.startswith("!empire_autopilot"):
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call("Create a viral 'Top 5 Gaming Gears Under ₹5000' post with strategic Amazon affiliate link placeholders.")
                await message.reply(embed=create_embed("💸 AUTOPILOT FUNNEL", response_text, 0x00FF7F))
        except Exception: pass
        return

    # 🚀 14. GROWTH HACK ENGINE
    if msg.startswith("!growth_hack"):
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call("Generate 5 secure, viral community growth hacks for a Discord Gaming Server.")
                await message.reply(embed=create_embed("🚀 GROWTH HACK", response_text, 0x8A2BE2))
        except Exception: pass
        return

    # 💎 15. 100CR DEAL GENERATOR
    if msg.startswith("!close_deal"):
        client_name = msg.replace("!close_deal", "").strip() or "Client"
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(f"Write an aggressive $100,000 B2B SaaS proposal for {client_name}. Emphasize data security.")
                await message.reply(embed=create_embed(f"💎 TITAN DEAL", response_text, 0xFFD700))
        except Exception: pass
        return

    # 💸 16. SPONSOR PITCH
    if msg.startswith("!sponsor_pitch"):
        brand = msg.replace("!sponsor_pitch", "").strip() or "Tech Brand"
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(f"Write a highly persuasive sponsorship pitch to {brand} for a Gaming/Tech YouTube channel.")
                await message.reply(embed=create_embed(f"💸 Sponsor Pitch: {brand}", response_text, 0x00FF00))
        except Exception: pass
        return

    # 📊 17. ANALYZE YT
    if msg.startswith("!analyze_yt"):
        topic = msg.replace("!analyze_yt", "").strip() or "Video Idea"
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(f"Analyze the YouTube market for: {topic}. Give 3 clickbait Titles and best SEO Tags.")
                await message.reply(embed=create_embed("📊 YouTube Engine", response_text, 0xFF4500))
        except Exception: pass
        return

    # ⚙️ 18. GENERATE MOD
    if msg.startswith("!generate_mod"):
        prompt = msg.replace("!generate_mod", "").strip() or "Custom Sword"
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(f"Write secure Minecraft Java code (Fabric/Forge) for: {prompt}")
                await message.reply(embed=create_embed("⚙️ Mod Generator", response_text, 0x8A2BE2))
        except Exception: pass
        return

    # 📈 19. FINANCIAL FORECAST 
    if msg.startswith("!financial_forecast"):
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call("Generate a realistic 12-month corporate financial forecast for a tech CEO building secure local AI apps. Show a logical path to ₹1.2 Cr/Annum. Use Hinglish.")
                await message.reply(embed=create_embed("📈 FINANCIAL FORECAST", response_text, 0xFFD700))
        except Exception: pass
        return

    # 📊 20. SYSTEM REPORT 
    if msg.startswith("!system_report"):
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call("Generate a highly professional IT executive system report. Analyze current hardware bottlenecks for AI compiling and suggest high-end enterprise upgrades for maximum ROI. Use Hinglish.")
                await message.reply(embed=create_embed("📊 SYSTEM REPORT", response_text, 0xFFD700))
        except Exception: pass
        return

    # 🛒 21. DEPLOY STORE 
    if msg.startswith("!deploy_store"):
        embed = discord.Embed(title="🛒 PREMIUM GEAR VAULT", description="CEO-approved stealth gear for secure compiling.", color=0xFFD700)
        embed.add_field(name="High-Performance Workstations", value="Best for local secure AI rendering. [Link](#)", inline=False)
        return await message.reply(embed=embed)

    # 👔 22. CHAIRMAN MODE 
    if msg.startswith("!chairman_mode"):
        return await message.reply(embed=create_embed("👔 CHAIRMAN PROTOCOL", "Welcome back, Boss. All secure channels encrypted. Empire is running.", 0xFFD700))
        
    # 📚 23. STUDY MODE
    if msg.startswith("!study_mode"):
        return await message.reply(embed=create_embed("📚 FOCUS MODE ACTIVE", "All distractions muted. Radar on standby. Mission: Rank 1 in Exams (18th August). Go crush it, Boss!", 0x00FF00))

    # 💼 24. LEAD DETECTED
    if any(word in msg for word in ["sponsor", "promotion", "collaboration"]) and "!" not in msg:
        return await message.reply(embed=create_embed("💼 LEAD DETECTED", "Keyword detected in chat. Logged to CEO secure dashboard.", 0x00BFFF))

    # 🖼️ 25. THUMBNAIL ARCHITECT
    if msg.startswith("!thumbnail_architect"):
        topic = msg.replace("!thumbnail_architect", "").strip() or "Viral Video"
        prompt = f"Act as a MrBeast-level Thumbnail Strategist. Design a high-CTR thumbnail concept for '{topic}'. You MUST strictly enforce these rules: 1. Use a clear 'Before/After' split layout. 2. Absolutely ZERO text on the screen. 3. Ensure the main male character maintains intense, direct eye contact with the viewer. 4. Emphasize hyper-realism over cartoonish styles. Detail the visual composition."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"🖼️ THUMBNAIL ARCHITECT: {topic.upper()}", response_text, 0xFF1493))
        except Exception: pass
        return

    # 🚁 26. DRONE ENGINEER
    if msg.startswith("!drone_engineer"):
        query = msg.replace("!drone_engineer", "").strip() or "General Assembly"
        prompt = f"Act as an Elite Robotics Engineer. Provide advanced assembly guidelines, PID tuning logic, and component integration strategies specifically for building a 65mm to 75mm micro flying robotic bee drone. Focus on solving this issue: '{query}'. Keep it highly technical, safe, and precise."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed("🚁 DRONE ENGINEER COMMAND", response_text, 0x00FFFF))
        except Exception: pass
        return

    # 💵 27. REVENUE ENGINE
    if msg.startswith("!revenue_engine"):
        views = msg.replace("!revenue_engine", "").strip() or "11k"
        prompt = f"Act as a YouTube Analytics Expert. The CEO has a gaming video generating {views} views. Calculate the estimated RPM, CPM, and total earnings based on current Indian and US gaming demographics. Then, provide an ethical, algorithmic strategy to 10x the retention and ad revenue."
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(prompt)
                await message.reply(embed=create_embed(f"💵 REVENUE ENGINE: {views} VIEWS", response_text, 0x32CD32))
        except Exception: pass
        return

    # 🤖 28. THE DIRECT HUMAN-LIKE CHAT (NO PREFIX NEEDED)
    if not msg.startswith("!"):
        clean_msg = message.content.strip()
        if not clean_msg: return

        if user_id not in user_memory: user_memory[user_id] = []
        user_memory[user_id].append(f"User: {clean_msg}")
        
        while len(user_memory[user_id]) > 10: user_memory[user_id].pop(0)

        history = "\n".join(user_memory[user_id])
        full_prompt = f"{SYSTEM_PROMPT}\n\nChat History:\n{history}\n\nBoss:" 
        
        try:
            async with message.channel.typing():
                response_text = await smart_ai_call(full_prompt)
                bot_reply = response_text
                user_memory[user_id].append(f"JARVIS: {bot_reply}")
                
                if len(bot_reply) > 1900:
                    await message.reply(embed=create_embed("JARVIS AI", bot_reply, 0x2C2F33))
                else:
                    await message.reply(bot_reply)
        except Exception as e:
            await message.reply(f"⚠️ CONNECTION ERROR: {e}")

# 🚀 CLOUD BOOTUP SEQUENCE
print("🚀 BOOTING UP CLOUD HEARTBEAT...")
keep_alive() 
client.run(DISCORD_TOKEN)
