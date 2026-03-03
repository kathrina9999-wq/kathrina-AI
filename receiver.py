import asyncio
import websockets
import os

# الملف ده وظيفته يستقبل الإشارة ويحطها في ملف نصي صغير كود main.py بيراقبه
async def listen():
    uri = "ws://localhost:8765" # ده هنغيره لما نرفع السيرفر المجاني
    while True:
        try:
            async with websockets.connect(uri) as websocket:
                print("تم الاتصال بنجاح.. مستني أوامر كاثرينا")
                while True:
                    msg = await websocket.recv()
                    # لما يوصل رقم (1-5) بنكتبه في ملف مؤقت
                    with open("cmd.txt", "w") as f:
                        f.write(msg)
                    print(f"وصل أمر بتشغيل فيديو رقم: {msg}")
        except:
            await asyncio.sleep(5) # لو السيرفر مش شغال يفضل يحاول كل 5 ثواني

if __name__ == "__main__":
    asyncio.run(listen())
