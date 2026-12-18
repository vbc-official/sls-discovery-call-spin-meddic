#!/usr/bin/env python3
"""Python runner and input validator for sls-discovery-call-spin-meddic."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "178",
  "slug": "sls-discovery-call-spin-meddic",
  "title": "Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC",
  "description": "Chuẩn hóa cấu trúc cuộc gọi khám phá nhu cầu (Discovery Call) bằng kỹ thuật đặt câu hỏi SPIN Selling kết hợp khung thẩm định cơ hội MEDDIC để định lượng nỗi đau, xác định người duyệt chi và tăng tỷ lệ thắng deal B2B.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin tiền trạm khách hàng",
      "detail": "Hồ sơ công ty, mô hình kinh doanh, tin tức gần đây và lý do khách hàng đồng ý tham gia cuộc gọi."
    },
    {
      "field": "Danh mục vấn đề & Giá trị sản phẩm",
      "detail": "Các bài toán phổ biến sản phẩm giải quyết được và số liệu ROI tham chiếu từ khách hàng tương tự."
    },
    {
      "field": "Bối cảnh cạnh tranh",
      "detail": "Các giải pháp thay thế hoặc đối thủ khách hàng có thể đang cân nhắc."
    },
    {
      "field": "Tiêu chuẩn chuyển bước Pipeline",
      "detail": "Các thông tin bắt buộc phải khai thác được trước khi chuyển sang bước Demo hoặc Báo giá."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Mở đầu và thống nhất chương trình cuộc họp (Upfront Contract)",
      "actions": [
        "Xác nhận thời lượng cuộc gọi (thường 30-45 phút) và mục tiêu hai bên mong muốn đạt được sau buổi trao đổi.",
        "Xin phép đặt các câu hỏi tìm hiểu hiện trạng trước khi giới thiệu giải pháp phù hợp, tránh biến buổi họp thành buổi hỏi cung."
      ]
    },
    {
      "stepTitle": "Đặt câu hỏi SPIN để khơi sâu nỗi đau và hệ quả",
      "actions": [
        "Hỏi ngắn gọn 2-3 câu Tình huống (Situation) đã chuẩn bị trước, chuyển nhanh sang câu hỏi Vấn đề (Problem) để tìm điểm nghẽn hiện tại.",
        "Đào sâu bằng câu hỏi Hệ quả (Implication) để khách hàng tự nhận ra chi phí ẩn, rủi ro hoặc doanh thu bị mất nếu không xử lý vấn đề, sau đó dẫn sang câu hỏi Giá trị (Need-payoff)."
      ]
    },
    {
      "stepTitle": "Thẩm định cơ hội theo 6 yếu tố MEDDIC",
      "actions": [
        "Xác định Metrics (khách hàng kỳ vọng cải thiện con số nào bao nhiêu %) và Identify Pain (nỗi đau cấp bách nhất gắn với KPI của ai).",
        "Làm rõ Economic Buyer (ai ký duyệt ngân sách), Decision Criteria (tiêu chí kỹ thuật/thương mại để chọn nhà cung cấp) và Decision Process (các bước từ thử nghiệm đến ký hợp đồng)."
      ]
    },
    {
      "stepTitle": "Tìm kiếm và kiểm chứng Người ủng hộ (Champion)",
      "actions": [
        "Đánh giá xem người đang trao đổi có thực sự có ảnh hưởng nội bộ, có động lực cá nhân muốn giải pháp thành công và sẵn sàng giới thiệu lên cấp trên hay không.",
        "Trao cho Champion số liệu hoặc lập luận để họ tự tin trình bày nội bộ."
      ]
    },
    {
      "stepTitle": "Chốt bước tiếp theo (Next Step) và ghi nhận CRM",
      "actions": [
        "Tóm tắt lại vấn đề, mục tiêu và thống nhất lịch hẹn bước tiếp theo (Demo chuyên sâu hoặc gặp Economic Buyer) ngay trong cuộc gọi trước khi cúp máy.",
        "Điền đầy đủ bảng điểm MEDDIC vào CRM trong vòng 2 giờ sau cuộc gọi và gửi email Recap cho khách hàng."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ Nghe/Nói chuẩn trong Discovery Call: Khách hàng nói 60-70%, Sales nói 30-40% (tính cả thời gian đặt câu hỏi và tóm tắt).",
    "Quy tắc 3 Why (Đào sâu): Không dừng lại ở câu trả lời bề mặt như 'giá đắt' hay 'hệ thống chậm'; hỏi tiếp tác động đến vận hành hoặc chi phí thực tế.",
    "Điểm kiểm soát MEDDIC (0-12 điểm, mỗi yếu tố 0-2 điểm): Chỉ chuyển cơ hội sang giai đoạn Báo giá khi tổng điểm MEDDIC >= 7 và đã xác định được Economic Buyer."
  ],
  "pitfalls": [
    "Hỏi quá nhiều câu hỏi Tình huống (Situation) cơ bản mà lẽ ra có thể tự tra cứu trên website/LinkedIn trước cuộc gọi, gây mất kiên nhẫn cho khách hàng.",
    "Bỏ qua câu hỏi Hệ quả (Implication) khiến khách hàng thấy vấn đề chưa đủ cấp thiết để chi tiền ngay, dẫn đến trì hoãn vô thời hạn.",
    "Kết thúc cuộc gọi bằng câu chung chung 'Để bên mình gửi profile rồi có gì liên hệ lại sau' mà không chốt lịch hẹn cụ thể."
  ],
  "checklist": [
    "Ngân hàng 20+ câu hỏi SPIN phân theo từng ngành/Persona mục tiêu.",
    "Phiếu chấm điểm thẩm định cơ hội MEDDIC tích hợp trên CRM.",
    "Mẫu kịch bản mở đầu (Upfront Contract) và mẫu email tóm tắt sau cuộc gọi (Post-discovery Recap).",
    "Quy chuẩn đánh giá chất lượng Discovery Call cho quản lý bán hàng nghe lại bản ghi âm."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
