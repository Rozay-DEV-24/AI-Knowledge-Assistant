from typing import List, Tuple
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def make_heatmap_png(points_m: List[Tuple[float, float]], court_size_m: Tuple[float,float], out_path: str):
    L, W = court_size_m
    if len(points_m) == 0:
        fig = plt.figure(figsize=(4,8))
        ax = plt.gca()
        ax.set_xlim(0, L); ax.set_ylim(W, 0)
        ax.set_title("Heatmap")
        fig.savefig(out_path, bbox_inches="tight", dpi=200)
        plt.close(fig)
        return

    pts = np.array(points_m)
    bins_L, bins_W = 50, 25
    H, xedges, yedges = np.histogram2d(pts[:,0], pts[:,1], bins=[bins_L, bins_W], range=[[0,L],[0,W]])
    H = H.T

    fig = plt.figure(figsize=(4,8))
    ax = plt.gca()
    im = ax.imshow(H, origin="upper", extent=[0, L, W, 0], interpolation="bilinear")
    ax.set_xlabel("Length (m)"); ax.set_ylabel("Width (m)")
    ax.set_title("Movement Heatmap")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.savefig(out_path, bbox_inches="tight", dpi=200)
    plt.close(fig)
