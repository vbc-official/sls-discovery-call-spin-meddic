# Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-discovery-call-spin-meddic` | **Giấy phép:** MIT

Chuẩn hóa cấu trúc cuộc gọi khám phá nhu cầu (Discovery Call) bằng kỹ thuật đặt câu hỏi SPIN Selling kết hợp khung thẩm định cơ hội MEDDIC để định lượng nỗi đau, xác định người duyệt chi và tăng tỷ lệ thắng deal B2B.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Sales thường xuyên vội vàng trình bày tính năng sản phẩm ngay đầu buổi gặp mà chưa hiểu rõ vấn đề cốt lõi của khách hàng.
- Nhiều cơ hội bán hàng (Deals) bị treo ở giai đoạn báo giá nhiều tháng trời mà không rõ ai là người ra quyết định cuối cùng.
- Cần nâng cao năng lực chẩn đoán nhu cầu và thẩm định chất lượng cơ hội cho đội ngũ Account Executive (AE).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-discovery-call-spin-meddic` để thực hiện: Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Phương pháp SPIN Selling (Neil Rackham): Tình huống (Situation) - Vấn đề (Problem) - Hệ quả (Implication) - Giá trị giải pháp (Need-payoff).
- Khung thẩm định cơ hội B2B MEDDIC: Metrics (Chỉ số đo lường), Economic Buyer (Người duyệt ngân sách), Decision Criteria (Tiêu chí chọn), Decision Process (Quy trình duyệt), Identify Pain (Nỗi đau), Champion (Người ủng hộ nội bộ).
- Nguyên tắc tỷ lệ nghe/nói (Talk-to-Listen Ratio) trong tư vấn bán hàng chuyên nghiệp.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin tiền trạm khách hàng** | Hồ sơ công ty, mô hình kinh doanh, tin tức gần đây và lý do khách hàng đồng ý tham gia cuộc gọi. |
| **Danh mục vấn đề & Giá trị sản phẩm** | Các bài toán phổ biến sản phẩm giải quyết được và số liệu ROI tham chiếu từ khách hàng tương tự. |
| **Bối cảnh cạnh tranh** | Các giải pháp thay thế hoặc đối thủ khách hàng có thể đang cân nhắc. |
| **Tiêu chuẩn chuyển bước Pipeline** | Các thông tin bắt buộc phải khai thác được trước khi chuyển sang bước Demo hoặc Báo giá. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin tiền trạm khách hàng": "<Hồ sơ công ty, mô hình kinh doanh, tin tức gần đ>",
  "Danh mục vấn đề & Giá trị sản phẩm": "<Các bài toán phổ biến sản phẩm giải quyết được v>",
  "Bối cảnh cạnh tranh": "<Các giải pháp thay thế hoặc đối thủ khách hàng c>",
  "Tiêu chuẩn chuyển bước Pipeline": "<Các thông tin bắt buộc phải khai thác được trước>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Mở đầu và thống nhất chương trình cuộc họp (Upfront Contract)
  - Xác nhận thời lượng cuộc gọi (thường 30-45 phút) và mục tiêu hai bên mong muốn đạt được sau buổi trao đổi.
  - Xin phép đặt các câu hỏi tìm hiểu hiện trạng trước khi giới thiệu giải pháp phù hợp, tránh biến buổi họp thành buổi hỏi cung.

### Bước 2: Đặt câu hỏi SPIN để khơi sâu nỗi đau và hệ quả
  - Hỏi ngắn gọn 2-3 câu Tình huống (Situation) đã chuẩn bị trước, chuyển nhanh sang câu hỏi Vấn đề (Problem) để tìm điểm nghẽn hiện tại.
  - Đào sâu bằng câu hỏi Hệ quả (Implication) để khách hàng tự nhận ra chi phí ẩn, rủi ro hoặc doanh thu bị mất nếu không xử lý vấn đề, sau đó dẫn sang câu hỏi Giá trị (Need-payoff).

### Bước 3: Thẩm định cơ hội theo 6 yếu tố MEDDIC
  - Xác định Metrics (khách hàng kỳ vọng cải thiện con số nào bao nhiêu %) và Identify Pain (nỗi đau cấp bách nhất gắn với KPI của ai).
  - Làm rõ Economic Buyer (ai ký duyệt ngân sách), Decision Criteria (tiêu chí kỹ thuật/thương mại để chọn nhà cung cấp) và Decision Process (các bước từ thử nghiệm đến ký hợp đồng).

### Bước 4: Tìm kiếm và kiểm chứng Người ủng hộ (Champion)
  - Đánh giá xem người đang trao đổi có thực sự có ảnh hưởng nội bộ, có động lực cá nhân muốn giải pháp thành công và sẵn sàng giới thiệu lên cấp trên hay không.
  - Trao cho Champion số liệu hoặc lập luận để họ tự tin trình bày nội bộ.

### Bước 5: Chốt bước tiếp theo (Next Step) và ghi nhận CRM
  - Tóm tắt lại vấn đề, mục tiêu và thống nhất lịch hẹn bước tiếp theo (Demo chuyên sâu hoặc gặp Economic Buyer) ngay trong cuộc gọi trước khi cúp máy.
  - Điền đầy đủ bảng điểm MEDDIC vào CRM trong vòng 2 giờ sau cuộc gọi và gửi email Recap cho khách hàng.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ Nghe/Nói chuẩn trong Discovery Call: Khách hàng nói 60-70%, Sales nói 30-40% (tính cả thời gian đặt câu hỏi và tóm tắt).
- Quy tắc 3 Why (Đào sâu): Không dừng lại ở câu trả lời bề mặt như 'giá đắt' hay 'hệ thống chậm'; hỏi tiếp tác động đến vận hành hoặc chi phí thực tế.
- Điểm kiểm soát MEDDIC (0-12 điểm, mỗi yếu tố 0-2 điểm): Chỉ chuyển cơ hội sang giai đoạn Báo giá khi tổng điểm MEDDIC >= 7 và đã xác định được Economic Buyer.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Hỏi quá nhiều câu hỏi Tình huống (Situation) cơ bản mà lẽ ra có thể tự tra cứu trên website/LinkedIn trước cuộc gọi, gây mất kiên nhẫn cho khách hàng.
- [!] Bỏ qua câu hỏi Hệ quả (Implication) khiến khách hàng thấy vấn đề chưa đủ cấp thiết để chi tiền ngay, dẫn đến trì hoãn vô thời hạn.
- [!] Kết thúc cuộc gọi bằng câu chung chung 'Để bên mình gửi profile rồi có gì liên hệ lại sau' mà không chốt lịch hẹn cụ thể.

### Checklist đầu ra bắt buộc
- [ ] Ngân hàng 20+ câu hỏi SPIN phân theo từng ngành/Persona mục tiêu.
- [ ] Phiếu chấm điểm thẩm định cơ hội MEDDIC tích hợp trên CRM.
- [ ] Mẫu kịch bản mở đầu (Upfront Contract) và mẫu email tóm tắt sau cuộc gọi (Post-discovery Recap).
- [ ] Quy chuẩn đánh giá chất lượng Discovery Call cho quản lý bán hàng nghe lại bản ghi âm.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-discovery-call-spin-meddic.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-discovery-call-spin-meddic` (Windows) hoặc `~/.gemini/config/plugins/sls-discovery-call-spin-meddic` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-discovery-call-spin-meddic/` vào `.agents/skills/sls-discovery-call-spin-meddic` hoặc `.claude/skills/sls-discovery-call-spin-meddic`.

### Cấu trúc tệp trong Repository
```text
sls-discovery-call-spin-meddic/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-discovery-call-spin-meddic/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
