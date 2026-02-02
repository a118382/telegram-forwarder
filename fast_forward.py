from telethon import TelegramClient, events
import time
import sys
import os

# 1. 基础配置（使用环境变量，更安全）
api_id = int(os.getenv('TELEGRAM_API_ID', '2040'))
api_hash = os.getenv('TELEGRAM_API_HASH', 'b18441a1ff607e10c989891a5462e627')

# 2. 频道配置（使用环境变量）
source_chat = os.getenv('SOURCE_CHAT', '-1001693268862,-1001802172166,-1001980741760,-1001316299463,-1001605729353,-1001320622866,-1002105359691,-1001172114517,-1001517067467,-1001962487546')
target_chat = os.getenv('TARGET_CHAT', '-1003662771730')

# 3. 启动客户端（Heroku 海外节点无需代理）
client = TelegramClient('my_auth_session', api_id, api_hash)

@client.on(events.NewMessage(chats=source_chat))
async def my_handler(event):
    try:
        await client.send_message(target_chat, event.message)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 检测到新消息并已转发")
    except Exception as e:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] 转发失败: {str(e)}")

print("脚本已启动...")
print(f"监听频道: {source_chat}")
print(f"转发目标: {target_chat}")

try:
    with client:
        client.run_until_disconnected()
except KeyboardInterrupt:
    print("脚本已手动停止")
except Exception as e:
    print(f"脚本运行出错: {str(e)}")
    sys.exit(1)