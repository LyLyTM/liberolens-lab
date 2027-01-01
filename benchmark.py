from fractions import Fraction as F
import liberolens_lab as p

print("Bang 1: cap cung clean C chenh 57 diem o muc giot mua nhe nhat")
for clean in (57, 60, 70, 80, 90, 100):
    lo, hi = p.retention_bounds(clean)
    print(f"  clean {clean:>3}% -> policy tot hon giu [{float(lo)*100:5.1f}%; "
          f"{float(hi)*100:.0f}%] success sach, kem hon toi da {clean-57}%")
print("  -> ca hai cung mat >50% tuong doi o muc nhe nhat la khong the")
print("     (can clean > 114%). 'Most' phai o muc/ trung binh khac muc nhe")
print("     nhat, hoac la cach noi long; abstract khong tach.")

print("\nBang 2: mat tuong doi cua policy kem hon (clean 90%)")
for high in (57, 70, 80, 90):
    print(f"  tot hon {high}% -> kem hon {high-57}%, mat "
          f"{float(p.relative_loss_of_worse(90, high))*100:.1f}% tuong doi")

print("\nBang 3: luoi dieu kien suy tu abstract")
r, ph, tot = p.condition_count()
print(f"  render {r} + anh that {ph} = {tot} dieu kien ban; "
      f"x 6 VLA = {p.policy_conditions()} policy-condition")
print("  moi policy-condition chay full LIBERO protocol; n episode/task")
print("  khong in nen tong episode = 684 x E chua biet.")

print("\nBang 4: 'near-clean' tuyet doi vs recovery tuong doi")
for clean, dirty, restored in ((90, 10, 86), (90, 10, 90), (50, 40, 46)):
    print(f"  sach {clean} ban {dirty} phuc hoi {restored}: thieu "
          f"{clean-restored} diem, recovery "
          f"{float(p.recovery_fraction(clean, dirty, restored))*100:.1f}%")

print("\nBang 5: mean recovery 3 ho ban khi 1 ho giu lai")
for held in (F(0), F(1, 4), F(1, 2), F(3, 4)):
    print(f"  khop ho 100%, ho giu lai {float(held)*100:.0f}% -> mean "
          f"{float(p.mean_recovery_matched_vs_heldout(1, held))*100:.1f}%")
print("  restoration: ho giu lai 0% -> mean 66,7% du 'near-clean' o ho khop.")
print("  fine-tune giu 'mot phan'/'phan lon': khong so, mean nam giua.")

print("\nBang 6: nhieu lay mau cho chenh 57 diem (hai ti le doc lap)")
for n in (10, 20, 50, 100, 500):
    print(f"  n={n:>3}/policy: SE toi da {p.se_diff_points(n):5.1f} diem, "
          f"z = {p.z_for_gap(n):.2f}")
print("  chenh 57 diem lon den muc n nho cung tach duoc; nhung episode")
print("  cum theo task/initial state va ghep cap giua policy khong in.")

print("\nBang 7: xep hang dao chieu theo muc do (do choi, clean 90 ca hai)")
a, b = [90, 90, 0, 0], [90, 33, 33, 33]
print(f"  A {a}: AUC {float(p.severity_auc(a)):.1f}; B {b}: "
      f"AUC {float(p.severity_auc(b)):.1f}")
print("  A thang +57 o muc nhe, thua 0 vs 33 o muc nang; AUC 3 muc van")
print("  nghieng ve A. Chon muc nao de xep hang la quyet dinh, khong phai")
print("  he qua tu dong cua headline.")

print("\nBang 8: tuong tac hai view va dose")
print(f"  sach 90, ban ngoai 85, ban co tay 30, ca hai 5 -> tuong tac "
      f"{p.interaction_superadditive(90, 85, 30, 5)} diem")
print("  abstract noi 'super-additive' khong in 4 so nen do lon trong.")
print(f"  ban tang dan tuyen tinh toi dose 1: dose trung binh "
      f"{float(p.mean_dose_buildup(1)):.2f} so voi co dinh 1,00;")
print("  so sanh persistent/building o cung muc cuoi khong cung dose.")
