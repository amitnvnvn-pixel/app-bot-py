import telebot as gizawi
import json, os, datetime

f = '8426775978:AAEyP2uFxJNV5hbMjnIHu1mlWAuV2YdfOv8'
b = gizawi.TeleBot(f)
j = 'database.json'

def g():
    try:
        if os.path.exists(j):
            with open(j,'r',encoding='utf-8') as file:return json.load(file)
    except:pass
    return []

@b.message_handler(commands=['start'])
def w(m):
    b.reply_to(m, "Send the ID or username to search")

@b.message_handler(func=lambda m:True)
def s(m):
    if m.content_type != 'text': return b.reply_to(m, "⚠️ Please send text only")
    
    q = m.text.strip().lower().replace('@','')
    d = g()
    for i in d:
        u,n,p = i.get('username'),i.get('name'),str(i.get('phone'))
        if q in [str(i.get('id')),u,p,f"+{p}"]:
            nv, uv = (n if n and n.lower() != "none" else "No name"), (f"@{u}" if u else "No username")
            dt = datetime.datetime.fromtimestamp(i.get('date',0)).strftime('%Y-%m-%d')
            r = (f"💬 **ID:** `{i.get('id')}`\n"
                 f"📞 **Phone:** `{p}`\n"
                 f"🕓 **Record:** {nv} - {uv}\n"
                 f"📅 **Date:** {dt}")
            return b.reply_to(m,r,parse_mode='Markdown')
    b.reply_to(m, "❌ No data found")
    
if __name__ == '__main__':
    b.infinity_polling()