# 분석주 두 편(휴젤·에실로룩소티카) 릴스 내레이션 (edge-tts, ko-KR-SunHiNeural, GYENC1213과 같은 목소리)
# 실행: python tts_s.py  -> voice\n1..n8.mp3 + voice\marks.json + voice.zip
import asyncio, json, os, shutil, edge_tts
D = os.path.dirname(os.path.abspath(__file__)); 
VOICE, RATE, PITCH = "ko-KR-SunHiNeural", "+22%", "+32Hz"
async def one(V, i, sents):
    c = edge_tts.Communicate(" ".join(sents), VOICE, rate=RATE, pitch=PITCH, boundary="WordBoundary")
    marks = []
    with open(os.path.join(V, f"n{i+1}.mp3"), "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"].endswith("Boundary"):
                marks.append({"s": ch["offset"] / 1e7, "e": (ch["offset"] + ch["duration"]) / 1e7, "text": ch["text"]})
    return marks
async def main():
    for k in ["hugel", "el"]:
        V = os.path.join(D, "voice-" + k); os.makedirs(V, exist_ok=True)
        S = json.load(open(os.path.join(D, f"script-{k}.json"), encoding="utf-8"))
        out = [await one(V, i, s) for i, s in enumerate(S)]
        json.dump(out, open(os.path.join(V, "marks.json"), "w", encoding="utf-8"), ensure_ascii=False)
        shutil.make_archive(os.path.join(D, "voice-" + k), "zip", V)
        for i, m in enumerate(out): print(k, f"n{i+1}", len(m), round(m[-1]["e"], 2))
    print("DONE")
asyncio.run(main())
