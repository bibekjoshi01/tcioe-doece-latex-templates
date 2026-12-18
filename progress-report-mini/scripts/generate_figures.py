import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

OUT = "/Users/bibekjoshi01/Drive X/academics/tcioe-doece-latex-templates/progress-report-mini/images/results"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial"],
    "font.size": 13,
    "axes.titlesize": 14,
    "axes.labelsize": 13,
    "xtick.labelsize": 12,
    "ytick.labelsize": 12,
    "legend.fontsize": 12,
    "axes.grid": True,
    "grid.color": "#d9d9d9",
    "grid.linewidth": 0.6,
    "axes.edgecolor": "#4d4d4d",
    "axes.linewidth": 0.8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})

NAVY   = "#254661"
RED    = "#b03a2e"
GREEN  = "#1e7d54"
GOLD   = "#c8891a"
GREY   = "#94a3ae"

def style(ax, axis="y"):
    ax.set_axisbelow(True)
    ax.grid(axis=axis, alpha=0.7)
    ax.grid(axis="x" if axis == "y" else "y", visible=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------------------------------------------------------- Figure 1
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
n     = [5000, 10000, 20000]
dev   = [4.409, 3.126, 2.676]
train = [0.0, 0.0, 0.0]
sv    = [14.4, 9.7, 6.4]

a1.plot(n, dev, "o-", color=NAVY, lw=2, ms=8, label="dev EER")
a1.plot(n, train, "s--", color=GREY, lw=2, ms=8, label="train EER")
a1.set_title("Dev / train EER vs. training size")
a1.set_xlabel("training samples"); a1.set_ylabel("EER (\\%)".replace("\\", ""))
a1.set_ylim(-0.3, 4.9); a1.margins(x=0.06); a1.legend(frameon=False)
style(a1, "both")

a2.plot(n, sv, "^-", color=GREEN, lw=2, ms=9)
a2.set_title("Model complexity vs. training size")
a2.set_xlabel("training samples"); a2.set_ylabel("support vectors (% of n)"); a2.margins(x=0.06)
style(a2, "both")
fig.tight_layout(); fig.savefig(f"{OUT}/e1_scaling.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 2
fig, ax = plt.subplots(figsize=(7.2, 3.0))
layers = [1, 4, 7, 10, 13, 16, 19, 22, 24]
eer    = [24.0, 17.95, 6.38, 3.78, 3.042, 3.87, 5.36, 5.13, 5.36]
ax.plot(layers, eer, "o-", color=NAVY, lw=2, ms=7, label="single layer")
ax.axhline(2.676, color=RED, ls="--", lw=2, label="all-layer average (2.676%)")
ax.annotate("best single layer\nL13 = 3.042%",
            xy=(13, 3.042), xytext=(14.6, 10.5), ha="left", fontsize=11,
            arrowprops=dict(arrowstyle="->", color="#8d99a6", lw=1.1))
ax.set_title("No individual layer beats the all-layer average")
ax.set_xlabel("WavLM-large hidden layer"); ax.set_ylabel("dev EER (%)")
ax.set_xticks(layers); ax.set_ylim(0, 27)
ax.legend(frameon=False, loc="upper right")
style(ax, "both")
fig.tight_layout(); fig.savefig(f"{OUT}/layer_ablation.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 3
conds = ["Clean", "Opus\n18 kbps", "G.711\nA-law", "Opus 12 kbps\n+2.4% loss", "Opus 6 kbps\n+20% loss"]
short = ["Clean", "Opus\n18k", "G.711\nA-law", "Opus\n12k\n+2.4%", "Opus\n6k\n+20%"]
eers  = [8.529, 9.174, 10.086, 13.375, 34.524]
frr   = [5.41, 5.16, 7.96, 3.61, 0.84]
far   = [10.57, 12.48, 11.72, 27.26, 80.64]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0))
cols = [GREY, NAVY, NAVY, GOLD, RED]
bars = a1.bar(short, eers, color=cols, width=0.62)
a1.tick_params(axis="x", labelsize=10)
a1.axhline(8.529, color="#8d99a6", ls="--", lw=1.4)
for b, v in zip(bars, eers):
    a1.text(b.get_x() + b.get_width()/2, v + 0.7, f"{v:.1f}", ha="center", fontsize=11)
a1.set_title("Separability by channel condition")
a1.set_ylabel("EER (%)"); a1.set_ylim(0, 39)
style(a1)

x = np.arange(len(conds)); w = 0.38
a2.bar(x - w/2, frr, w, color=RED,   label="spoof missed (miss rate)")
a2.bar(x + w/2, far, w, color=GREEN, label="bonafide flagged (false alarm)")
a2.set_xticks(x); a2.set_xticklabels(short)
a2.tick_params(axis="x", labelsize=10)
a2.set_title("At the frozen threshold (−0.468)")
a2.set_ylabel("error rate (%)"); a2.set_ylim(0, 88)
a2.legend(frameon=False, loc="upper left")
style(a2)
fig.tight_layout(); fig.savefig(f"{OUT}/e2_degradation.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 4
frozen = [10.57, 12.48, 11.72, 27.26, 80.64]
recal  = [8.54, 9.17, 10.19, 13.50, 34.65]
fig, ax = plt.subplots(figsize=(7.2, 2.9))
x = np.arange(len(conds)); w = 0.38
ax.bar(x - w/2, frozen, w, color=GOLD, label="frozen threshold (worst error)")
ax.bar(x + w/2, recal,  w, color=NAVY, label="threshold re-optimised per condition")
ax.set_xticks(x); ax.set_xticklabels(conds)
ax.set_title("Frozen threshold against per-condition recalibration")
ax.set_ylabel("error rate (%)"); ax.set_ylim(0, 90)
ax.legend(frameon=False, loc="upper left")
style(ax)
fig.tight_layout(); fig.savefig(f"{OUT}/recalibration.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 5
fig, ax = plt.subplots(figsize=(7.2, 2.9))
groups = ["AC1\n(n=1340)", "AC2\n(n=1178)", "AC3\n(n=697)"]
clean_s = [0.293, 0.258, 0.242]
deg_s   = [-0.019, -0.036, -0.053]
x = np.arange(len(groups)); w = 0.32
ax.bar(x - w/2, clean_s, w, color=NAVY, label="clean")
ax.bar(x + w/2, deg_s,   w, color=RED,  label="Opus 6 kbps + 20% loss")
ax.axhline(-0.468, color="#8d99a6", ls="--", lw=1.5, label="frozen threshold (−0.468)")
ax.axhline(0, color="#4d4d4d", lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(groups)
ax.set_title("Spoof-class scores collapse toward zero under heavy degradation")
ax.set_ylabel("mean decision score"); ax.set_ylim(-0.55, 0.38)
ax.legend(frameon=False, loc="lower center", ncol=3,
          bbox_to_anchor=(0.5, 0.20))
style(ax)
fig.tight_layout(); fig.savefig(f"{OUT}/score_collapse.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 6
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0),
                             gridspec_kw={"width_ratios": [1.35, 1]})
clean_tr = [8.529, 9.174, 10.086, 13.375, 34.524]
voip_tr  = [7.647, 7.899, 9.048, 10.071, 22.171]
xi = np.arange(len(conds))
a1.plot(xi, clean_tr, "o-", color=RED,  lw=2, ms=7, label="trained on clean")
a1.plot(xi, voip_tr,  "s-", color=NAVY, lw=2, ms=7, label="trained on VoIP mix")
a1.fill_between(xi, voip_tr, clean_tr, color="#dfe8e4", alpha=0.8)
a1.set_xticks(xi); a1.set_xticklabels(short)
a1.tick_params(axis="x", labelsize=10)
a1.set_title("SVM: effect of channel-aware training")
a1.set_ylabel("EER (%)"); a1.legend(frameon=False, loc="upper left")
style(a1, "both")

grid = np.array([[7.86, 16.79], [7.09, 12.30]])
colours = [["#7ec87e", "#d9382c"], ["#3faa63", "#f8dd8a"]]
a2.set_xlim(0, 2); a2.set_ylim(0, 2); a2.grid(False)
for i in range(2):
    for j in range(2):
        a2.add_patch(plt.Rectangle((j, 1 - i), 1, 1, color=colours[i][j]))
        txt = "white" if (i, j) == (0, 1) else "black"
        a2.text(j + 0.5, 1.5 - i, f"{grid[i][j]:.2f}%", ha="center", va="center",
                fontsize=15, fontweight="bold", color=txt)
a2.set_xticks([0.5, 1.5]); a2.set_xticklabels(["test clean", "test VoIP"])
a2.set_yticks([1.5, 0.5]); a2.set_yticklabels(["train clean", "train VoIP"])
a2.set_title("SVM: all four combinations")
a2.tick_params(length=0)
for s in ("top", "right"):
    a2.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{OUT}/e3_channel_aware.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 7
fig, ax = plt.subplots(figsize=(7.2, 3.4))
labels = conds
mlp_tr = [6.751, 7.742, 8.418, 8.812, 20.519]
xi = np.arange(5)
ax.plot(xi, clean_tr, "o-", color=RED,   lw=2.2, ms=8, label="SVM (trained on clean)")
ax.plot(xi, voip_tr,  "s-", color=NAVY,  lw=2.2, ms=8, label="SVM (trained on VoIP mix)")
ax.plot(xi, mlp_tr,   "^-", color=GREEN, lw=2.2, ms=8, label="MLP (trained on VoIP mix)")
ax.set_xticks(xi); ax.set_xticklabels(labels)
ax.set_xlabel("channel condition"); ax.set_ylabel("EER (%)")
ax.set_title("Performance of three models across channel conditions")
ax.legend(frameon=True, loc="upper left", edgecolor="#4d4d4d", framealpha=1)
ax.grid(True, ls=":", alpha=0.8); ax.grid(axis="x", visible=True, ls=":", alpha=0.8)
ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(f"{OUT}/three_model_comparison.png"); plt.close(fig)

# ---------------------------------------------------------------- Figure 8
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
sysn = ["SVM (VoIP-trained)", "MLP (VoIP-trained)"]
gpu  = [80.49, 74.07]
cpu  = [0.5649, 0.9113]
b = a1.bar(sysn, gpu, color=NAVY, width=0.5)
for bb, v in zip(b, gpu):
    a1.text(bb.get_x() + bb.get_width()/2, v + 2, f"{v:.0f} ms", ha="center", fontsize=11.5)
a1.set_title("GPU latency"); a1.set_ylabel("ms per 3\\,s chunk".replace("\\,", " ")); a1.set_ylim(0, 105)
style(a1)

b = a2.bar(sysn, cpu, color=GOLD, width=0.5)
for bb, v in zip(b, cpu):
    a2.text(bb.get_x() + bb.get_width()/2, v + 0.025, f"{v:.2f}", ha="center", fontsize=11.5)
a2.axhline(1.0, color=RED, ls="--", lw=2, label="RTF = 1 (real-time limit)")
a2.set_title("CPU real-time factor"); a2.set_ylabel("real-time factor (CPU)")
a2.set_ylim(0, 1.25); a2.legend(frameon=False, loc="lower right")
style(a2)
fig.tight_layout(); fig.savefig(f"{OUT}/latency.png"); plt.close(fig)

print("done")
