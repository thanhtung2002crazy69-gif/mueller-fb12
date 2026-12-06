"""
Chay 1 lan: kiem tra Games Island co FB12 chua, neu co thi gui thong bao ntfy.
GitHub Actions goi script nay moi ~5 phut.
"""
import os
import sys
import urllib.request

URL = "https://games-island.eu/c/Kartenspiele/Dragon-Ball-TCG?Sortierung=6"
KEYWORDS = ["(fb12)", "reach the god"]
CHECK_KEYWORD = "dragonball super card game"  # san pham da co -> de biet script doc duoc trang
NTFY_TOPIC = os.environ.get("NTFY_TOPIC", "")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept-Language": "de-DE,de;q=0.9",
}


def notify(title, msg, priority="urgent"):
    if not NTFY_TOPIC:
        print("Chua cai NTFY_TOPIC -> khong gui thong bao.")
        return
    req = urllib.request.Request(
        f"https://ntfy.sh/{NTFY_TOPIC}",
        data=msg.encode("utf-8"),
        headers={"Title": title, "Priority": priority, "Click": URL},
    )
    urllib.request.urlopen(req, timeout=15)


def main():
    if "--test" in sys.argv:
        notify("Test FB12", "Thong bao hoat dong!", priority="default")
        print("Da gui thong bao test.")
        return

    req = urllib.request.Request(URL, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode("utf-8", errors="ignore").lower()

    found = [k for k in KEYWORDS if k in html]
    if found:
        print(f"TIM THAY: {found}")
        notify("FB12 da len Games Island!", f"Tim thay {found} - bam de mo trang")
        return

    if CHECK_KEYWORD not in html:
        # Khong doc duoc danh sach (bi chan / trang doi) -> bao loi de GitHub gui email
        print("CANH BAO: khong thay san pham nao trong trang.")
        sys.exit(1)

    print("Chua co FB12.")


if __name__ == "__main__":
    main()
