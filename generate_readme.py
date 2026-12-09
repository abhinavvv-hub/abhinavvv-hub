import json
import random
import urllib.request
from datetime import datetime, timedelta, timezone

# ================= CONFIGURATION =================
USERNAME = "abhinavvv-hub"
BIRTH_DATE = datetime(2005, 11, 17, tzinfo=timezone.utc)
IST = timezone(timedelta(hours=5, minutes=30))
# =================================================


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
    return f"{years}y {months}m {days}d"


def get_github_stats():
    try:
        req = urllib.request.Request(
            f"https://api.github.com/users/{USERNAME}",
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            return data.get("public_repos", 12), data.get("followers", 3)
    except Exception:
        return 12, 3


def get_xmas_badge(now):
    xmas = datetime(now.year, 12, 25, tzinfo=IST)
    if now > xmas:
        xmas = datetime(now.year + 1, 12, 25, tzinfo=IST)
    days_left = (xmas - now).days
    if days_left == 0:
        return "MERRY CHRISTMAS"
    return f"{days_left} DAYS TO XMAS"


def generate_snow(count=48):
    flakes = []
    random.seed(1024)
    for _ in range(count):
        x = random.randint(20, 980)
        r = round(random.uniform(1.4, 3.2), 1)
        dur = round(random.uniform(7.0, 15.0), 1)
        delay = round(random.uniform(-15.0, 0.0), 1)
        op = round(random.uniform(0.3, 0.85), 2)
        flakes.append(
            f'<circle cx="{x}" cy="-12" r="{r}" fill="#f8fafc" opacity="{op}">'
            f'<animate attributeName="cy" from="-12" to="860" dur="{dur}s" begin="{delay}s" repeatCount="indefinite" />'
            f'<animate attributeName="cx" values="{x};{x+18};{x-14};{x}" dur="{dur*0.75:.1f}s" begin="{delay}s" repeatCount="indefinite" />'
            f"</circle>"
        )
    return "\n      ".join(flakes)


def build_svg():
    now = datetime.now(IST)
    uptime = get_uptime(now)
    repos, followers = get_github_stats()
    xmas_badge = get_xmas_badge(now)
    updated_str = now.strftime("%d %b %Y • %H:%M IST")
    snow = generate_snow()

    svg = f'''<svg width="1000" height="840" viewBox="0 0 1000 840" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Night Sky & Festive Gradients -->
    <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#070d19"/>
      <stop offset="55%" stop-color="#0d1b2a"/>
      <stop offset="100%" stop-color="#132238"/>
    </linearGradient>

    <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#fef08a" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="cardGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#16243b" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#0f172a" stop-opacity="0.92"/>
    </linearGradient>

    <linearGradient id="spideyRed" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ef4444"/>
      <stop offset="100%" stop-color="#991b1b"/>
    </linearGradient>

    <linearGradient id="spideyBlue" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2563eb"/>
      <stop offset="100%" stop-color="#1e3a8a"/>
    </linearGradient>

    <linearGradient id="accentGold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="100%" stop-color="#ef4444"/>
    </linearGradient>

    <clipPath id="pageClip">
      <rect width="1000" height="840" rx="18"/>
    </clipPath>
  </defs>

  <g clip-path="url(#pageClip)">
    <!-- Background Sky -->
    <rect width="1000" height="840" fill="url(#skyGrad)"/>
    <circle cx="830" cy="115" r="140" fill="url(#moonGlow)"/>
    <circle cx="830" cy="115" r="34" fill="#fef9c3" opacity="0.9"/>

    <!-- Subtle Snow-Capped Rooftop Silhouette at Bottom -->
    <path d="M0 770 L180 735 L360 765 L560 725 L770 760 L1000 730 L1000 840 L0 840 Z" fill="#09111e"/>
    <path d="M0 770 L180 735 L360 765 L560 725 L770 760 L1000 730 L1000 739 L770 769 L560 734 L360 774 L180 744 L0 779 Z" fill="#e2e8f0" opacity="0.75"/>

    <!-- Warm Lit Rooftop Windows -->
    <rect x="110" y="762" width="22" height="18" rx="3" fill="#fde047" opacity="0.75"/>
    <rect x="142" y="758" width="22" height="18" rx="3" fill="#fde047" opacity="0.5"/>
    <rect x="620" y="756" width="24" height="18" rx="3" fill="#fde047" opacity="0.7"/>
    <rect x="654" y="760" width="24" height="18" rx="3" fill="#fde047" opacity="0.45"/>

    <!-- Top Navigation / Status Strip -->
    <rect x="36" y="26" width="928" height="44" rx="12" fill="#0f172a" fill-opacity="0.8" stroke="#334155" stroke-width="1"/>
    <circle cx="58" cy="48" r="5" fill="#ef4444"/>
    <text x="72" y="52" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="13" font-weight="700" fill="#f8fafc" letter-spacing="0.5">ABHINAV KUMAR</text>
    <text x="195" y="52" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="12" fill="#94a3b8">/ {USERNAME} • CGPA 8.83</text>

    <!-- Festive Pill Badge -->
    <rect x="635" y="35" width="142" height="26" rx="13" fill="#dc2626" fill-opacity="0.22" stroke="#f87171" stroke-width="1"/>
    <text x="706" y="52" text-anchor="middle" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11" font-weight="700" fill="#fca5a5" letter-spacing="0.6">{xmas_badge}</text>

    <text x="946" y="52" text-anchor="end" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11.5" fill="#94a3b8">{updated_str}</text>

    <!-- Hero Section -->
    <text x="36" y="118" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="34" font-weight="800" fill="#f8fafc">Scientific Computing &amp; Competitive Code</text>
    <text x="36" y="148" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="15" fill="#cbd5e1">CSE @ BIT Mesra (Patna)  •  2300+ CP Problems  •  Python, C++, C, Java</text>
    <text x="36" y="172" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="13.5" fill="#94a3b8">PyTorch, NumPy, SciPy, Linux, Git, LaTeX  |  abhinav.kr.1024@gmail.com</text>

    <!-- ================= 4 STAT CARDS ROW ================= -->
    <!-- Card 1: Uptime -->
    <rect x="36" y="200" width="218" height="96" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <text x="54" y="228" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11.5" font-weight="600" fill="#94a3b8" letter-spacing="0.6">SYSTEM UPTIME</text>
    <text x="54" y="262" font-family="'Segoe UI', Inter, sans-serif" font-size="24" font-weight="800" fill="#f8fafc">{uptime}</text>
    <text x="54" y="283" font-family="'Segoe UI', Inter, sans-serif" font-size="11.5" fill="#38bdf8">CGPA 8.83 • Patna, India</text>

    <!-- Card 2: Public Repos -->
    <rect x="273" y="200" width="218" height="96" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <text x="291" y="228" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11.5" font-weight="600" fill="#94a3b8" letter-spacing="0.6">PUBLIC REPOSITORIES</text>
    <text x="291" y="262" font-family="'Segoe UI', Inter, sans-serif" font-size="24" font-weight="800" fill="#f8fafc">{repos}</text>
    <text x="291" y="283" font-family="'Segoe UI', Inter, sans-serif" font-size="11.5" fill="#4ade80">PINNs, C++23 &amp; wavelets</text>

    <!-- Card 3: Followers -->
    <rect x="510" y="200" width="218" height="96" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <text x="528" y="228" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11.5" font-weight="600" fill="#94a3b8" letter-spacing="0.6">GITHUB FOLLOWERS</text>
    <text x="528" y="262" font-family="'Segoe UI', Inter, sans-serif" font-size="24" font-weight="800" fill="#f8fafc">{followers}</text>
    <text x="528" y="283" font-family="'Segoe UI', Inter, sans-serif" font-size="11.5" fill="#facc15">2300+ CP problems solved</text>

    <!-- Card 4: Holiday Mode -->
    <rect x="747" y="200" width="217" height="96" rx="14" fill="url(#cardGrad)" stroke="#ef4444" stroke-opacity="0.55" stroke-width="1.2"/>
    <text x="765" y="228" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="11.5" font-weight="600" fill="#fca5a5" letter-spacing="0.6">HOLIDAY MODE</text>
    <text x="765" y="262" font-family="'Segoe UI', Inter, sans-serif" font-size="22" font-weight="800" fill="#f8fafc">SANTA SPIDEY</text>
    <text x="765" y="283" font-family="'Segoe UI', Inter, sans-serif" font-size="11.5" fill="#fca5a5">Swinging on patrol</text>

    <!-- ================= PROJECTS SHOWCASE SECTION ================= -->
    <text x="36" y="336" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="18" font-weight="700" fill="#f8fafc">Projects, Research &amp; Highlights</text>

    <!-- Project 1: PINN Droplet Combustion -->
    <rect x="36" y="354" width="298" height="118" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <circle cx="58" cy="380" r="5" fill="#38bdf8"/>
    <text x="72" y="385" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#f8fafc">Droplet Combustion PINN</text>
    <text x="54" y="410" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">Microgravity combustion PINN with</text>
    <text x="54" y="428" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">Fourier features; NASA PSI-68 next.</text>
    <text x="54" y="456" font-family="'Segoe UI', Inter, sans-serif" font-size="11" font-weight="600" fill="#38bdf8">PYTORCH • NUMPY • SCIPY</text>

    <!-- Project 2: C++23 ML Library -->
    <rect x="351" y="354" width="298" height="118" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <circle cx="373" cy="380" r="5" fill="#4ade80"/>
    <text x="387" y="385" font-family="'Segoe UI', Inter, sans-serif" font-size="15" font-weight="700" fill="#f8fafc">C++23 ML Library</text>
    <text x="369" y="410" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">Header-only matrix, LU &amp; blocked</text>
    <text x="369" y="428" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">mul, linear &amp; logistic regression.</text>
    <text x="369" y="456" font-family="'Segoe UI', Inter, sans-serif" font-size="11" font-weight="600" fill="#4ade80">C++23 • PYTHON • GIT</text>

    <!-- Project 3: Hermite Wavelet Research -->
    <rect x="666" y="354" width="298" height="118" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <circle cx="688" cy="380" r="5" fill="#c084fc"/>
    <text x="702" y="385" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#f8fafc">Wavelet Galerkin Solver</text>
    <text x="684" y="410" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">Hermite cubic splines on Shishkin</text>
    <text x="684" y="428" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">mesh; submitted to JAMC (2026).</text>
    <text x="684" y="456" font-family="'Segoe UI', Inter, sans-serif" font-size="11" font-weight="600" fill="#c084fc">RESEARCH INTERN • JAMC</text>

    <!-- Row 2 Left: Competitive Programming -->
    <rect x="36" y="488" width="455" height="96" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <circle cx="58" cy="514" r="5" fill="#f59e0b"/>
    <text x="72" y="519" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#f8fafc">Competitive Programming</text>
    <text x="54" y="544" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">CF Specialist • AtCoder 4 kyu • CodeChef 3★ • LeetCode Guardian</text>
    <text x="54" y="568" font-family="'Segoe UI', Inter, sans-serif" font-size="11" font-weight="600" fill="#f59e0b">DP • GRAPHS • RANGE QUERIES</text>

    <!-- Row 2 Right: Semi-Finalist Highlights -->
    <rect x="509" y="488" width="455" height="96" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <circle cx="531" cy="514" r="5" fill="#f87171"/>
    <text x="545" y="519" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="15" font-weight="700" fill="#f8fafc">Contest Semi-Finalist</text>
    <text x="527" y="544" font-family="'Segoe UI', Inter, sans-serif" font-size="12.5" fill="#cbd5e1">Meta Hacker Cup '25 (186th) • Google Big Code '26 • Flipkart Grid 8.0</text>
    <text x="527" y="568" font-family="'Segoe UI', Inter, sans-serif" font-size="11" font-weight="600" fill="#f87171">ALGORITHMS • C++ OPTIMIZATION</text>

    <!-- ================= SKILL ALLOCATION BARS ================= -->
    <rect x="36" y="602" width="928" height="114" rx="14" fill="url(#cardGrad)" stroke="#334155" stroke-width="1"/>
    <text x="56" y="628" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="13" font-weight="700" fill="#f8fafc">Core Stack &amp; Focus</text>

    <!-- Bar 1: Python & SciPy -->
    <text x="56" y="656" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="12" fill="#cbd5e1">Python, NumPy, SciPy (90%)</text>
    <rect x="225" y="646" width="225" height="9" rx="4.5" fill="#1e293b"/>
    <rect x="225" y="646" width="202" height="9" rx="4.5" fill="#38bdf8"/>

    <!-- Bar 2: C++ & Algorithms -->
    <text x="490" y="656" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="12" fill="#cbd5e1">C++ &amp; Algorithms (90%)</text>
    <rect x="665" y="646" width="275" height="9" rx="4.5" fill="#1e293b"/>
    <rect x="665" y="646" width="248" height="9" rx="4.5" fill="#c084fc"/>

    <!-- Bar 3: PyTorch & PINNs -->
    <text x="56" y="688" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="12" fill="#cbd5e1">PyTorch &amp; PINNs (80%)</text>
    <rect x="225" y="678" width="225" height="9" rx="4.5" fill="#1e293b"/>
    <rect x="225" y="678" width="180" height="9" rx="4.5" fill="#4ade80"/>

    <!-- Bar 4: Linux, Git & LaTeX -->
    <text x="490" y="688" font-family="'Segoe UI', Inter, system-ui, sans-serif" font-size="12" fill="#cbd5e1">Linux, Git &amp; LaTeX (85%)</text>
    <rect x="665" y="678" width="275" height="9" rx="4.5" fill="#1e293b"/>
    <rect x="665" y="678" width="234" height="9" rx="4.5" fill="#f59e0b"/>

    <!-- ================= PERIODIC SWINGING CHRISTMAS SPIDER-MAN ================= -->
    <!-- Swings across from left to right periodically every 11s (pauses offscreen in between) -->
    <g>
      <animateTransform
        attributeName="transform"
        type="translate"
        values="-260,0; -260,0; 340,-35; 860,10; 1260,40; 1260,0"
        keyTimes="0; 0.35; 0.52; 0.68; 0.82; 1"
        dur="11s"
        repeatCount="indefinite" />

      <!-- Web Line anchored high above -->
      <line x1="120" y1="-120" x2="120" y2="95" stroke="#f8fafc" stroke-width="2" stroke-dasharray="4,2" opacity="0.85"/>

      <!-- Detailed Illustrated Christmas Spider-Man (Hanging & Swinging) -->
      <g transform="translate(120, 95)">
        <!-- Gift Sack slung over shoulder -->
        <path d="M12 22 C36 16, 52 38, 44 62 C36 78, 10 74, 6 52 C4 38, 6 26, 12 22 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>
        <path d="M8 24 L18 20 L15 30 Z" fill="#facc15"/>
        <ellipse cx="13" cy="24" rx="7" ry="3" fill="#fef08a"/>

        <!-- Back / Extended Leg -->
        <path d="M-8 14 L-32 -8 L-52 -2" stroke="url(#spideyBlue)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M-32 -8 L-52 -2" stroke="url(#spideyRed)" stroke-width="11" stroke-linecap="round"/>

        <!-- Front Bent Leg -->
        <path d="M10 16 L28 4 L34 26" stroke="url(#spideyBlue)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M28 4 L34 26" stroke="url(#spideyRed)" stroke-width="11" stroke-linecap="round"/>

        <!-- Torso (Red & Blue Comic Suit) -->
        <path d="M-14 14 C-16 32, -12 52, 0 56 C12 52, 16 32, 14 14 Z" fill="url(#spideyRed)" stroke="#450a0a" stroke-width="1.5"/>
        <path d="M-14 20 C-17 34, -13 48, -6 53 L-4 20 Z" fill="url(#spideyBlue)"/>
        <path d="M14 20 C17 34, 13 48, 6 53 L4 20 Z" fill="url(#spideyBlue)"/>

        <!-- Chest Spider Emblem -->
        <ellipse cx="0" cy="35" rx="4.5" ry="6.5" fill="#090d16"/>
        <path d="M-4 32 L-11 27 M-4 35 L-12 35 M-4 38 L-10 44 M4 32 L11 27 M4 35 L12 35 M4 38 L10 44" stroke="#090d16" stroke-width="1.6" stroke-linecap="round"/>

        <!-- Right Arm holding web -->
        <path d="M-12 20 L-24 2 L-8 -12" stroke="url(#spideyRed)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>

        <!-- Head -->
        <ellipse cx="0" cy="4" rx="13" ry="15" fill="url(#spideyRed)" stroke="#450a0a" stroke-width="1.5"/>
        <!-- Subtle Webbing Lines on Mask -->
        <path d="M0 -11 L0 19 M-13 4 L13 4 M-9 -6 L9 14 M9 -6 L-9 14" stroke="#7f1d1d" stroke-width="0.9" opacity="0.65"/>

        <!-- Iconic White Spider-Man Eyes -->
        <path d="M-10 1 C-5 -2, -2 2, -2 7 C-6 8, -10 5, -10 1 Z" fill="#ffffff" stroke="#090d16" stroke-width="1.4"/>
        <path d="M10 1 C5 -2, 2 2, 2 7 C6 8, 10 5, 10 1 Z" fill="#ffffff" stroke="#090d16" stroke-width="1.4"/>

        <!-- Santa Hat -->
        <path d="M-13 -4 C-10 -22, 12 -24, 15 -5 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.2"/>
        <path d="M12 -14 C24 -18, 30 -8, 25 2" stroke="#dc2626" stroke-width="7" stroke-linecap="round"/>
        <!-- Fluffy White Hat Trim -->
        <rect x="-15" y="-7" width="30" height="6.5" rx="3.2" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.8"/>
        <!-- Pom-Pom -->
        <circle cx="25" cy="3" r="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="0.8"/>
      </g>
    </g>

    <!-- Falling Snow Across the Entire Page -->
    <g>
      {snow}
    </g>
  </g>
</svg>'''

    with open("spider-page.svg", "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    build_svg()
```[cite: 3]
