import os

os.makedirs("dist", exist_ok=True)

def make_svg(bg, ground, runner, obstacle, text):
    return f"""<svg width="800" height="160" viewBox="0 0 800 160" xmlns="http://www.w3.org/2000/svg">
  <style>
    .runner {{
      animation: jump 1.6s infinite ease-in-out;
    }}
    .obstacle {{
      animation: moveLeft 1.6s infinite linear;
    }}
    .ground-line {{
      animation: dash 0.8s infinite linear;
    }}
    @keyframes jump {{
      0%, 35% {{ transform: translateY(0); }}
      50% {{ transform: translateY(-48px); }}
      65%, 100% {{ transform: translateY(0); }}
    }}
    @keyframes moveLeft {{
      0% {{ transform: translateX(820px); }}
      100% {{ transform: translateX(-40px); }}
    }}
    @keyframes dash {{
      0% {{ stroke-dashoffset: 0; }}
      100% {{ stroke-dashoffset: 40; }}
    }}
  </style>

  <!-- Background -->
  <rect width="800" height="160" rx="10" fill="{bg}" />

  <!-- Ground -->
  <line x1="0" y1="125" x2="800" y2="125" stroke="{ground}" stroke-width="2" />
  <line class="ground-line" x1="0" y1="133" x2="800" y2="133" stroke="{ground}" stroke-width="2" stroke-dasharray="10 30" />

  <!-- Runner Character -->
  <g class="runner">
    <rect x="110" y="95" width="22" height="30" rx="4" fill="{runner}" />
    <circle cx="121" cy="84" r="9" fill="{runner}" />
    <circle cx="125" cy="82" r="2" fill="{bg}" />
  </g>

  <!-- Moving Obstacle -->
  <g class="obstacle">
    <rect x="0" y="102" width="16" height="23" rx="3" fill="{obstacle}" />
  </g>

  <!-- Label -->
  <text x="20" y="28" fill="{text}" font-family="monospace" font-size="13">2D RUNNER // ZADERUGVED30-HUE</text>
</svg>"""

with open("dist/runner-dark.svg", "w") as f:
    f.write(make_svg("#0d1117", "#30363d", "#22c55e", "#f85149", "#8b949e"))

with open("dist/runner-light.svg", "w") as f:
    f.write(make_svg("#ffffff", "#d0d7de", "#16a34a", "#cf222e", "#57606a"))
