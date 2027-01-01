# liberolens-lab

Kiểm chứng định lượng headline của paper *LIBERO-Lens: Benchmarking
Vision-Language-Action Models under Lens Contamination* (Sun và cộng sự,
arXiv:2612.42555, nộp 26/12/2026), chỉ từ abstract chính thức — không
chạy hệ gốc.

Abstract: 6 VLA chạy full LIBERO protocol trong mỗi điều kiện; kính bẩn
(giọt mưa, ngưng tụ, bụi; 3 mức độ; 2 renderer độc lập; thêm mức giọt
mưa khớp ảnh thật; camera ngoài/cổ tay/cả hai; cố định hoặc tăng dần
trong episode). Kính bẩn làm mọi policy mất phần lớn success, hai policy
chỉ thấy camera ngoài hỏng gần như hoàn toàn, hai policy cùng success
sạch chênh **57 điểm** ở mức giọt mưa nhẹ nhất. π0.5 và π0 dựa vào
camera cổ tay, π0.5 dùng camera ngoài làm dự phòng nên hai view tương
tác super-additive, chất lượng ảnh chỉ dự đoán success ở view policy
dựa vào. Restoration khớp bẩn trả policy đóng băng về gần sạch nhưng
không thu hồi gì ở họ bẩn giữ lại ngoài huấn luyện, không chuyển giữa
giọt mưa render/ảnh thật, ở renderer thứ hai chỉ thu hồi giọt mưa.
Fine-tune π0.5/π0 trên demonstration bẩn về gần sạch bằng một mạng, giữ
một phần gain ở họ giữ lại, phần lớn gain ở renderer thứ hai. Abstract
không in success tuyệt đối, tên 4 VLA còn lại, n episode/task, CI, hệ số
tương quan chất lượng ảnh, hay định nghĩa số của
"most / near-clean / part / most".

## Phát hiện chính

- **57 điểm ở mức nhẹ nhất không tương thích với "mọi policy mất phần
  lớn success" nếu áp cùng điều kiện**: hai policy cùng clean C, chênh
  57 điểm, policy tốt hơn giữ ít nhất 57/C success sạch (clean 60% →
  giữ ≥95%; clean 90% → giữ ≥63,3%). Cả hai cùng mất >50% tương đối ở
  mức nhẹ nhất cần C > 114% — không thể. Vậy "most" phải thuộc mức độ
  khác/trung bình các điều kiện, hoặc là cách nói lỏng; abstract không
  tách, và người đọc gộp hai câu sẽ hiểu sai mức nhẹ nhất.
- **Lưới điều kiện lớn nhưng n trống**: suy từ abstract, render
  3 họ × 3 mức × 2 renderer × 3 vị trí camera × 2 chế độ = 108 điều
  kiện, cộng mức ảnh thật 6, tổng 114 điều kiện bẩn × 6 VLA = 684
  policy-condition, mỗi cái full LIBERO protocol. Không in n
  episode/task nên tổng episode = 684 × E chưa biết, CI không dựng lại
  được.
- **"Near-clean" tuyệt đối ≠ recovery tương đối**: sạch 90, bẩn 10,
  phục hồi 86 thiếu 4 điểm nhưng recovery 95%; sạch 50, bẩn 40, phục
  hồi 46 cũng thiếu 4 điểm nhưng recovery chỉ 60%.
- **Mean trên họ bẩn bị họ giữ lại kéo xuống**: restoration khớp họ
  100%, họ giữ lại 0% → mean 3 họ chỉ 66,7% dù "near-clean" ở họ khớp.
  Fine-tune giữ "một phần"/"phần lớn" gain không có số, nên mean nằm
  đâu giữa 66,7% và 100% không khóa được; ma trận chuyển
  render↔ảnh thật và renderer thứ hai (chỉ giọt mưa) cũng chỉ định tính.
- **Chênh 57 điểm lớn hơn nhiễu lấy mẫu thông thường**: SE tối đa của
  chênh hai tỉ lệ độc lập là 22,4/10,0/7,1 điểm tại n=10/50/100 mỗi
  policy (z=2,55/5,70/8,06). Nhưng episode cụm theo task/initial state,
  ghép cặp giữa policy và seed không in, nên CI thật không suy từ đây.
- **Xếp hạng đảo chiều theo mức độ**: đồ chơi cùng clean 90, A
  [90, 90, 0, 0] thắng B [90, 33, 33, 33] đúng 57 điểm ở mức nhẹ nhưng
  thua 0 vs 33 ở mức nặng; AUC hình thang 3 mức vẫn nghiêng về A
  (45,0 vs 42,5). Chọn mức nào để xếp hạng độ bền là quyết định.
- **Super-additive không có độ lớn**: tương tác hai view cần 4 số
  (sạch, bẩn ngoài, bẩn cổ tay, bẩn cả hai); abstract in 0 số. Chất
  lượng ảnh log mỗi frame nhưng success là nhị phân theo episode —
  frame trong episode tương quan, n frame không phải n độc lập, và hệ
  số dự đoán không in.
- **Cố định vs tăng dần không cùng dose**: bẩn tăng dần tuyến tính tới
  dose cuối 1 có dose trung bình 0,5 so với cố định 1,0; so sánh hai
  chế độ ở cùng mức cuối không phải so sánh cùng phơi nhiễm. Hai policy
  chỉ camera ngoài là 2/6 = 33,3% số VLA, "hỏng gần như hoàn toàn" bị
  chặn sàn bởi success sạch của chính chúng, cũng không in.

## Chạy

```bash
python3 benchmark.py
python3 -m pytest -q   # hoặc chạy trực tiếp các test_*
```

Thư viện chuẩn thuần (`fractions.Fraction`), 13 test, benchmark 8 bảng.

## English summary

Quantitative audit of the LIBERO-Lens headline (arXiv:2612.42555): six
VLAs under lens contamination, two external-camera-only policies failing
almost completely, and two policies with equal clean success differing
by 57 points at the mildest raindrop level. The abstract gives no
absolute success rates, names of the other four VLAs, episode counts, or
CIs, and leaves "most / near-clean / part / most" undefined. Exact-
fraction analysis shows the 57-point gap is incompatible with both
policies losing most of their success at that same mildest level (it
would require clean success above 114%), the implied grid is 114 dirty
conditions × 6 VLAs with unknown episodes per cell, matched-family
restoration at 100% with 0% on the held-out family averages only 66.7%
across families, and severity rankings can flip between mildest and
heaviest levels.
