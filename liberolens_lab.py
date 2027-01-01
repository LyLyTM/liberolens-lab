"""Kiem chung dinh luong headline LIBERO-Lens (arXiv:2612.42555).

Abstract: 6 VLA, full LIBERO protocol moi dieu kien; kinh ban (giot mua,
ngung tu, bui; 3 muc do; 2 renderer; them muc giot mua khop anh that;
camera ngoai/co tay/ca hai; co dinh hoac tang dan). Kinh ban lam moi
policy mat phan lon success, hai policy chi camera ngoai hong gan nhu
hoan toan, hai policy cung success sach chenh 57 diem o muc giot mua
nhe nhat. Restoration khop ban tra ve gan sach nhung khong thu hoi gi o
ho ban giu lai ngoai huan luyen, khong chuyen giua render/anh that, o
renderer thu hai chi thu hoi giot mua. Fine-tune pi0.5/pi0 giu mot phan
gain o ho giu lai, phan lon gain o renderer thu hai.
Abstract khong in success tuyet doi, ten 4 VLA con lai, n episode/task,
CI, he so tuong quan chat luong anh, hay dinh nghia so cua
"most/near-clean/part/most".
Moi ham dung Fraction de ket qua chinh xac.
"""
from fractions import Fraction as F

GAP_POINTS = F(57)          # chenh diem o muc giot mua nhe nhat
N_VLA = 6
N_EXTERNAL_ONLY = 2


def pair_bounds(clean):
    """Hai policy cung clean C, chenh 57 diem o muc nhe nhat.

    Tra (low_max, high_min): low = high - 57, high <= C (gia dinh ban
    khong giup hon sach), low >= 0. Vay C >= 57 va high >= 57.
    """
    clean = F(clean)
    return clean - GAP_POINTS, GAP_POINTS


def most_loss_compatible(clean):
    """Ca hai cung mat 'phan lon' (>50% tuong doi) success o muc nhe nhat?

    high < C/2 va low = high - 57 >= 0 => C > 114: khong the voi C <= 100.
    Tra True neu ton tai high thoa ca hai.
    """
    clean = F(clean)
    # Can high >= 57 (de low >= 0) va high < clean/2 (mat phan lon)
    return GAP_POINTS < clean / 2


def retention_bounds(clean):
    """Ti le giu lai cua policy tot hon trong cap, theo clean C.

    high trong [57, C] => retention trong [57/C, 1].
    """
    clean = F(clean)
    return GAP_POINTS / clean, F(1)


def relative_loss_of_worse(clean, high):
    """Mat tuong doi cua policy kem hon: low = high - 57."""
    low = F(high) - GAP_POINTS
    return 1 - low / F(clean)


def condition_count():
    """So dieu kien ban suy tu abstract (chua ke sach).

    Render: 3 ho x 3 muc x 2 renderer x 3 vi tri camera x 2 che do
    (co dinh/tang dan) = 108. Anh that: 1 muc giot mua x 3 vi tri x 2
    che do = 6 (gia dinh ap cung truc camera/che do; abstract khong
    noi ro truc nao ap cho muc anh that).
    """
    rendered = 3 * 3 * 2 * 3 * 2
    photographed = 1 * 3 * 2
    return rendered, photographed, rendered + photographed


def policy_conditions():
    """6 VLA x so dieu kien ban."""
    return N_VLA * condition_count()[2]


def recovery_fraction(clean, dirty, restored):
    """Phan gain thu hoi: (restored - dirty) / (clean - dirty)."""
    return (F(restored) - F(dirty)) / (F(clean) - F(dirty))


def mean_recovery_matched_vs_heldout(matched, heldout, n_families=3,
                                     n_heldout=1):
    """Mean recovery tren cac ho ban neu 1 ho bi giu lai ngoai huan luyen."""
    n_matched = n_families - n_heldout
    return (n_matched * F(matched) + n_heldout * F(heldout)) / n_families


def se_diff_points(n_per_policy):
    """SE toi da (diem %) cua chenh hai ti le doc lap, n episode/policy.

    Var(p1-p2) <= 0,25/n + 0,25/n = 0,5/n (ti le), doi sang diem %.
    """
    return 100 * (0.5 / n_per_policy) ** 0.5


def z_for_gap(n_per_policy, gap=GAP_POINTS):
    return float(gap) / se_diff_points(n_per_policy)


def severity_auc(success_by_severity):
    """AUC hinh thang tren truc muc do 0..k (diem % x muc), chuan hoa /k."""
    pts = [F(s) for s in success_by_severity]
    area = sum((pts[i] + pts[i + 1]) / 2 for i in range(len(pts) - 1))
    return area / (len(pts) - 1)


def mean_dose_buildup(final_dose):
    """Ban tang dan tuyen tinh 0 -> final: dose trung binh = final/2."""
    return F(final_dose) / 2


def interaction_superadditive(both_clean, ext_dirty, wrist_dirty, both_dirty):
    """Tuong tac hai view: (both_clean - both_dirty) - tong mat tung view.

    Duong = mat khi ca hai ban lon hon tong mat rieng le (super-additive
    theo nghia mat success). Abstract khong in 4 so nay.
    """
    loss_both = F(both_clean) - F(both_dirty)
    loss_sep = (F(both_clean) - F(ext_dirty)) + (F(both_clean) - F(wrist_dirty))
    return loss_both - loss_sep


def external_only_share():
    return F(N_EXTERNAL_ONLY, N_VLA)
