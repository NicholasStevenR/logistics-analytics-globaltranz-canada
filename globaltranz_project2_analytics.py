"""
GlobalTranz Canada – Project 2: Trade Compliance & Documentation Analysis
Chart Type D | Seed 1141
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"
LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1141)
months_24 = ["Jan Y1","Feb Y1","Mar Y1","Apr Y1","May Y1","Jun Y1","Jul Y1","Aug Y1","Sep Y1","Oct Y1","Nov Y1","Dec Y1",
             "Jan Y2","Feb Y2","Mar Y2","Apr Y2","May Y2","Jun Y2","Jul Y2","Aug Y2","Sep Y2","Oct Y2","Nov Y2","Dec Y2"]
x24 = np.arange(24)
base_c = 91.8; base_e = 7.0
noise_c = rng.normal(0, 0.3, 24); noise_e = rng.normal(0, 0.25, 24)
compliance = np.array([base_c + i*0.06 + noise_c[i] for i in range(24)])
errors = np.array([base_e - i*0.028 + noise_e[i] for i in range(24)])
compliance[5] = 91.2; errors[5] = 7.8
compliance[23] = 92.6; errors[23] = 6.1

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in [ax1, ax2]: ax.set_facecolor(LGREY)

ax1.plot(x24, compliance, color=TEAL, marker='o', markersize=3, linewidth=1.8, label='Compliance Rate')
ax1.axhline(95, color=RED, linestyle='--', linewidth=1.0, label='95% Benchmark', alpha=0.7)
ax1.set_title("Trade Compliance Rate -- GlobalTranz Canada", color=NAVY, fontweight='bold', fontsize=10)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Compliance Rate (%)", color=SLATE)
ax1.set_xticks(x24[::3]); ax1.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax1.annotate("Jun Y1\n91.2%", xy=(5, compliance[5]), xytext=(3, 90.5), fontsize=7, color=SLATE,
             arrowprops=dict(arrowstyle='->', color=SLATE, lw=0.8))
ax1.annotate("Dec Y2\n92.6%", xy=(23, compliance[23]), xytext=(20, 93.0), fontsize=7, color=TEAL,
             arrowprops=dict(arrowstyle='->', color=TEAL, lw=0.8))
ax1.legend(fontsize=8); ax1.tick_params(colors=SLATE)
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')

ax2.plot(x24, errors, color=RED, marker='s', markersize=3, linewidth=1.8, label='Documentation Error Rate')
ax2.set_title("Documentation Error Rate (%)", color=NAVY, fontweight='bold', fontsize=10)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("Error Rate (%)", color=SLATE)
ax2.set_xticks(x24[::3]); ax2.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax2.annotate("Jun Y1\n7.8%", xy=(5, errors[5]), xytext=(3, 8.3), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))
ax2.annotate("Dec Y2\n6.1%", xy=(23, errors[23]), xytext=(20, 5.7), fontsize=7, color=NAVY,
             arrowprops=dict(arrowstyle='->', color=NAVY, lw=0.8))
ax2.legend(fontsize=8); ax2.tick_params(colors=SLATE)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')

plt.tight_layout(pad=1.5)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print(f"Saved: {out}")
