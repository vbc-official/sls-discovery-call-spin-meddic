import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
