from fractions import Fraction as F
import liberolens_lab as p


def test_pair_bounds():
    low_max, high_min = p.pair_bounds(90)
    assert low_max == 33
    assert high_min == 57


def test_most_loss_incompatible():
    # C <= 100 thi khong the ca hai cung mat >50% tuong doi ma chenh 57
    for clean in (57, 80, 90, 100):
        assert not p.most_loss_compatible(clean)
    assert p.most_loss_compatible(120)  # ngoai thang 0-100


def test_retention_bounds():
    lo, hi = p.retention_bounds(90)
    assert lo == F(57, 90) and hi == 1
    lo, _ = p.retention_bounds(60)
    assert lo == F(19, 20)  # clean 60: tot hon giu it nhat 95%


def test_worse_loss():
    # clean 90, high 90 -> low 33, mat 63,33% tuong doi
    assert p.relative_loss_of_worse(90, 90) == F(19, 30)
    # clean 90, high 57 -> low 0, mat 100%
    assert p.relative_loss_of_worse(90, 57) == 1


def test_conditions():
    rendered, photo, total = p.condition_count()
    assert (rendered, photo, total) == (108, 6, 114)
    assert p.policy_conditions() == 684


def test_recovery():
    assert p.recovery_fraction(90, 10, 90) == 1
    assert p.recovery_fraction(90, 10, 86) == F(19, 20)
    # Gan sach tuyet doi (thieu 4 diem) nhung khoang sach-ban nho:
    # recovery chi 60%
    assert p.recovery_fraction(50, 40, 46) == F(3, 5)


def test_mean_recovery_heldout():
    # Khop ho 100%, ho giu lai 0% -> mean 3 ho chi 66,67%
    assert p.mean_recovery_matched_vs_heldout(1, 0) == F(2, 3)
    # Fine-tune giu 'mot phan' 50% o ho giu lai -> 83,33%
    assert p.mean_recovery_matched_vs_heldout(1, F(1, 2)) == F(5, 6)


def test_se_and_z():
    assert abs(p.se_diff_points(50) - 10.0) < 1e-9
    assert abs(p.z_for_gap(50) - 5.7) < 1e-9
    assert p.z_for_gap(10) > 2.5


def test_severity_ranking_flip_at_severe():
    # A thang o muc nhe nhat (+57) nhung sup ve 0; B kem o muc nhe
    # nhung giu 33 o muc nang nhat: xep hang dao chieu theo muc do,
    # du AUC hinh thang van nghieng ve A vi chi co 3 muc ban.
    a = [90, 90, 0, 0]     # sach, nhe, vua, nang
    b = [90, 33, 33, 33]
    assert a[1] - b[1] == 57
    assert a[3] < b[3]
    assert p.severity_auc(a) == 45
    assert p.severity_auc(b) == F(85, 2)


def test_auc_exact():
    assert p.severity_auc([90, 90, 20, 0]) == F(155, 3)
    # (90+33)/2 + (33+30)/2 + (30+25)/2 = 61,5+31,5+27,5 = 120,5; /3
    assert p.severity_auc([90, 33, 30, 25]) == F(241, 6)


def test_dose():
    assert p.mean_dose_buildup(1) == F(1, 2)


def test_interaction():
    # Sach 90, ban ngoai 85, ban co tay 30, ca hai 5:
    # mat ca hai 85, tong mat rieng 5+60=65 -> tuong tac +20
    assert p.interaction_superadditive(90, 85, 30, 5) == 20
    assert p.interaction_superadditive(90, 85, 30, 25) == 0


def test_external_only_share():
    assert p.external_only_share() == F(1, 3)
