#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="178"
SKILL_SLUG="sls-discovery-call-spin-meddic"
REPO_URL="https://github.com/vbc-official/sls-discovery-call-spin-meddic.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin tiền trạm khách hàng" "Hồ sơ công ty, mô hình kinh doanh, tin tức gần đây và lý do khách hàng đồng ý tham gia cuộc gọi."
  printf '  - %s: %s\n' "Danh mục vấn đề & Giá trị sản phẩm" "Các bài toán phổ biến sản phẩm giải quyết được và số liệu ROI tham chiếu từ khách hàng tương tự."
  printf '  - %s: %s\n' "Bối cảnh cạnh tranh" "Các giải pháp thay thế hoặc đối thủ khách hàng có thể đang cân nhắc."
  printf '  - %s: %s\n' "Tiêu chuẩn chuyển bước Pipeline" "Các thông tin bắt buộc phải khai thác được trước khi chuyển sang bước Demo hoặc Báo giá."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ngân hàng 20+ câu hỏi SPIN phân theo từng ngành/Persona mục tiêu."
  printf '%s\n' "2. [ ] Phiếu chấm điểm thẩm định cơ hội MEDDIC tích hợp trên CRM."
  printf '%s\n' "3. [ ] Mẫu kịch bản mở đầu (Upfront Contract) và mẫu email tóm tắt sau cuộc gọi (Post-discovery Recap)."
  printf '%s\n' "4. [ ] Quy chuẩn đánh giá chất lượng Discovery Call cho quản lý bán hàng nghe lại bản ghi âm."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
