import os
import random
from datetime import datetime, timezone, timedelta
import urllib.request
import json

USERNAME = "abhinavvv-hub"
BIRTH_DATE = datetime(2005, 11, 17, tzinfo=timezone.utc)
IST = timezone(timedelta(hours=5, minutes=30))

def get_uptime(now):
    years = now.year - BIRTH_DATE.year
    months = now.month - BIRTH_DATE.month
    days = now.day - BIRTH_DATE.day
    if days < 0:
        months -= 1
        days += 30
    if months < 0:
        years -= 1
        months += 12
    return f"{years} years, {months} months, {days} days", f"{years} years"

def get_github_stats():
    try:
        req = urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            return data.get("public_repos", 12), data.get("followers", 3)
    except Exception:
        return 12, 3

def get_xmas_status(now):
    xmas = datetime(now.year, 12, 25, tzinfo=IST)
    if now > xmas:
        xmas = datetime(now.year + 1, 12, 25, tzinfo=IST)
    diff = (xmas - now).days
    if diff == 0:
        return "🎄 MERRY XMAS!"
    return f"🎅 {diff}d to Xmas"

def generate_snowflakes(count=38):
    flakes = []
    random.seed(42) 
    for i in range(count):
        x = random.randint(15, 985)
        r = round(random.uniform(1.2, 2.8), 1)
        dur = round(random.uniform(6.0, 14.0), 1)
        delay = round(random.uniform(-14.0, 0.0), 1)
        opacity = round(random.uniform(0.35, 0.85), 2)
        flakes.append(
            f'<circle cx="{x}" cy="-10" r="{r}" fill="#cdd6f4" opacity="{opacity}">'
            f'<animate attributeName="cy" from="-10" to="620" dur="{dur}s" begin="{delay}s" repeatCount="indefinite" />'
            f'<animate attributeName="cx" values="{x};{x+12};{x-10};{x}" dur="{dur*0.8:.1f}s" begin="{delay}s" repeatCount="indefinite" />'
            f'</circle>'
        )
    return "\n    ".join(flakes)

