<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-discovery-call-spin-meddic.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-discovery-call-spin-meddic'
)

$ErrorActionPreference = 'Stop'
$SkillId = '178'
$SkillSlug = 'sls-discovery-call-spin-meddic'
$RepoUrl = 'https://github.com/vbc-official/sls-discovery-call-spin-meddic.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin tiền trạm khách hàng'; Detail = 'Hồ sơ công ty, mô hình kinh doanh, tin tức gần đây và lý do khách hàng đồng ý tham gia cuộc gọi.' },
    @{ Field = 'Danh mục vấn đề & Giá trị sản phẩm'; Detail = 'Các bài toán phổ biến sản phẩm giải quyết được và số liệu ROI tham chiếu từ khách hàng tương tự.' },
    @{ Field = 'Bối cảnh cạnh tranh'; Detail = 'Các giải pháp thay thế hoặc đối thủ khách hàng có thể đang cân nhắc.' },
    @{ Field = 'Tiêu chuẩn chuyển bước Pipeline'; Detail = 'Các thông tin bắt buộc phải khai thác được trước khi chuyển sang bước Demo hoặc Báo giá.' }
)
$Checklist = @(
    'Ngân hàng 20+ câu hỏi SPIN phân theo từng ngành/Persona mục tiêu.',
    'Phiếu chấm điểm thẩm định cơ hội MEDDIC tích hợp trên CRM.',
    'Mẫu kịch bản mở đầu (Upfront Contract) và mẫu email tóm tắt sau cuộc gọi (Post-discovery Recap).',
    'Quy chuẩn đánh giá chất lượng Discovery Call cho quản lý bán hàng nghe lại bản ghi âm.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Khai thác nhu cầu khách hàng B2B theo phương pháp SPIN và MEDDIC'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
