import numpy as np
from machinegnostics.magcal import EGDF, DataHomogeneity, DataCluster

def audit(x, max_rounds=5, min_main=4):
    rounds = []
    current = np.asarray(x, float)
    for r in range(1, max_rounds + 1):
        egdf = EGDF(S="auto", verbose=False, flush=False)
        egdf.fit(current)
        h = DataHomogeneity(gdf=egdf, verbose=False)
        h.fit()
        homogeneous = bool(h.is_homogeneous)
        rounds.append({"round": r, "readings": len(current), "homogeneous": homogeneous,
                       "peaks": len(h.picks)})
        if homogeneous:
            return current, rounds
        cl = DataCluster(gdf=egdf, verbose=False)
        cl.fit()
        res = cl.results() if callable(getattr(cl, "results", None)) else cl.__dict__
        lcb, ucb = float(res["LCB"]), float(res["UCB"])
        keep = (current >= lcb) & (current <= ucb)
        if keep.sum() < min_main or keep.sum() == len(current) or keep.sum() < len(current) / 2:
            rounds.append({"stop": "main cluster under 4, nothing removed, or more than half would be removed", "kept": int(keep.sum())})
            return current, rounds
        current = current[keep]
    return current, rounds

if __name__ == "__main__":
    rng = np.random.default_rng(3)
    x = np.r_[rng.normal(10, 0.05, 60), rng.normal(10.6, 0.05, 15)]
    final, rounds = audit(x)
    for r in rounds:
        print(r)
    print("final readings:", len(final), "mean", round(final.mean(), 4))