def build_svg():
    now = datetime.now(IST)
    uptime_str, short_uptime = get_uptime(now)
    repos, followers = get_github_stats()
    xmas_str = get_xmas_status(now)
    date_str = now.strftime("%H:%M | %a, %d %b")
    snow = generate_snowflakes()

    svg = f'''<svg width="1000" height="610" viewBox="0 0 1000 610" fill="none" xmlns="http://www.w3.org/2000/svg">
  <style>
    .font {{ font-family: 'JetBrains Mono', 'Fira Code', 'Cascadia Code', monospace; }}
    .title {{ font-size: 13px; font-weight: bold; fill: #f9e2af; }}
    .key {{ font-size: 12.5px; font-weight: bold; fill: #cba6f7; }}
    .val {{ font-size: 12.5px; fill: #cdd6f4; }}
    .dim {{ font-size: 11.5px; fill: #a6adc8; }}
    .bar-text {{ font-size: 12px; fill: #cdd6f4; }}
    .spidey-swing {{
      transform-origin: 95px 65px;
      animation: swing 4.2s ease-in-out infinite;
    }}
    .blink {{
      animation: blinker 1.1s step-end infinite;
    }}
    .pulse {{
      animation: pulser 2s ease-in-out infinite;
    }}
    @keyframes swing {{
      0%, 100% {{ transform: rotate(-6deg); }}
      50% {{ transform: rotate(6deg); }}
    }}
    @keyframes blinker {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0; }}
    }}
    @keyframes pulser {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.4; }}
    }}
  </style>

  <!-- Outer Hyprland Backdrop -->
  <rect width="1000" height="610" rx="14" fill="#11111b" />

  <!-- Top Waybar -->
  <rect x="16" y="14" width="968" height="32" rx="8" fill="#181825" stroke="#313244" stroke-width="1"/>
  <!-- Workspace Pills -->
  <rect x="26" y="22" width="26" height="16" rx="8" fill="#f38ba8"/>
  <circle cx="62" cy="30" r="3.5" fill="#45475a"/>
  <circle cx="74" cy="30" r="3.5" fill="#45475a"/>
  <circle cx="86" cy="30" r="3.5" fill="#45475a"/>
  <circle cx="98" cy="30" r="3.5" fill="#a6e3a1"/>
  <text x="114" y="34" class="font dim" fill="#f38ba8">🕸️ Spidey-WM</text>

  <!-- Center Waybar Clock & Xmas Countdown -->
  <text x="415" y="34" class="font val">🕒 {date_str}  |  {xmas_str}</text>

  <!-- Right Waybar System Metrics -->
  <text x="745" y="34" class="font dim">📦 {repos} repos  |  👤 {USERNAME}  |  🔋 100%</text>

  <!-- ================= TOP LEFT PANE: kitty - neofetch ================= -->
  <rect x="16" y="58" width="476" height="295" rx="10" fill="#181825" stroke="#f38ba8" stroke-width="1.5"/>
  <!-- Window Dots & Title -->
  <circle cx="34" cy="74" r="5" fill="#f38ba8"/>
  <circle cx="50" cy="74" r="5" fill="#f9e2af"/>
  <circle cx="66" cy="74" r="5" fill="#a6e3a1"/>
  <text x="200" y="78" class="font title">kitty — neofetch 🎅</text>

  <!-- Swinging Christmas Spider-Man (Vector Pixel/Comic Mashup) -->
  <g class="spidey-swing">
    <!-- Web Thread anchored to top of pane -->
    <line x1="95" y1="59" x2="95" y2="145" stroke="#cdd6f4" stroke-width="1.5" stroke-dasharray="3,2"/>
    <!-- Upside-down Spider-Man Body -->
    <!-- Legs (Blue/Red) -->
    <path d="M85 145 L78 165 L86 175" stroke="#1e66f5" stroke-width="7" stroke-linecap="round" fill="none"/>
    <path d="M105 145 L112 165 L104 175" stroke="#1e66f5" stroke-width="7" stroke-linecap="round" fill="none"/>
    <!-- Torso (Red with Spider emblem) -->
    <rect x="81" y="168" width="28" height="32" rx="8" fill="#d20f39"/>
    <path d="M81 174 L81 196 M109 174 L109 196" stroke="#1e66f5" stroke-width="4"/>
    <!-- Little Black Spider -->
    <circle cx="95" cy="184" r="3" fill="#11111b"/>
    <path d="M90 180 L100 188 M100 180 L90 188 M89 184 L101 184" stroke="#11111b" stroke-width="1.2"/>
    <!-- Thwip Arm -->
    <path d="M81 176 L64 195" stroke="#d20f39" stroke-width="6" stroke-linecap="round"/>
    <path d="M109 176 L124 192" stroke="#d20f39" stroke-width="6" stroke-linecap="round"/>
    <!-- Web blast -->
    <path d="M64 195 Q 45 205 32 195" stroke="#cdd6f4" stroke-width="1.5" fill="none"/>
    <!-- Head (Upside down) -->
    <ellipse cx="95" cy="210" rx="13" ry="15" fill="#d20f39" stroke="#11111b" stroke-width="1.2"/>
    <!-- Iconic White Spidey Eyes -->
    <path d="M85 208 Q 89 216 93 211 Q 89 205 85 208 Z" fill="#ffffff" stroke="#11111b" stroke-width="1.2"/>
    <path d="M105 208 Q 101 216 97 211 Q 101 205 105 208 Z" fill="#ffffff" stroke="#11111b" stroke-width="1.2"/>
    <!-- Santa Hat hanging down! -->
    <path d="M81 218 Q 95 242 114 234 Q 105 224 109 218 Z" fill="#d20f39"/>
    <!-- White Fluffy Trim -->
    <rect x="80" y="216" width="30" height="6" rx="3" fill="#ffffff"/>
    <!-- Pom-pom -->
    <circle cx="115" cy="235" r="4.5" fill="#ffffff"/>
  </g>

  <!-- Neofetch Text Info -->
  <text x="165" y="112" class="font" font-size="13.5" font-weight="bold" fill="#f38ba8">abhinav@earth-616</text>
  <text x="165" y="124" class="font dim">──────────────────────────────</text>
  <text x="165" y="144" class="font"><tspan class="key">OS      </tspan><tspan class="val">: Windows 11, Pop OS!, Android 15</tspan></text>
  <text x="165" y="164" class="font"><tspan class="key">Uptime  </tspan><tspan class="val">: {uptime_str}</tspan></text>
  <text x="165" y="184" class="font"><tspan class="key">Host    </tspan><tspan class="val">: BTech @ BIT Mesra</tspan></text>
  <text x="165" y="202" class="font"><tspan class="key">        </tspan><tspan class="val">  BSc @ IIT Guwahati</tspan></text>
  <text x="165" y="222" class="font"><tspan class="key">Langs   </tspan><tspan class="val">: C++, Python, Java, JS, SQL, LaTeX</tspan></text>
  <text x="165" y="242" class="font"><tspan class="key">Email   </tspan><tspan class="val">: abhinav.kr.1024@gmail.com</tspan></text>
  <text x="165" y="262" class="font"><tspan class="key">Focus   </tspan><tspan class="val">: Comp. Programming &amp; Quant Finance</tspan></text>
  <text x="165" y="282" class="font"><tspan class="key">Suit    </tspan><tspan class="val">: Symbiote-Santa v2.6 🕸️</tspan></text>

  <!-- Festive Color Palette Blocks -->
  <rect x="165" y="302" width="16" height="14" rx="3" fill="#d20f39"/>
  <rect x="186" y="302" width="16" height="14" rx="3" fill="#a6e3a1"/>
  <rect x="207" y="302" width="16" height="14" rx="3" fill="#f9e2af"/>
  <rect x="228" y="302" width="16" height="14" rx="3" fill="#89b4fa"/>
  <rect x="249" y="302" width="16" height="14" rx="3" fill="#cba6f7"/>
  <rect x="270" y="302" width="16" height="14" rx="3" fill="#f5c2e7"/>
  <rect x="291" y="302" width="16" height="14" rx="3" fill="#cdd6f4"/>

  <!-- ================= TOP RIGHT PANE: kitty - Experience ================= -->
  <rect x="508" y="58" width="476" height="295" rx="10" fill="#181825" stroke="#a6e3a1" stroke-width="1.5"/>
  <circle cx="526" cy="74" r="5" fill="#f38ba8"/>
  <circle cx="542" cy="74" r="5" fill="#f9e2af"/>
  <circle cx="558" cy="74" r="5" fill="#a6e3a1"/>
  <text x="685" y="78" class="font title">kitty — Experience 🎄</text>

  <text x="530" y="114" class="font" font-size="13" fill="#a6e3a1">❯ ~ <tspan fill="#cdd6f4">ls -la ~/Projects/</tspan><tspan class="blink" fill="#f38ba8">█</tspan></text>

  <text x="530" y="148" class="font val"><tspan fill="#f38ba8">● Termfolio</tspan> — Terminal-style GitHub README</text>
  <text x="530" y="180" class="font val"><tspan fill="#89b4fa">● Route Resilience</tspan> — Satellite Imagery &amp; Graph Criticality</text>
  <text x="530" y="212" class="font val"><tspan fill="#a6e3a1">● Marine Unified Platform</tspan> — Data Lakehouse Architecture</text>
  <text x="530" y="244" class="font val"><tspan fill="#cba6f7">● FinMod</tspan> — High-Frequency Limit Order Book</text>
  <text x="530" y="276" class="font val"><tspan fill="#fab387">● Research</tspan> — Hermite Wavelet BVP Solver</text>

  <text x="530" y="318" class="font dim"># Competitive: LeetCode (Abhinav1724_) | CF | CodeChef</text>

  <!-- ================= BOTTOM PANE: kitty - btop ================= -->
  <rect x="16" y="367" width="968" height="227" rx="10" fill="#181825" stroke="#cba6f7" stroke-width="1.5"/>
  <text x="445" y="388" class="font title">kitty — btop (North Pole Cluster)</text>

  <!-- Left Section: Focus / Allocation -->
  <text x="36" y="412" class="font dim" fill="#cba6f7">┌─ Focus / Allocation ────────────────────────────────────┐</text>

  <!-- Bar 1: Software Eng -->
  <text x="42" y="440" class="font bar-text">Software Eng.</text>
  <rect x="165" y="430" width="240" height="10" rx="5" fill="#313244"/>
  <rect x="165" y="430" width="180" height="10" rx="5" fill="#f38ba8">
    <animate attributeName="width" from="0" to="180" dur="1.2s" fill="freeze"/>
  </rect>
  <text x="420" y="440" class="font bar-text">75%</text>

  <!-- Bar 2: Comp Prog -->
  <text x="42" y="468" class="font bar-text">Comp. Prog.</text>
  <rect x="165" y="458" width="240" height="10" rx="5" fill="#313244"/>
  <rect x="165" y="458" width="204" height="10" rx="5" fill="#cba6f7">
    <animate attributeName="width" from="0" to="204" dur="1.4s" fill="freeze"/>
  </rect>
  <text x="420" y="468" class="font bar-text">85%</text>

  <!-- Bar 3: Quant Finance -->
  <text x="42" y="496" class="font bar-text">Quant Finance</text>
  <rect x="165" y="486" width="240" height="10" rx="5" fill="#313244"/>
  <rect x="165" y="486" width="216" height="10" rx="5" fill="#a6e3a1">
    <animate attributeName="width" from="0" to="216" dur="1.6s" fill="freeze"/>
  </rect>
  <text x="420" y="496" class="font bar-text">90%</text>

  <!-- Bar 4: Machine Lrn -->
  <text x="42" y="524" class="font bar-text">Machine Lrn.</text>
  <rect x="165" y="514" width="240" height="10" rx="5" fill="#313244"/>
  <rect x="165" y="514" width="168" height="10" rx="5" fill="#f9e2af">
    <animate attributeName="width" from="0" to="168" dur="1.8s" fill="freeze"/>
  </rect>
  <text x="420" y="524" class="font bar-text">70%</text>

  <text x="42" y="568" class="font dim">🕸️ Powered by Spidey-Sense  |  ⚡ Uptime: {short_uptime}</text>

  <!-- Right Section: Active Threads -->
  <text x="495" y="412" class="font dim" fill="#89b4fa">┌─ Active Threads ────────────────────────────────────────┐</text>
  <text x="505" y="436" class="font" font-size="12" font-weight="bold" fill="#f38ba8">PID    USER      DOMAIN          STATUS        TIME</text>

  <text x="505" y="462" class="font bar-text"><tspan fill="#f38ba8">1024</tspan>   abhinav   System Design   <tspan fill="#a6e3a1" class="pulse">● Running</tspan>     14:20</text>
  <text x="505" y="486" class="font bar-text"><tspan fill="#f38ba8">2048</tspan>   abhinav   Low Lat. Sys    <tspan fill="#a6e3a1" class="pulse">● Running</tspan>     08:45</text>
  <text x="505" y="510" class="font bar-text"><tspan fill="#f38ba8">4096</tspan>   root      Algo. Analy.    <tspan fill="#a6e3a1" class="pulse">● Running</tspan>     99:99</text>
  <text x="505" y="534" class="font bar-text"><tspan fill="#f38ba8">8192</tspan>   abhinav   Deep Learning   <tspan fill="#a6e3a1" class="pulse">● Running</tspan>     05:30</text>

  <text x="505" y="568" class="font dim">&lt;F1&gt; Help  &lt;F2&gt; Setup  &lt;F4&gt; Filter  &lt;Esc&gt; Thwip!</text>

  <!-- Continuous Snowfall Layer -->
  <g>
    {snow}
  </g>
</svg>'''

    with open("spider-term.svg", "w", encoding="utf-8") as f:
        f.write(svg)

if __name__ == "__main__":
    build_svg()
