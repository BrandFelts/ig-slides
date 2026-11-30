"""Render the Monday 'newsletter is out' story (1080x1920) into stories/newsletter_out.png.
Same look as make_stories.py; posted every Monday 8:30 AM Chicago, after the 8 AM send."""
import pathlib, html
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
AVATAR = ROOT / "assets" / "avatar.jpg"
P = ROOT / "assets" / "photos"
LINE = "This week's newsletter just went out. Fitness, business and whatever cool shit I'm into"
PHOTO, POS = "yard.jpg", "32% 40%"


def page(text, photo, pos):
    t = html.escape(text)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1920px;background:#16181C;font-family:Inter,Arial,sans-serif;position:relative;overflow:hidden">
<img src="file://{P / photo}" style="position:absolute;left:0;top:0;width:1080px;height:1180px;object-fit:cover;object-position:{pos}">
<div style="position:absolute;left:90px;top:1000px;width:900px;box-sizing:border-box;background:#FFFFFF;color:#0F1419;border-radius:40px;padding:52px 60px 58px;box-shadow:0 24px 70px rgba(0,0,0,.45)">
<div style="display:flex;align-items:center;gap:22px">
<img src="file://{AVATAR}" style="width:92px;height:92px;border-radius:46px;object-fit:cover">
<div style="display:flex;flex-direction:column;gap:4px"><div style="font-size:36px;font-weight:700">Brand Felts</div><div style="font-size:31px;color:#536471">Brand Felts Approach</div></div></div>
<p style="margin:34px 0 0 0;font-size:50px;line-height:1.25;font-weight:700">{t}</p>
</div>
<div style="position:absolute;left:0;right:0;top:1535px;text-align:center;color:#FFFFFF;font-size:40px;font-weight:700;line-height:1.3">Sign up now and get the next one<br>+ my confidence framework free</div>
<div style="position:absolute;left:0;right:0;top:1670px;display:flex;justify-content:center"><div style="background:#FFFFFF;color:#0F1419;border-radius:999px;padding:30px 56px;font-size:46px;font-weight:700">Link in bio</div></div>
<div style="position:absolute;left:0;right:0;top:1825px;text-align:center;color:#C9CDD2;font-size:34px">@brandfeltsapproach</div>
</div></body></html>"""


out = ROOT / "stories"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    tmp = out / "_tmp.html"; tmp.write_text(page(LINE, PHOTO, POS))
    pg.goto("file://" + str(tmp)); pg.wait_for_timeout(400)
    pg.screenshot(path=str(out / "newsletter_out.png"))
    tmp.unlink(); b.close()
print("stories/newsletter_out.png")
