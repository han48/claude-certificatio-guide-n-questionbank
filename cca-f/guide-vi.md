# Claude Certified Architect - Foundations (CCA-F): Hướng dẫn ôn thi đầy đủ

Hướng dẫn chuẩn bị đầy đủ cho kỳ thi CCA-F của Anthropic. Phần I giảng dạy công nghệ mà kỳ thi khai thác, được sắp xếp theo chủ đề. Phần II sắp xếp lại cùng nội dung đó theo từng lĩnh vực thi để ôn tập. Phần III trình bày chiến lược thi, các câu hỏi mẫu có lời giải và danh sách kiểm tra trước kỳ thi.

Các thông tin đã được kiểm chứng vào tháng 11/2026 dựa trên hướng dẫn thi chính thức (phiên bản 1.1, tháng 11/2026), các trang chương trình của Anthropic, và tài liệu hiện hành của Claude API và Claude Code.

---

## Mục lục

- [Giới thiệu](#giới-thiệu)
- [Định dạng kỳ thi](#định-dạng-kỳ-thi)
- [Sáu kịch bản production](#sáu-kịch-bản-production)
- **Phần I: Công nghệ**
  - [Chương 1: Claude API và vòng lặp agentic](#chương-1-claude-api-và-vòng-lặp-agentic)
  - [Chương 2: Tools và tool_use](#chương-2-tools-và-tool_use)
  - [Chương 3: Điều phối đa agent](#chương-3-điều-phối-đa-agent)
  - [Chương 4: Model Context Protocol (MCP)](#chương-4-model-context-protocol-mcp)
  - [Chương 5: Claude Code](#chương-5-claude-code)
  - [Chương 6: Prompt engineering và structured output](#chương-6-prompt-engineering-và-structured-output)
  - [Chương 7: Quản lý context trong production](#chương-7-quản-lý-context-trong-production)
  - [Chương 8: Độ tin cậy, escalation và khôi phục](#chương-8-độ-tin-cậy-escalation-và-khôi-phục)
- **Phần II: Ghi chú theo lĩnh vực thi**
  - [Lĩnh vực 1: Agentic Architecture & Orchestration (27%)](#lĩnh-vực-1-agentic-architecture--orchestration-27)
  - [Lĩnh vực 2: Tool Design & MCP Integration (18%)](#lĩnh-vực-2-tool-design--mcp-integration-18)
  - [Lĩnh vực 3: Claude Code Configuration & Workflows (20%)](#lĩnh-vực-3-claude-code-configuration--workflows-20)
  - [Lĩnh vực 4: Prompt Engineering & Structured Output (20%)](#lĩnh-vực-4-prompt-engineering--structured-output-20)
  - [Lĩnh vực 5: Context Management & Reliability (15%)](#lĩnh-vực-5-context-management--reliability-15)
- **Phần III: Chuẩn bị cho kỳ thi**
  - [Thang bậc chuẩn bị](#thang-bậc-chuẩn-bị)
  - [Quy tắc vàng và năm mô hình tư duy](#quy-tắc-vàng-và-năm-mô-hình-tư-duy)
  - [Bảy anti-pattern](#bảy-anti-pattern)
  - [Những điểm phân biệt quan trọng](#những-điểm-phân-biệt-quan-trọng)
  - [Chiến lược cho ngày thi](#chiến-lược-cho-ngày-thi)
  - [Câu hỏi mẫu có lời giải](#câu-hỏi-mẫu-có-lời-giải)
  - [Kế hoạch học 30 ngày](#kế-hoạch-học-30-ngày)
  - [Danh sách kiểm tra trước kỳ thi](#danh-sách-kiểm-tra-trước-kỳ-thi)
  - [Tài nguyên](#tài-nguyên)

---

## Giới thiệu

CCA-F (Claude Certified Architect - Foundations) là chứng chỉ của Anthropic dành cho những người xây dựng các hệ thống Claude cấp production từ đầu đến cuối: kiến trúc agentic, điều phối đa agent, prompt engineering và context engineering để đạt độ tin cậy, cùng các tool và MCP server mà agent phụ thuộc vào. Chứng chỉ ra mắt ngày 12/3/2026 với tư cách là kỳ thi đầu tiên của chương trình và hiện nằm trong một chương trình gồm năm chứng chỉ. Hướng dẫn thi hiện hành của Anthropic (phiên bản 1.1, tháng 11/2026) ghi mã kỳ thi là **CCAR-F**; hướng dẫn này giữ tên CCA-F, tên mà đa số thí sinh biết đến.

Đề thi được viết dựa trên phán đoán trong môi trường production. Các câu hỏi mô tả những hệ thống đang chạy với log, lỗi và ràng buộc, rồi hỏi một architect có năng lực sẽ làm gì. Học thuộc định nghĩa là cần thiết nhưng không bao giờ đủ; kỳ thi liên tục yêu cầu bạn chọn giữa hai cách tiếp cận đều hợp lý, và sự khác biệt luôn là một nguyên tắc kỹ thuật mà hướng dẫn này dạy một cách tường minh.

**Ai nên thi:** các kỹ sư và technical lead đã vượt qua giai đoạn gọi API riêng lẻ và giờ thiết kế những hệ thống chứa các lời gọi đó. Anthropic khuyến nghị nên có kinh nghiệm thực tế xây dựng hệ thống Claude hoặc agent trước khi dự thi.

## Định dạng kỳ thi

| | |
|---|---|
| Mã kỳ thi | CCAR-F trong hướng dẫn chính thức (phiên bản 1.1); được biết đến rộng rãi là CCA-F |
| Số câu hỏi | 60 |
| Thời lượng | 120 phút để làm bài, khoảng 135 phút có mặt tại phòng thi |
| Điểm đạt | 720 trên thang điểm quy đổi 100-1000, kèm tỷ lệ phần trăm đúng theo từng lĩnh vực trong báo cáo |
| Dạng câu hỏi | Trắc nghiệm một đáp án và nhiều đáp án; mỗi câu nêu rõ cần chọn bao nhiêu đáp án |
| Cấu trúc | Dựa trên kịch bản: 4 trong 6 kịch bản bên dưới, được chọn ngẫu nhiên cho mỗi lượt thi |
| Hình thức | Pearson VUE, tại trung tâm khảo thí hoặc thi online có giám sát. Không được dùng Claude, tài liệu hay trình duyệt trong lúc thi |
| Lệ phí | $125 mỗi lần thi |
| Đăng ký | Anthropic Partner Academy, dành cho người làm việc tại các tổ chức thuộc Claude Partner Network (đăng nhập bằng email công ty); bạn thanh toán tại trang thanh toán của Pearson |
| Đổi lịch thi | Miễn phí đến 1 giờ trước lịch hẹn OnVUE, 48 giờ trước lịch hẹn tại trung tâm khảo thí |
| Ngôn ngữ | Tiếng Anh hoặc tiếng Nhật |
| Thi lại | Trả đủ lệ phí cho mỗi lần thi; phải chờ 14, 30 và 90 ngày sau lần trượt thứ nhất, thứ hai và thứ ba; tối đa 4 lần thi trong bất kỳ khoảng 12 tháng nào |
| Hiệu lực | 12 tháng; có bài đánh giá gia hạn miễn phí, không giám sát trước khi hết hạn, và phải thi lại bài thi có giám sát với đầy đủ lệ phí sau khi chứng chỉ hết hạn |
| Hạng đối tác | Được tính vào điều kiện xét hạng của Claude Partner Network |

### Các lĩnh vực thi

| Lĩnh vực | Tỷ trọng | Số câu ~ |
|--------|--------|-----------|
| 1. Agentic Architecture & Orchestration | 27% | ~16 |
| 2. Tool Design & MCP Integration | 18% | ~11 |
| 3. Claude Code Configuration & Workflows | 20% | ~12 |
| 4. Prompt Engineering & Structured Output | 20% | ~12 |
| 5. Context Management & Reliability | 15% | ~9 |

## Sáu kịch bản production

Kỳ thi dựa trên kịch bản: mỗi kịch bản dựng lên một bối cảnh production và đặt ra một nhóm câu hỏi. Mỗi lượt thi gồm 4 trong 6 kịch bản dưới đây, được chọn ngẫu nhiên, vì vậy hãy chuẩn bị cho cả sáu. Tên kịch bản và các lĩnh vực chính lấy từ hướng dẫn thi chính thức (phiên bản 1.1); các dòng "Dự kiến" là nhận định của hướng dẫn này về hướng đi thường gặp của câu hỏi trong từng kịch bản.

1. **Customer Support Resolution Agent.** Một agent dùng Agent SDK xử lý đổi trả, tranh chấp thanh toán và các vấn đề tài khoản thông qua các MCP tool tùy chỉnh (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`), với mục tiêu giải quyết được từ 80% trở lên ngay trong lần liên hệ đầu tiên. *Các lĩnh vực chính:* kiến trúc agentic, thiết kế tool và MCP, quản lý context và độ tin cậy. *Dự kiến:* quy tắc escalation (sự mơ hồ thì escalate, riêng cảm xúc thì không), cổng kiểm soát bằng chương trình trước khi hoàn tiền, lỗi tool có cấu trúc, handoff có cấu trúc.
2. **Code Generation with Claude Code.** Một nhóm dùng Claude Code để sinh code, refactor, debug và viết tài liệu, với các slash command tùy chỉnh và cấu hình CLAUDE.md. *Các lĩnh vực chính:* cấu hình và workflow của Claude Code, quản lý context. *Dự kiến:* phân cấp CLAUDE.md, rule theo phạm vi đường dẫn, Skills và command, Plan Mode so với thực thi trực tiếp, `--resume` và `fork_session`.
3. **Multi-Agent Research System.** Một coordinator giao việc cho các subagent: tìm kiếm trên web, phân tích tài liệu, tổng hợp kết quả và viết báo cáo có trích dẫn. *Các lĩnh vực chính:* kiến trúc agentic, thiết kế tool và MCP, quản lý context. *Dự kiến:* quy tắc hub-and-spoke, truyền context tường minh, các lời gọi `Task` song song, xử lý lỗi một phần, nguồn gốc dữ liệu (provenance) và các nguồn mâu thuẫn.
4. **Developer Productivity with Claude.** Một công cụ dùng Agent SDK để khám phá codebase lạ, giải thích hệ thống legacy, sinh boilerplate và tự động hóa các việc vặt bằng các tool dựng sẵn (Read, Write, Bash, Grep, Glob) và MCP server. *Các lĩnh vực chính:* thiết kế tool và MCP, cấu hình Claude Code, kiến trúc agentic. *Dự kiến:* lựa chọn tool dựng sẵn, điều tra tăng dần, phạm vi MCP và secret, giới hạn phạm vi tool.
5. **Claude Code for Continuous Integration.** Claude Code trong pipeline CI/CD thực hiện code review, sinh test và bình luận trên pull request, với phản hồi phải hành động được và ít false positive. *Các lĩnh vực chính:* cấu hình Claude Code, prompt engineering và structured output. *Dự kiến:* cờ `-p` và các cờ output, hook, tiêu chí review tường minh, phiên review độc lập, batch so với real-time cho các job trong pipeline.
6. **Structured Data Extraction.** Một hệ thống trích xuất dữ liệu từ tài liệu phi cấu trúc, kiểm tra theo JSON schema và đưa vào các hệ thống phía sau. *Các lĩnh vực chính:* prompt engineering và structured output, quản lý context và độ tin cậy. *Dự kiến:* thiết kế schema với giá trị nullable và "unclear", `tool_use` với schema và `tool_choice`, vòng lặp validation-retry, Batch API, lấy mẫu phân tầng (stratified sampling).

---

# Phần I: Công nghệ

## Chương 1: Claude API và vòng lặp agentic

### 1.1 Request, role và tính phi trạng thái

Một lời gọi Claude API gửi đi một mảng `messages` gồm các lượt `user` và `assistant` xen kẽ, một `system` prompt tùy chọn, và phần cấu hình (model, `max_tokens`, `tools`). Sự thật quan trọng nhất nằm bên dưới mọi câu hỏi thi: **API là phi trạng thái (stateless)**. Claude không có bộ nhớ giữa các lời gọi. Lịch sử hội thoại bạn gửi đi CHÍNH LÀ bộ nhớ. Mỗi request phải mang theo toàn bộ lịch sử mà model cần, bao gồm mọi kết quả tool trước đó.

### 1.2 stop_reason điều khiển mọi thứ

Mỗi response mang một `stop_reason` cho code của bạn biết Claude có ý định gì:

- `"end_turn"`: Claude coi tác vụ đã hoàn thành. Kết thúc vòng lặp.
- `"tool_use"`: Claude muốn chạy một tool. Hãy chạy nó, thêm kết quả vào, rồi tiếp tục vòng lặp.
- `"max_tokens"`: response bị cắt do giới hạn output. Phải xử lý tường minh; coi việc bị cắt là hoàn thành sẽ âm thầm làm hỏng kết quả.

API còn vài giá trị khác đáng biết: `"refusal"` (Claude từ chối), `"stop_sequence"` (chạm một stop sequence của bạn), `"pause_turn"` (một vòng lặp tool phía server như web search bị tạm dừng; hãy gửi lại nguyên response để Claude tiếp tục) và `"model_context_window_exceeded"` (response đã lấp đầy context window). Hãy rẽ nhánh xử lý chúng một cách tường minh thay vì coi mọi giá trị lạ là hoàn thành.

Vòng lặp agentic chuẩn:

```python
while True:
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=4096,
        messages=messages,
        tools=tools,
    )
    if response.stop_reason == "end_turn":
        break  # task complete
    if response.stop_reason == "tool_use":
        tool_result = execute_tool(response.content)
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_result})
```

**Anti-pattern (thi rất nhiều):** phân tích output ngôn ngữ tự nhiên của Claude để quyết định có tiếp tục hay không ("kiểm tra xem response có chứa 'I'm done' không"). Phân tích ngôn ngữ tự nhiên rất mong manh. `stop_reason` mới là hợp đồng. Tương tự, giới hạn số vòng lặp tùy ý (`max_loops = 10`) chỉ là lưới an toàn, không bao giờ là cơ chế kết thúc chính; kết thúc theo ngữ nghĩa thông qua `stop_reason` mới là cơ chế chính.

### 1.3 Ngân sách token

Các vòng lặp chạy lâu cần một ngân sách được thực thi từ bên ngoài model:

- Theo dõi tổng token input cộng output tích lũy từ trường `usage` của mỗi response. Lưu ý lịch sử lớn dần sau mỗi vòng lặp nên các lời gọi về sau tốn kém hơn.
- Ở mức ~80% ngân sách, chèn một chỉ dẫn yêu cầu kết thúc trong một hoặc hai vòng lặp tiếp theo (cảnh báo mềm).
- Ở mức 100%, ngắt vòng lặp bằng chương trình (dừng cứng). Không bao giờ trông cậy vào việc Claude tự kết thúc.

```python
MAX_TOKENS = 100_000
total = 0
while True:
    response = client.messages.create(...)
    total += response.usage.input_tokens + response.usage.output_tokens
    if total > MAX_TOKENS:
        break  # hard stop, enforced outside the model
    if total > MAX_TOKENS * 0.8:
        messages.append({"role": "user",
                         "content": "TOKEN BUDGET WARNING: summarize findings and conclude."})
```

### 1.4 Xử lý truncation và refusal

Hai giá trị `stop_reason` làm hỏng cách xử lý response ngây thơ, và cả hai đều xuất hiện trong các kịch bản thi. `"max_tokens"` nghĩa là response bị cắt bởi giới hạn output; coi nó là câu trả lời hoàn chỉnh sẽ âm thầm làm hỏng khâu xử lý phía sau. Refusal nghĩa là Claude từ chối request; code đọc content block đầu tiên một cách vô điều kiện sẽ crash hoặc xử lý sai.

```python
response = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2048,
    messages=messages,
)

match response.stop_reason:
    case "end_turn":
        # complete answer; find the text block (a thinking block can come first)
        result = next(b.text for b in response.content if b.type == "text")
    case "max_tokens":
        # Truncated: never parse as complete. Retry with a higher cap,
        # stream, or split the task.
        handle_truncation(response)
    case "tool_use":
        run_tool_loop(response)                     # continue the loop
    case "refusal":
        handle_refusal(response)                    # a decline, not an answer
    case _:
        log_and_escalate(response)                  # anything new
```

**Anti-pattern:** `text = response.content[0].text` mà không kiểm tra `stop_reason`. Cách này chạy tốt trong mọi bản demo và hỏng trong production ngay lần đầu output chạm giới hạn, một request bị từ chối, hoặc thinking đặt một block khác lên đầu.

### 1.5 Chọn model

Hãy suy luận theo tầng (tier), và neo các câu trả lời cho production vào tầng giữa:

| Model | Tier | Chọn khi |
|-------|------|--------------|
| Claude Haiku | Nhanh nhất, rẻ nhất | Tác vụ đơn giản, khối lượng lớn, nhạy với độ trễ (phân loại, định tuyến) |
| Claude Sonnet | Cân bằng giữa tốc độ và trí tuệ | Công cụ chủ lực mặc định cho production; đáp án an toàn trong kỳ thi cho các workload tiêu chuẩn |
| Claude Opus | Năng lực cao nhất | Suy luận khó nhất và công việc agentic tầm xa, nơi năng lực quan trọng hơn chi phí |

Khi một câu hỏi mô tả workload production thông thường và đưa ra model tầng cao nhất làm một đáp án, kỷ luật chi phí thường khiến model tầng giữa là đáp án đúng. Khi nó mô tả suy luận nhiều bước thực sự khó, năng lực sẽ thắng.

## Chương 2: Tools và tool_use

### 2.1 Việc chọn tool thực sự hoạt động như thế nào

Claude chọn tool bằng cách đọc **description** (mô tả) của chúng. Không phải tên tool, cũng không phải các gợi ý chôn trong system prompt: description là cơ chế định tuyến chính. Một description viết tốt gồm:

- Một câu nêu mục đích ("Searches a PostgreSQL database for customer records matching the given criteria.")
- Tài liệu hóa tham số với kiểu, định dạng và ràng buộc ("customer_id: string, UUID format, required")
- Một câu nêu ranh giới, chỉ ra tool KHÔNG làm gì và nên dùng tool nào thay thế ("This tool searches existing records. To create records, use create_customer.")
- Một hoặc hai ví dụ lời gọi
- Hành vi khi lỗi ("Returns { error: 'not_found' } if no records match.")

Một định nghĩa tool hoàn chỉnh đặt description đó cạnh một JSON Schema cho các input:

```json
{
  "name": "search_customers",
  "description": "Searches existing customer records in the CRM by name, email, or region. Returns up to 20 matches with id, name, email, and account status. Use this to FIND existing customers. To create a new customer record, use create_customer instead. Returns {\"matches\": []} when no records match; returns {\"error\": \"permission_denied\"} if the caller lacks CRM read access.",
  "input_schema": {
    "type": "object",
    "properties": {
      "query":  { "type": "string", "description": "Name, email, or partial match" },
      "region": { "type": "string", "enum": ["NA", "EMEA", "APAC"], "description": "Optional region filter" },
      "limit":  { "type": "integer", "minimum": 1, "maximum": 20, "default": 10 }
    },
    "required": ["query"]
  }
}
```

Hãy để ý description chứa những gì: mục đích, ranh giới với tool lân cận, và hình dạng chính xác của cả kết quả rỗng lẫn kết quả lỗi. Phần cuối cùng đó giúp agent phân biệt "không tìm thấy khách hàng" với "không được phép tra cứu", điểm phân biệt mà Mục 2.5 kiểm tra.

### 2.2 Bao nhiêu tool là vừa

**4-5 tool cho mỗi agent là khoảng đáng tin cậy.** Độ chính xác khi chọn tool giảm đáng kể khi số lượng tăng, và đến khoảng 18+ tool thì Claude bắt đầu định tuyến sai các lời gọi. Khi hệ thống cần nhiều năng lực hơn năm tool có thể diễn đạt, câu trả lời là tách thành các subagent với bộ tool có phạm vi riêng, không bao giờ là nạp mọi thứ vào một agent.

### 2.3 tool_choice

| Giá trị | Hành vi | Dùng khi |
|-------|----------|----------|
| `"auto"` | Claude có thể trả lời bằng văn bản HOẶC gọi một tool | Mặc định; để Claude quyết định |
| `"any"` | Claude PHẢI gọi một tool nào đó | Bạn cần dùng tool nhưng lựa chọn có thể thay đổi |
| `{"type": "tool", "name": "extract_data"}` | Claude PHẢI gọi đúng tool đó | Ép trích xuất có cấu trúc thông qua một schema |

Mẫu câu hỏi trong kỳ thi: "Làm thế nào để đảm bảo Claude luôn trả về JSON có cấu trúc?" Đáp án là một cơ chế được thực thi bằng schema: một tool được định nghĩa với JSON schema và bị ép gọi thông qua `tool_choice`, hoặc structured outputs (schema đặt trong `output_config.format`, hoặc `strict: true` trên tool), vốn đảm bảo JSON hợp lệ theo schema nhờ constrained decoding. Một chỉ dẫn trong system prompt kiểu "luôn trả lời bằng JSON" là đáp án bẫy.

Lưu ý về API hiện hành: một số model mới nhất từ chối việc ép dùng tool (`any` hoặc một `tool` có tên) bằng lỗi 400, và Anthropic hướng đến structured outputs hoặc `auto` kết hợp strict tool thay thế. Nguyên tắc của kỳ thi vẫn không đổi: sự đảm bảo về định dạng đến từ một cơ chế, không bao giờ đến từ một chỉ dẫn.

### 2.4 Lỗi cú pháp so với lỗi ngữ nghĩa

Output được thực thi bằng schema thông qua `tool_use` loại bỏ **lỗi cú pháp**: JSON sai định dạng, thiếu trường, sai kiểu. Nó không làm gì với **lỗi ngữ nghĩa**: giá trị sai, dữ liệu bịa (hallucination), phân loại sai. Schema validation kèm retry xử lý loại thứ nhất. Chỉ có đánh giá (evaluation) và con người review mới bắt được loại thứ hai. Những câu hỏi làm mờ ranh giới này đang kiểm tra xem bạn có biết giới hạn của validation hay không.

### 2.5 Thiết kế response lỗi

Tool có thể thất bại, và cách chúng báo lỗi quyết định agent có khôi phục được hay không:

| Loại lỗi | isRetryable | Ví dụ |
|-----------|------------|----------|
| Transient (tạm thời) | true | Timeout, dịch vụ không khả dụng, rate limit |
| Validation (hợp lệ hóa) | false | Sai định dạng input, thiếu trường bắt buộc |
| Business logic (nghiệp vụ) | false | Số dư không đủ, vi phạm chính sách |
| Permission (quyền) | false | Không được xác thực, tài nguyên bị cấm |
| Not found (không tìm thấy) | false | Tài nguyên không tồn tại |

Các quy tắc mà kỳ thi kiểm tra trực tiếp:

- **Phân biệt lỗi truy cập với kết quả rỗng hợp lệ.** "Permission denied" và "no results found" đòi hỏi hành vi agent khác nhau; gộp chúng thành một danh sách rỗng sẽ đầu độc quá trình suy luận phía sau.
- Trả về ngữ cảnh lỗi có cấu trúc: loại lỗi, việc đã thử làm, kết quả một phần, các lựa chọn thay thế được đề xuất.
- Âm thầm trả về kết quả rỗng như thể thành công là một anti-pattern vì nó chặn mất khả năng khôi phục.

```json
{
  "status": "partial_failure",
  "completed": ["repo_scan", "dependency_check"],
  "failed": {
    "tool": "security_scan",
    "error_type": "timeout",
    "attempted": "Full repository security scan",
    "partial_results": "Scanned 47 of 120 files before timeout",
    "alternatives": ["Retry with reduced scope", "Queue for batch processing"]
  }
}
```

## Chương 3: Điều phối đa agent

### 3.1 Hub-and-spoke

Kiến trúc đa agent chính của kỳ thi này. Các quy tắc cần thuộc lòng:

- Một **coordinator** (hub) quản lý toàn bộ giao tiếp. Các subagent không bao giờ nói chuyện trực tiếp với nhau.
- Các subagent chạy với **context window được cô lập**. Chúng không kế thừa lịch sử của coordinator; mọi thứ subagent cần đều phải được truyền tường minh trong prompt của nó.
- Coordinator có thể phát ra nhiều lời gọi subagent trong một response để thực thi **song song**, hoặc chờ các phụ thuộc để thực thi **tuần tự**.
- Lỗi được **cô lập**: một subagent bị crash không kéo sập coordinator hay các subagent anh em.

| Khía cạnh | Hub-and-spoke | Flat (tất cả trong một) |
|--------|--------------|-------------------|
| Context | Mỗi subagent chỉ nhận những gì nó cần | Một agent nắm giữ mọi thứ |
| Phạm vi ảnh hưởng của lỗi | Một subagent | Toàn bộ hệ thống |
| Số tool mỗi agent | 4-5 tool có phạm vi riêng | Nạp tất cả, việc chọn tool suy giảm |
| Mở rộng | Thêm subagent một cách độc lập | Refactor khối monolith |
| Phù hợp với | Công việc phức tạp, đa lĩnh vực | Tác vụ đơn giản, một lĩnh vực |

### 3.2 Nguyên tắc thiết kế subagent

- **Một trách nhiệm duy nhất** cho mỗi subagent (quét bảo mật, phân tích dependency, chất lượng code).
- **Tool có phạm vi riêng**: chỉ 4-5 tool mà công việc của subagent đó yêu cầu.
- **Hợp đồng tường minh**: định nghĩa coordinator truyền vào gì và nhận lại gì.
- **Timeout** cho mỗi subagent; coordinator không bao giờ chờ vô thời hạn.
- **Chuẩn hóa kết quả**: các subagent trả về một định dạng chuẩn duy nhất để coordinator hợp nhất mà không cần phân tích riêng cho từng agent.

### 3.3 Song song, tuần tự, kết hợp

| Mẫu | Dùng khi | Ví dụ |
|---------|----------|---------|
| Sequential (tuần tự) | Output của bước N làm input cho bước N+1 | Research → Analyze → Recommend |
| Parallel (song song) | Các bước độc lập với nhau | Quét năm repository đồng thời |
| Hybrid (kết hợp) | Các phụ thuộc hỗn hợp | Quét song song → hợp nhất tuần tự → báo cáo cuối |

### 3.4 Phân rã tác vụ

Hai họ:

- **Pipeline cố định**: một chuỗi các giai đoạn định trước. Dễ dự đoán, dễ kiểm thử, phù hợp khi workflow đã biết trước.
- **Phân rã động**: coordinator lập kế hoạch các subtask lúc runtime dựa trên những gì nó khám phá được. Phù hợp với các cuộc điều tra mở; tốn nhiều token hơn và cần ngân sách chặt chẽ hơn.

Phân rã quá mức là một cái bẫy hay gặp trong đề thi: chia công việc nhỏ không đáng kể ra nhiều subagent làm tăng chi phí điều phối mà không mang lại lợi ích cô lập nào.

### 3.5 State machine và quản lý session

Các workflow phức tạp được mô hình hóa gọn gàng dưới dạng state machine: các trạng thái như planning, executing, waiting_for_tool, reviewing, escalating, complete, failed; các chuyển trạng thái được điều khiển bởi giá trị `stop_reason`, kết quả tool và kết quả validation; các guard là điều kiện tiên quyết được kiểm bằng chương trình. Lợi ích là khôi phục sau crash: lưu trạng thái, rồi tiếp tục từ đó.

Cơ chế session xuất hiện trong các câu hỏi:

- `--resume <session>` tiếp tục một session trước đó với toàn bộ lịch sử còn nguyên.
- `fork_session` tạo một nhánh bản sao độc lập từ một baseline chung; các thay đổi trong bản fork không bao giờ lan ngược trở lại.

### 3.6 Điều phối trong code

Các mẫu coordinator ở trên, như chúng thực sự trông ra sao. Fan-out song song nghĩa là phát ra nhiều lời giao việc trong một lượt và hợp nhất khi tất cả trả về; tuần tự nghĩa là await từng phụ thuộc:

```python
# Parallel: independent subtasks, spawned together, merged once
scan_prompts = [scanner_prompt(repo, findings_schema) for repo in repos]
results = run_subagents_parallel(scan_prompts, timeout_s=300)   # isolated contexts
merged = merge_findings([r for r in results if r is not None])  # tolerate failures

# Sequential: B needs A's output, so A completes first
outline = run_subagent(outline_prompt(document))
draft   = run_subagent(draft_prompt(document, outline))          # outline passed explicitly
```

Hai quy tắc mà kỳ thi kiểm tra hiện ra ngay trong hình dạng của đoạn code: mọi subagent nhận input của nó **tường minh trong prompt** (không có gì được kế thừa), và một subagent thất bại trở thành `None` để chấp nhận, thay vì một exception phá hỏng công việc của các subagent anh em.

Một structured handoff, dù là từ subagent đến coordinator hay từ agent đến con người, mang theo trạng thái chứ không phải văn xuôi:

```json
{
  "handoff_reason": "policy_ambiguity",
  "conversation_summary": "Customer requests refund of $840 for order 19384, outside the 30-day window by 3 days",
  "attempted": ["standard_refund_policy_check", "manager_exception_lookup"],
  "blocking_question": "Does the loyalty-tier exception apply to window overruns under 7 days?",
  "customer_sentiment": "calm",
  "urgency": "normal"
}
```

## Chương 4: Model Context Protocol (MCP)

### 4.1 MCP là gì

MCP là giao thức mở chuẩn hóa cách model khám phá và gọi các tool và nguồn dữ liệu bên ngoài. Một MCP server phơi bày các khả năng (capability); bất kỳ MCP client nào (Claude Code, API thông qua connector, agent của các nhà cung cấp khác) đều có thể dùng chúng mà không cần tích hợp tùy chỉnh.

### 4.2 Ba loại capability

Kỳ thi mong bạn phân biệt rạch ròi các loại này:

- **Tools**: các hàm Claude có thể gọi, có tham số và kết quả (`create_issue`, `search_documents`).
- **Resources**: các danh mục nội dung chỉ đọc mà Claude có thể duyệt. Là dữ liệu, không bao giờ là hành động (GitHub issue, tài liệu, database schema).
- **Prompts**: các prompt template tái sử dụng do server cung cấp, đóng gói phần prompt engineering đặc thù theo lĩnh vực.

Ba primitive trong code server, dùng phong cách FastMCP của Python SDK:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("support-kb")

@mcp.tool()
def search_tickets(query: str, status: str = "open") -> str:
    """Search support tickets by keyword. Use status='closed' for resolved tickets."""
    return json.dumps(ticket_store.search(query, status))

@mcp.resource("kb://articles/{article_id}")
def get_article(article_id: str) -> str:
    """A knowledge-base article, addressable by id, browsable by the client."""
    return kb.fetch(article_id)

@mcp.prompt()
def triage_ticket(ticket_text: str) -> str:
    """Reusable triage prompt with the team's severity rubric baked in."""
    return f"Classify severity using the P1-P4 rubric...\n\nTicket:\n{ticket_text}"

mcp.run()
```

Một server, ba loại capability: tool là **hành động** mà model gọi, resource là **dữ liệu** mà client có thể duyệt và đính kèm, còn prompt là **know-how** được đóng gói. Các câu hỏi thi mô tả một yêu cầu và hỏi primitive nào phù hợp; đáp án suy ra từ việc yêu cầu đó là một hành động, dữ liệu, hay một bộ chỉ dẫn tái sử dụng.

### 4.3 Cấu hình và phạm vi

| File | Phạm vi | Quản lý phiên bản | Công dụng |
|------|-------|--------------------|-----|
| `.mcp.json` | Project | Có | Cấu hình tool cho cả nhóm |
| `~/.claude.json` | User | Không | Tùy chọn cá nhân, thử nghiệm |

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_TOKEN": "${GITHUB_TOKEN}" }
    }
  }
}
```

Hai quy tắc có trọng lượng trong kỳ thi: secret được đưa vào qua việc mở rộng `${ENV_VAR}` và không bao giờ commit dưới dạng thô, và cấu hình cấp project là đáp án bất cứ khi nào cả nhóm cần cùng một bộ server.

## Chương 5: Claude Code

Bề mặt được cấu hình nhiều nhất trong kỳ thi (20% với tư cách một lĩnh vực riêng, và còn xuất hiện lại bên trong các kịch bản).

### 5.1 Phân cấp CLAUDE.md

| Vị trí | Phạm vi | Quản lý phiên bản | Được nạp |
|----------|-------|--------------------|--------|
| `~/.claude/CLAUDE.md` | User (cá nhân) | Không | Luôn luôn, chỉ cho user này |
| `PROJECT_ROOT/CLAUDE.md` hoặc `.claude/CLAUDE.md` | Project (nhóm) | Có | Luôn luôn, cho mọi người |
| `subdirectory/CLAUDE.md` | Thư mục | Có | Chỉ khi làm việc trong thư mục đó |

**Cái bẫy mà kỳ thi rất ưa dùng:** một developer đặt chuẩn của nhóm vào `~/.claude/CLAUDE.md` rồi thắc mắc vì sao đồng đội phớt lờ chúng. Cấu hình cấp user là của cá nhân và không bao giờ đi kèm repo. Chỉ dẫn cho nhóm thuộc về file cấp project, được commit vào version control.

Hướng dẫn về nội dung: chuẩn lập trình, lệnh test, quyết định kiến trúc, tiêu chí review. Giữ các quy tắc cụ thể và hành động được ("Run `npm test` before committing"), đặt những quy tắc quan trọng nhất lên đầu, và không bao giờ đặt secret vào đó.

### 5.2 Rule theo đường dẫn cụ thể

`.claude/rules/` chứa các file rule với danh sách glob `paths:` trong frontmatter; mỗi file chỉ được nạp khi Claude chỉnh sửa các file khớp:

```yaml
---
paths:
  - "src/api/**/*.ts"
---
All API endpoints must validate input using zod schemas.
```

### 5.3 Skills và slash command

Skills là các phần mở rộng tái sử dụng dựa trên prompt, có YAML frontmatter. Các trường hay bị hỏi:

```yaml
---
name: "review-security"
description: "Performs a security-focused code review"
context: fork          # runs in an isolated subagent
allowed-tools: [Read, Grep, Glob]
argument-hint: "file path or directory to review"
---
```

`context: fork` cô lập skill trong một subagent để output dài dòng không làm ô nhiễm cuộc hội thoại chính. `allowed-tools` áp dụng nguyên tắc đặc quyền tối thiểu (least privilege).

### 5.4 Hook

Hook chạy các lệnh shell tại các sự kiện trong vòng đời. Chúng là ví dụ kinh điển của kỳ thi về thực thi bằng chương trình. Các sự kiện cốt lõi:

| Sự kiện | Kích hoạt | Công dụng điển hình |
|-------|--------|-------------|
| PreToolUse | Trước khi một tool thực thi | Chặn các thao tác nguy hiểm, kiểm soát các yêu cầu tuân thủ |
| PostToolUse | Sau khi một tool hoàn tất | Linter, formatter, kiểm tra output |
| UserPromptSubmit | Khi user gửi một prompt | Chèn context, sàng lọc input |
| Stop | Khi Claude sắp kết thúc | Xác minh các bước bắt buộc đã thực sự chạy |
| PreCompact | Trước khi nén lịch sử | Bảo toàn trạng thái quan trọng |
| SessionStart / SessionEnd | Vòng đời session | Thiết lập, ghi log |
| SubagentStop | Một subagent kết thúc | Kiểm tra output của subagent |

Cấu hình trong `settings.json` lồng theo thứ tự event → matcher group → hook handler. Matcher lọc theo tên tool (khớp chính xác, phân tách bằng `|`, hoặc regex), và trường `if` thu hẹp xuống các lời gọi cụ thể:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(rm *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [ { "type": "command", "command": "npx eslint --fix" } ]
      }
    ]
  }
}
```

Một hook script điều khiển kết quả thông qua exit code và output của nó: **exit 0** cho phép (và có thể trả về JSON có cấu trúc để ra quyết định chi tiết), **exit 2 chặn hành động**, với nội dung stderr hoặc một `permissionDecision` dạng JSON giải thích lý do:

```bash
#!/bin/bash
# .claude/hooks/block-rm.sh: deny recursive deletes, allow everything else
COMMAND=$(jq -r '.tool_input.command')
if echo "$COMMAND" | grep -q 'rm -rf'; then
  jq -n '{ hookSpecificOutput: {
    hookEventName: "PreToolUse",
    permissionDecision: "deny",
    permissionDecisionReason: "Destructive command blocked by policy"
  } }'
else
  exit 0
fi
```

Hai chi tiết cần thuộc lòng: không có sự kiện commit riêng, nên "luôn chạy test trước khi commit" là một hook `PreToolUse` khớp `Bash` với `if` trên `git commit`; và các hook được định nghĩa trong `settings.json` cấp project đã commit sẽ đến với cả nhóm, trong khi các hook trong `~/.claude/settings.json` là của cá nhân.

Bất cứ khi nào một câu hỏi hỏi cách **đảm bảo** một hành vi (test luôn chạy trước khi commit, `rm -rf` không bao giờ được thực thi), đáp án là hook. Một chỉ dẫn trong CLAUDE.md là hướng dẫn mà model có lẽ sẽ làm theo; hook là cơ chế mà nó không thể né tránh.

### 5.5 Import, file local và các lệnh session

Bốn cơ chế hoàn thiện bề mặt cấu hình, và mỗi cơ chế đều từng xuất hiện trong các câu hỏi kịch bản:

- **Import bằng `@path`.** Một CLAUDE.md có thể kéo các file khác vào bằng cú pháp `@path/to/file`: `See @README for the project overview and @docs/git-instructions.md for the git workflow.` Import được phân giải tương đối so với file thực hiện import, đệ quy tối đa bốn cấp, và bị bỏ qua bên trong backtick và code block. File được import sẽ nạp khi khởi chạy, nên import giúp tổ chức nội dung chứ không tiết kiệm context.
- **`CLAUDE.local.md`.** Các chỉ dẫn cá nhân, riêng cho project, được nạp cùng CLAUDE.md của project và thuộc về `.gitignore`: URL sandbox, dữ liệu test ưa thích, bất cứ thứ gì đúng với bạn và sai với nhóm. Điều này hoàn tất câu hỏi về vị trí đặt: cho cả nhóm → file project được commit; cá nhân ở mọi nơi → `~/.claude/CLAUDE.md`; cá nhân cho project này → `CLAUDE.local.md`.
- **`/compact` và những gì còn tồn tại sau đó.** Compaction tóm tắt lịch sử hội thoại để lấy lại context. CLAUDE.md ở thư mục gốc project vẫn còn: nó được đọc lại từ đĩa và chèn lại sau đó. Các chỉ dẫn chỉ đưa ra trong hội thoại thì không còn, đó chính là lý do các quy tắc bền vững thuộc về file thay vì chat.
- **`/init`, `/memory`, `/context`.** `/init` sinh một CLAUDE.md khởi đầu bằng cách phân tích codebase, `/memory` mở các file memory để chỉnh sửa, và `/context` cho thấy file nào thực sự đã được nạp vào session hiện tại, bước debug đầu tiên khi Claude phớt lờ một chỉ dẫn.

### 5.6 Plan Mode so với thực thi trực tiếp

| Plan Mode | Thực thi trực tiếp |
|-----------|-----------------|
| Thay đổi phối hợp nhiều file | Sửa lỗi trong một file |
| Nhiều cách tiếp cận kiến trúc hợp lệ | Một stack trace chỉ rõ chỗ lỗi |
| Khám phá codebase lạ | Bổ sung đơn giản vào các file đã biết |
| Refactor cắt ngang nhiều phần | Lỗi chính tả và chỉnh sửa nhỏ |

### 5.7 Tool dựng sẵn

| Tool | Mục đích | Chi tiết có trọng lượng trong kỳ thi |
|------|---------|------------------------|
| Grep | Tìm kiếm nội dung file | Regex, dựa trên ripgrep |
| Glob | Khớp đường dẫn file | Các mẫu như `**/*.ts` |
| Read | Đọc file | Khoảng dòng, hình ảnh, PDF |
| Edit | Sửa đổi có mục tiêu | Cần một đoạn văn bản neo duy nhất để khớp |
| Write | Tạo mới hoặc ghi đè | Edit để thay đổi, Write cho file mới |
| Bash | Lệnh shell | Thư mục làm việc được đặt lại giữa các lời gọi |

Điều tra tăng dần: dùng Grep/Glob để định vị, Read vùng liên quan, rồi Edit. Đọc nguyên các file lớn vào context trong khi một lần tìm kiếm là đủ chính là anti-pattern đang được thăm dò.

### 5.8 CI/CD và headless mode

- `-p` / `--print`: chế độ không tương tác; nếu thiếu nó, pipeline sẽ treo chờ input. Đây là cờ thiết yếu.
- `--output-format json`: output máy có thể phân tích.
- `--tools "Read,Grep,Glob"`: giới hạn lần chạy chỉ với các tool dựng sẵn đó (đặc quyền tối thiểu trong tự động hóa).
- `--allowedTools` là một cờ khác: nó phê duyệt trước các tool để chúng chạy mà không cần hỏi quyền, còn `--disallowedTools` gỡ bỏ hoặc từ chối các tool cụ thể. Một job CI cần cả giới hạn lẫn không hỏi quyền dùng `--tools` cho vế đầu và `--allowedTools` cho vế sau.

```bash
claude -p "Review this PR for security issues" --output-format json --tools "Read,Grep,Glob"
```

Hai nguyên tắc đi kèm: đưa các phát hiện trước đó vào prompt để các lần review lặp lại chỉ báo cáo vấn đề mới, và tách biệt việc sinh khỏi việc review. Một model review code mà nó vừa viết, trong cùng một session, vẫn giữ lập luận đã tạo ra code đó và thiên về chấp thuận nó. Các phiên review độc lập khắc phục điều này.

## Chương 6: Prompt engineering và structured output

### 6.1 Tiêu chí tường minh thắng chỉ dẫn mơ hồ

"Hãy thận trọng" không làm giảm false positive, và "hãy kỹ lưỡng" không cải thiện độ phủ. Các chỉ dẫn hiệu quả nêu rõ tiêu chí: "Only flag issues with severity high or above that have a direct security impact." "Check for SQL injection, XSS, CSRF, and authentication bypass." Phép thử cho một tiêu chí tốt: người đọc output có thể xác minh được tiêu chí đó có đạt hay không.

Hình dạng của system prompt: vai trò trước, rồi các tiêu chí tường minh được đánh số, rồi các câu nêu ranh giới ("Do NOT suggest style changes"), rồi định dạng output chính xác.

### 6.2 Few-shot example: chúng làm được và không làm được gì

Dùng 2-4 ví dụ có chủ đích minh họa lập luận phân loại và định dạng output, gồm ít nhất một ví dụ về thứ KHÔNG nên đánh dấu và một trường hợp biên khó.

Điều few-shot không làm được, và kỳ thi có kiểm tra: **thực thi thứ tự hay sự tuân thủ**. Các ví dụ cho thấy tool được gọi đúng thứ tự không đảm bảo thứ tự đó. Thứ tự là một yêu cầu tuân thủ, và các yêu cầu tuân thủ cần được thực thi bằng chương trình (hook, gate, orchestration).

### 6.3 Prompt chaining

Công việc phức tạp được chia thành các prompt nối chuỗi tập trung, mỗi prompt làm một việc: extract → validate → enrich → format. Mỗi giai đoạn có chỉ dẫn riêng và validation riêng. Một prompt khổng lồ làm mọi thứ cùng lúc kém tin cậy hơn và khó debug hơn nhiều.

### 6.4 Interview pattern và tự sửa lỗi

Hai mẫu có tên mở rộng chaining và cả hai đều xuất hiện trong câu hỏi kịch bản:

- **Interview pattern** đảo ngược luồng: thay vì đoán model cần gì, bạn chỉ dẫn cho nó hỏi. "Before drafting the migration plan, ask me up to five questions about constraints you need and cannot infer from the repository." Mẫu này phù hợp với các tác vụ mà yêu cầu nằm trong đầu con người, và nó thắng một prompt dài mang tính suy đoán mà đoán sai.
- **Tự sửa lỗi như một lượt riêng.** Sau khi sinh, một prompt tiếp theo yêu cầu model kiểm tra output của chính nó theo các tiêu chí tường minh: "Review the extraction above against the schema. List any field where the value is not directly supported by the source text, then output the corrected JSON." Một lượt tự sửa lỗi với tiêu chí có tên sẽ bắt được lỗi thật; cũng chỉ dẫn đó gộp vào prompt gốc ("double-check your work") thì phần lớn không hiệu quả. Lưu ý ranh giới từ Mục 6.7: tự sửa lỗi theo *tiêu chí* thì có ích, còn tự *review* chất lượng mở trong cùng context vẫn thiên lệch, đó là lý do các instance review độc lập tồn tại.

### 6.5 Thiết kế schema cho structured output

Ép việc trích xuất đi qua một schema (structured outputs, hoặc một tool được định nghĩa với schema và bị ép bằng `tool_choice` trên các model cho phép ép), và thiết kế schema cho thế giới thực:

- **Trường nullable** cho dữ liệu có thể không tồn tại trong nguồn.
- **Giá trị enum `"unclear"`** cho các trường thực sự mơ hồ.
- **`"other"` kèm một chuỗi chi tiết** cho các danh mục nằm ngoài enum định sẵn.

Mỗi trường nên có một đường thoát "tôi không biết" nhẹ nhàng. Một trường bắt buộc, không nullable cho thông tin đôi khi vắng mặt đảm bảo sẽ có lỗi validation mà không retry nào sửa được.

### 6.6 Validation và retry

Khi việc trích xuất không qua validation, prompt retry mang ba thứ: tài liệu gốc, output bị lỗi, và các lỗi validation cụ thể, kèm chỉ dẫn chỉ sửa đúng những lỗi đó.

Ranh giới hay bị hỏi: **retry sửa lỗi thực thi, không bao giờ sửa khoảng trống thông tin.** Nếu Claude định dạng sai một ngày tháng, retry sẽ sửa được. Nếu tài liệu nguồn đơn giản là không có số liệu doanh thu, không số lần retry nào tạo ra được nó; schema nullable sẽ hấp thụ trường hợp này.

### 6.7 Batch API

| Khía cạnh | Batch API | Real-time API |
|--------|-----------|---------------|
| Chi phí | Rẻ hơn 50% | Tiêu chuẩn |
| Xử lý | Tới 24 giờ | Vài giây |
| SLA về độ trễ | Không có | Có |
| Vòng lặp tool | Không: một request không thể chạy tool và tiếp tục giữa chừng | Có |
| Đối chiếu | `custom_id` cho mỗi request | Hội thoại/session |
| Phù hợp với | Báo cáo qua đêm, kiểm toán hàng tuần, trích xuất hàng loạt | Hướng người dùng, tương tác |

Cái bẫy muôn thuở: đề xuất Batch cho bất cứ việc gì có người dùng đang chờ. Không có SLA nghĩa là có thể mất 24 giờ. Cái bẫy ngược lại cũng xuất hiện: trả giá real-time cho công việc hàng loạt qua đêm mà Batch sẽ giảm một nửa chi phí.

### 6.8 Review đa instance

Tự review trong cùng context là thiên lệch: model giữ lại lập luận đã tạo ra output và có xu hướng xác nhận nó. Review trong production dùng các instance độc lập chỉ thấy sản phẩm, không thấy cuộc hội thoại đã sinh ra nó. Với code, hãy tách các lượt xét từng file (vấn đề cục bộ) khỏi một lượt tích hợp xuyên file (vấn đề hệ thống).

## Chương 7: Quản lý context trong production

### 7.1 Lost-in-the-middle

Model chú ý tốt đến phần đầu và phần cuối của context window và kém ở phần giữa. Những hệ quả mà kỳ thi dựng câu hỏi trên đó:

- Thông tin quan trọng thuộc về **phần đầu** (hoặc phần cuối), không bao giờ bị chôn ở giữa context.
- "Tăng context window" không phải là cách sửa các vấn đề về chú ý và là một đáp án bẫy đã được đánh dấu. Hãy tái cấu trúc thay vào đó: trích các sự kiện chính thành một khối ở đầu, hoặc chia thành các lượt tập trung.

### 7.2 Giữ context gọn

- **Cắt gọt output của tool** xuống các trường mà bước tiếp theo cần trước khi thêm vào lịch sử.
- **Lược bỏ nghi thức**: các thông báo "file saved successfully" và những thành công không liên quan khác.
- **Tóm tắt lũy tiến**: cứ mỗi N lời gọi tool, thay lịch sử chi tiết bằng một bản tóm tắt.
- **Trích xuất sự kiện chính**: kéo tên, con số, ngày tháng và quyết định vào một khối có cấu trúc bền vững ở đầu prompt.
- **File scratchpad**: lưu các phát hiện hoàn toàn bên ngoài window, và chỉ đọc lại những gì cần.
- **Chuyển việc cho subagent**: mười file cần phân tích nghĩa là mười context subagent tập trung trả về các bản tóm tắt, không bao giờ là một context chứa cả mười.

### 7.3 Input nhận biết vị trí và scratchpad

Input nhận biết vị trí áp dụng đường cong chú ý một cách có chủ ý. Cùng các sự kiện đó, được tái cấu trúc để khối quan trọng đứng đầu:

```python
prompt = f"""CASE FACTS (authoritative, extracted from prior steps):
- Customer: {facts['customer_id']}, tier: {facts['tier']}
- Order {facts['order_id']}: ${facts['amount']}, delivered {facts['delivered']}
- Policy window: 30 days; request is {facts['days_over']} days past it

TASK: {task}

SUPPORTING MATERIAL (reference only):
{long_tool_outputs}"""
```

Scratchpad chuyển trạng thái ra khỏi window hoàn toàn. Agent thêm các phát hiện vào một file trong lúc làm việc và chỉ đọc lại những gì bước tiếp theo cần:

```python
def note(finding: dict):
    with open("scratchpad.jsonl", "a") as f:
        f.write(json.dumps(finding) + "\n")

def recall(topic: str) -> list[dict]:
    return [json.loads(l) for l in open("scratchpad.jsonl")
            if topic in l]          # selective read-back, never the whole file
```

Điểm mấu chốt của mẫu này là việc đọc lại có chọn lọc: một scratchpad bị đổ nguyên vào mọi prompt chẳng khác nào phát minh lại đúng cái context phình to mà nó sinh ra để ngăn chặn.

### 7.4 Phát hiện sự suy giảm context

Các dấu hiệu cho thấy model đã mất mạch:

- Trả lời không nhất quán cho cùng một câu hỏi trong một session
- Nhắc đến "các mẫu điển hình" thay vì các phát hiện cụ thể từ cuộc hội thoại này
- Chạy lại các tool mà kết quả đã có trong lịch sử
- Trích dẫn thông tin chưa từng được cung cấp

Cách khắc phục: scratchpad, chuyển việc cho subagent, và nén (compaction) cuộc hội thoại trong khi giữ lại những điều thiết yếu.

## Chương 8: Độ tin cậy, escalation và khôi phục

### 8.1 Escalation và human-in-the-loop

Escalate khi:

- Khách hàng yêu cầu rõ ràng gặp con người
- Chính sách **mơ hồ** và không có quy tắc rõ ràng nào áp dụng
- Agent không đạt tiến triển sau nhiều lần thử (phát hiện vòng lặp một cách tất định)
- Hành động không thể đảo ngược (xóa, hoàn tiền vượt ngưỡng)
- Các nguồn mâu thuẫn theo cách không thể giải quyết bằng chương trình

KHÔNG escalate chỉ vì:

- Khách hàng nghe có vẻ bực bội (cảm xúc không phải là trigger)
- Độ tin cậy do chính model tự báo cáo thấp (**điểm confidence được hiệu chỉnh rất kém**, và kỳ thi kiểm tra cái bẫy này đích danh)
- Tác vụ phức tạp nhưng nằm trong chính sách rõ ràng

Mô hình tư duy: **độ phức tạp là việc của agent; sự mơ hồ là việc của con người.** Handoff có cấu trúc: trạng thái, tóm tắt lịch sử, những gì đã thử, lý do escalation được kích hoạt.

### 8.2 Lan truyền lỗi trong chuỗi

Đã được trình bày về mặt cơ chế ở Chương 2.5; các quy tắc ở cấp điều phối: giữ lại kết quả một phần (ba trong bốn lần quét thành công vẫn có giá trị), cung cấp cho coordinator ngữ cảnh có cấu trúc để ra quyết định khôi phục, và không bao giờ để một lỗi lan sang các subagent không liên quan.

### 8.3 Khôi phục sau crash

Các agent chạy lâu tạo checkpoint vào một **file manifest**: các bước đã hoàn thành, các bước đang chờ, kết quả trung gian, dấu thời gian. Khi khởi động lại, coordinator nạp manifest vào prompt mới và tiếp tục từ checkpoint. Hai thuộc tính hỗ trợ:

- **Idempotency**: các lời gọi tool an toàn khi phát lại mà không sinh tác dụng phụ trùng lặp, nên thực thi lại từ checkpoint là vô hại.
- **Circuit breaker**: sau N lần thất bại liên tiếp của một tool, ngừng retry, chuyển sang phương án dự phòng, đặt lại sau thời gian cooldown.
- **Graceful degradation**: một tool không thiết yếu bị lỗi nên thu hẹp output ("kết quả không bao gồm lần quét bảo mật vì nó không khả dụng"), không bao giờ hủy cả workflow.

### 8.4 Chú thích độ phủ

Khi một agent báo cáo về công việc trải trên nhiều mục (file đã review, repo đã quét, tài liệu đã xử lý), hãy yêu cầu một chú thích độ phủ tường minh thay vì tin vào sự im lặng:

```json
{
  "reviewed": ["auth.py", "sessions.py", "tokens.py"],
  "skipped": [
    { "file": "legacy_crypto.py", "reason": "exceeds single-pass size; queued for focused pass" }
  ],
  "coverage": "3 of 4 files"
}
```

Nếu không có chú thích, "không tìm thấy vấn đề nào trong lần kiểm toán" và "không tìm thấy vấn đề nào trong 60% lần kiểm toán thực sự đã chạy" là không thể phân biệt, đó chính là lỗi mà kỳ thi thăm dò. Cùng nguyên tắc này đã tạo ra các response lỗi một phần có cấu trúc ở Chương 2.5; chú thích độ phủ mở rộng nó từ lỗi sang hoạt động bình thường.

### 8.5 Provenance (nguồn gốc dữ liệu)

Khi tổng hợp từ nhiều nguồn: ánh xạ mọi khẳng định về nguồn của nó (URL, tài liệu, đoạn trích, ngày). Khi các nguồn mâu thuẫn, chú thích CẢ HAI giá trị kèm ghi nhận nguồn và phơi bày sự mâu thuẫn; âm thầm chọn một giá trị là anti-pattern hay bị hỏi. Phân biệt trích dẫn nguyên văn, diễn giải và suy luận, và theo dõi mức độ cập nhật.

### 8.6 Đảm bảo chất lượng vượt ra ngoài mức trung bình

Độ chính xác tổng hợp 97% có thể che giấu sự thất bại hoàn toàn ở một loại tài liệu hiếm: nếu 90% input dễ, 10% khó có thể đang thất bại hoàn toàn sau một con số trung bình dễ chịu. Đáp án được hỏi là **lấy mẫu phân tầng (stratified sampling)**: lấy mẫu theo loại tài liệu VÀ theo trường, đặt ngưỡng cho từng tầng, và chuyển các trích xuất có confidence thấp sang con người review thay vì âm thầm chấp nhận.

---

# Phần II: Ghi chú theo lĩnh vực thi

Các bản tóm tắt hướng đến ôn tập. Mỗi lĩnh vực liệt kê những gì bạn phải biết (sự kiện) và những gì bạn phải làm được (phán đoán), rồi đến các anti-pattern của lĩnh vực đó.

## Lĩnh vực 1: Agentic Architecture & Orchestration (27%)

**Cần biết:** vòng lặp agentic và ngữ nghĩa của `stop_reason`; các quy tắc hub-and-spoke (context cô lập, truyền dữ liệu tường minh, giao tiếp qua trung gian coordinator); thực thi song song vs tuần tự vs kết hợp; phân rã cố định vs động; mô hình hóa bằng state machine; `--resume` vs `fork_session`; cơ chế ngân sách token (cảnh báo mềm ~80%, dừng cứng bằng chương trình).

**Cần làm được:** thiết kế một vòng lặp kết thúc theo ngữ nghĩa thay vì giới hạn số vòng; quyết định subagent thực sự cần context nào; chọn song song hay tuần tự từ các phụ thuộc dữ liệu; nhận ra phân rã quá mức; đặt ngân sách token ngoài tầm kiểm soát của model.

**Anti-pattern:** phân tích văn xuôi để kết thúc; giới hạn số vòng làm cách dừng chính; chia sẻ toàn bộ context của coordinator với subagent; few-shot example để ép thứ tự tool; để lỗi của một subagent lan truyền.

## Lĩnh vực 2: Tool Design & MCP Integration (18%)

**Cần biết:** description là cơ chế định tuyến; điểm ngọt 4-5 tool và sự suy giảm ở ~18+; ba giá trị `tool_choice`; phân loại lỗi isRetryable; `.mcp.json` (project, được commit) vs `~/.claude.json` (user, cá nhân); mở rộng secret `${ENV_VAR}`; MCP tools vs resources vs prompts; mục đích của các tool dựng sẵn.

**Cần làm được:** viết một description có mục đích, tham số, ranh giới, ví dụ và hành vi khi lỗi; phân loại khả năng retry của một lỗi; thiết kế response lỗi có cấu trúc kèm kết quả một phần; phân biệt lỗi truy cập với kết quả rỗng; chọn đúng loại MCP capability cho một yêu cầu.

**Anti-pattern:** định tuyến theo tên tool; agent làm-tất-cả với 18+ tool; secret thô trong cấu hình được commit; response chung chung "error occurred"; coi kết quả rỗng là thành công.

## Lĩnh vực 3: Claude Code Configuration & Workflows (20%)

**Cần biết:** phân cấp CLAUDE.md và cấp nào được quản lý phiên bản; cái bẫy chuẩn-của-nhóm-trong-cấu-hình-user; phạm vi đường dẫn của `.claude/rules/`; frontmatter của skill (`context: fork`, `allowed-tools`, `argument-hint`); các sự kiện hook và cú pháp `settings.json` của chúng; tiêu chí Plan Mode; các cờ headless (`-p`, `--output-format json`, `--tools` để giới hạn, `--allowedTools` để phê duyệt trước).

**Cần làm được:** đặt một quy tắc ở đúng cấp phân cấp; chuyển một yêu cầu "Claude phải luôn/không bao giờ" thành hook đúng; giới hạn tool của skill ở đặc quyền tối thiểu; quyết định Plan Mode vs thực thi trực tiếp từ hình dạng của thay đổi; nối một lượt CI review vẫn không tương tác và chỉ báo cáo phát hiện mới.

**Anti-pattern:** chuẩn của nhóm trong `~/.claude/CLAUDE.md`; hướng dẫn trong CLAUDE.md ở nơi cần hook; skill với tool không hạn chế; gọi CI thiếu `-p`; tự review trong chính session sinh code.

## Lĩnh vực 4: Prompt Engineering & Structured Output (20%)

**Cần biết:** học thuyết tiêu chí tường minh, kiểm chứng được; phạm vi của few-shot (định dạng và lập luận thì được, tuân thủ thì không); các giai đoạn của prompt chaining; thiết kế schema nullable/unclear/other; các đầu vào của vòng lặp validation-retry; lỗi thực thi vs khoảng trống thông tin; bảng đầy đủ Batch vs real-time; lý do của review đa instance.

**Cần làm được:** viết lại chỉ dẫn mơ hồ thành tiêu chí kiểm chứng được; xây một bộ few-shot 2-4 ví dụ gồm cả ví dụ phủ định; thiết kế schema chịu được dữ liệu thiếu và mơ hồ; dựng prompt retry; định tuyến một workload đúng giữa Batch và real-time; thiết lập review không thiên lệch.

**Anti-pattern:** "hãy thận trọng/kỹ lưỡng" làm chỉ dẫn; few-shot để ép thứ tự; retry để gợi ra dữ liệu không có; Batch cho người dùng đang chờ; định dạng JSON chỉ bằng prompt; enum không có giá trị thoát.

## Lĩnh vực 5: Context Management & Reliability (15%)

**Cần biết:** lost-in-the-middle và các cách giảm thiểu; cắt gọt, lược bỏ, tóm tắt lũy tiến, khối sự kiện chính, scratchpad, chuyển việc cho subagent; các tín hiệu suy giảm; trigger và non-trigger của escalation; khôi phục sau crash dựa trên manifest; idempotency, circuit breaker, graceful degradation; provenance khẳng định-nguồn và chú thích mâu thuẫn; lấy mẫu phân tầng vs ngẫu nhiên.

**Cần làm được:** tái cấu trúc một prompt để các sự kiện quan trọng đứng đầu; phát hiện suy giảm từ các tín hiệu hành vi; viết chính sách escalation kích hoạt khi mơ hồ và không thể đảo ngược, không bao giờ vì cảm xúc hay độ tự tin tự báo cáo; thiết kế manifest checkpoint; đưa ra góc nhìn chất lượng theo từng tầng mà một chỉ số tổng hợp che giấu.

**Anti-pattern:** "context window lớn hơn" như cách sửa vấn đề chú ý; không lưu trạng thái trong workflow dài; độ chính xác tổng hợp không phân tầng; bỏ đi kết quả một phần; âm thầm giải quyết mâu thuẫn giữa các nguồn.

---

# Phần III: Chuẩn bị cho kỳ thi

## Thang bậc chuẩn bị

Hai lớp, theo thứ tự. Mỗi lớp xây trên lớp trước, và các lớp miễn phí đưa bạn đi xa đến bất ngờ. Anthropic đã ngừng đề thi thử chính thức khi các kỳ thi chuyển sang Pearson VUE; các câu hỏi mẫu trong hướng dẫn thi chính thức là những gì còn lại.

| Bước | Tài nguyên | Chi phí |
|------|----------|------|
| 1. Học từ vựng | [Các khóa học của Anthropic Partner Academy](https://claude.com/partners), hướng dẫn thi chính thức, và [các khóa học của Anthropic Academy](https://www.anthropic.com/learn) được ánh xạ trong phần Tài nguyên | Miễn phí |
| 2. Đi tới nguồn gốc | [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) (API, tool use, Agent SDK, MCP) và [tài liệu Claude Code](https://code.claude.com/docs) | Miễn phí |


## Quy tắc vàng và năm mô hình tư duy

**Quy tắc vàng: thực thi bằng chương trình thắng hướng dẫn dựa trên prompt.** Ở bất kỳ câu hỏi nào có cả hai, cơ chế (hook, gate, schema validation, vòng lặp retry, dừng cứng) thắng chỉ dẫn. Prompt mang tính xác suất; cơ chế mang tính tất định. Nếu một hành vi phải LUÔN xảy ra, đáp án không bao giờ là "thêm nó vào system prompt."

Năm mô hình tư duy để đánh giá các lựa chọn đáp án:

1. **Phép thử tất định (Determinism Test).** Giải pháp này có thể thất bại một cách âm thầm không? Nếu có, nó cần được thực thi bằng chương trình.
2. **Nguyên tắc cô lập (Isolation Principle).** Subagent này có cần toàn bộ context này không? Context tối thiểu cần thiết hầu như luôn là đáp án đúng.
3. **Câu hỏi khôi phục (Recovery Question).** Nếu việc này hỏng lúc 3 giờ sáng khi không ai theo dõi, hệ thống có tự khôi phục được không? Ưu tiên các đáp án có lỗi có cấu trúc, kết quả một phần và checkpoint.
4. **Ngân sách chú ý (Attention Budget).** Thông tin quan trọng có bị chôn giữa context không? "Xử lý mọi thứ trong một lượt" thua các lượt tập trung kèm một bước tích hợp.
5. **Kiểm tra hiệu chuẩn (Calibration Check).** Giải pháp này có dựa vào việc Claude tự đánh giá độ tin cậy hay chất lượng của chính nó không? Hãy thay bằng validation bên ngoài và các ngưỡng tất định.

## Bảy anti-pattern

| Anti-pattern | Vì sao sai | Cách đúng |
|--------------|-----------|------------------|
| Few-shot example để ép thứ tự tool | Thứ tự là tuân thủ; few-shot mang tính xác suất | Hook, gate, orchestration |
| Độ tự tin tự báo cáo để escalation | Được hiệu chỉnh kém | Ngưỡng tất định và trigger theo quy tắc |
| Batch API cho các luồng chặn hướng người dùng | Không có SLA, tới 24 giờ | Real-time API với streaming |
| Context lớn hơn = chú ý tốt hơn | Lost-in-the-middle vẫn tồn tại | Các lượt tập trung, sự kiện chính ở đầu |
| Kết quả rỗng âm thầm khi lỗi | Chặn mất khả năng khôi phục | Ngữ cảnh lỗi có cấu trúc kèm kết quả một phần |
| Tất cả tool trên một agent | Việc chọn tool suy giảm từ ~18 tool | 4-5 tool có phạm vi riêng, tách thành subagent |
| Định dạng JSON chỉ bằng prompt | Mang tính xác suất, có thể ra output sai định dạng | Output thực thi bằng schema (structured outputs hoặc tool định nghĩa bằng schema) cộng validation các giá trị |

## Những điểm phân biệt quan trọng

| A | B | Sự khác biệt |
|---|---|----------------|
| `stop_reason: end_turn` | `stop_reason: tool_use` | Xong vs tiếp tục vòng lặp |
| `tool_choice: any` | `tool_choice: auto` | Phải gọi một tool nào đó vs có thể trả lời bằng văn bản |
| `~/.claude/CLAUDE.md` | `.claude/CLAUDE.md` | Cá nhân vs nhóm (được quản lý phiên bản) |
| `context: fork` | Context skill mặc định | Subagent cô lập vs cuộc hội thoại chính |
| Lỗi cú pháp | Lỗi ngữ nghĩa | Schema sửa loại đầu; review bắt loại sau |
| `isRetryable: true` | `isRetryable: false` | Tạm thời vs validation/quyền/logic |
| Batch API | Real-time API | Rẻ hơn 50%, tới 24 giờ, không SLA vs tức thì |
| Plan Mode | Thực thi trực tiếp | Nhiều file/kiến trúc vs một file/hiển nhiên |
| Hook | Chỉ dẫn trong CLAUDE.md | Tất định vs xác suất |
| Lấy mẫu phân tầng | Lấy mẫu ngẫu nhiên | Bắt được lỗi theo từng loại vs che giấu chúng |
| `--resume` | `fork_session` | Tiếp tục cùng session vs nhánh độc lập |
| Lỗi truy cập | Kết quả rỗng hợp lệ | Các lỗi khác nhau đòi hỏi cách khôi phục khác nhau |
| Dừng cứng theo token | Cảnh báo mềm theo token | Ngắt bằng chương trình vs chỉ dẫn kết thúc |

## Chiến lược cho ngày thi

**Thời gian.** 120 phút, 60 câu, trung bình 2 phút mỗi câu. Bốn kịch bản được chọn ngẫu nhiên cho bạn nên không có gì để chọn: dành cho mỗi kịch bản khoảng 25 phút, đọc phần giới thiệu kịch bản một lần cho kỹ trước câu hỏi đầu tiên của nó, và để dành 15 phút cuối cho các câu đã đánh dấu. Chỉ đổi đáp án khi có lỗi rõ ràng.

**Với mỗi câu hỏi**, hãy kiểm tra câu yêu cầu chọn bao nhiêu đáp án, rồi xác định ba điều trước khi đọc các lựa chọn: lĩnh vực nào đang được kiểm tra, câu hỏi tìm cách tiếp cận đúng hay anti-pattern, và Quy tắc vàng có áp dụng không.

**Các mẫu bẫy có tên.** "Update the system prompt to always..." khi đã có một cơ chế. "Increase the context window" cho các vấn đề về chú ý. "Use Claude's confidence score" cho escalation. "Add more few-shot examples" cho việc tuân thủ thứ tự. "97% accuracy proves it works" mà không phân tầng.

## Câu hỏi mẫu có lời giải

Mười hai câu hỏi mới theo phong cách của kỳ thi, kèm lập luận. (Các câu này được viết cho hướng dẫn này.)

**Q1.** Vòng lặp agentic của bạn đôi khi chạy mãi trên các tác vụ mơ hồ. Một đồng đội đề xuất `max_iterations = 15` làm cách sửa. Phản đối mạnh nhất là gì?

- A) 15 vòng là quá thấp cho các tác vụ phức tạp, nên giới hạn cần đặt cao hơn nhiều
- B) Vòng lặp nên kiểm tra xem văn bản trả lời của Claude có nói tác vụ đã xong hay không
- C) Ngân sách token đã khiến giới hạn số vòng thừa trong mọi vòng lặp production như thế này
- D) Một giới hạn chỉ xử lý triệu chứng; `stop_reason` nên kết thúc vòng lặp, còn giới hạn là lưới an toàn

**Đáp án: D.** Hợp đồng chính của vòng lặp là `stop_reason`. Giới hạn số vòng là một biện pháp dự phòng chính đáng nhưng là cơ chế chính kém. Phương án A tranh luận về con số và bỏ lỡ nguyên tắc, B là anti-pattern phân tích văn xuôi, và C nhầm lẫn hai lưới an toàn bổ sung cho nhau.

**Q2.** Một agent hỗ trợ phải chuyển cho con người bất cứ khi nào một khoản hoàn tiền vượt quá $500. Quy tắc này nằm ở đâu?

- A) Trong một gate bằng chương trình kiểm tra số tiền trước khi tool hoàn tiền chạy
- B) Trong system prompt: "Always escalate any refund above $500 to a human agent"
- C) Trong một few-shot example cho thấy khoản hoàn tiền $600 được escalate đúng cách
- D) Trong description của tool hoàn tiền, cạnh các tham số mà nó chấp nhận

**Đáp án: A.** "Bất cứ khi nào" nghĩa là tuân thủ, và tuân thủ được thực thi bằng cơ chế (một kiểm tra trong code trước khi tool hoàn tiền chạy, cùng ý tưởng với một hook `PreToolUse`). Phương án B và C mang tính xác suất, còn D cải thiện việc chọn tool nhưng không thể thực thi một ngưỡng.

**Q3.** Claude phải trả về JSON hợp lệ khớp một schema nghiêm ngặt cho mọi lần trích xuất. Tổ hợp nào đảm bảo định dạng?

- A) Một system prompt có dán schema vào và chỉ dẫn làm theo chính xác
- B) Các few-shot example về output định dạng đúng, mỗi loại tài liệu một ví dụ
- C) Output thực thi bằng schema, chẳng hạn structured outputs, cộng validation các giá trị
- D) Một mức effort cao hơn, để model tự kiểm tra JSON của nó trước khi trả lời

**Đáp án: C.** Thực thi bằng schema (structured outputs, hoặc một tool trích xuất được định nghĩa với JSON schema và bị ép trên các model cho phép) loại bỏ lỗi cú pháp, và validation bắt những gì schema không bắt được, như giá trị sai. Phương án A, B và D mang tính xác suất.

**Q4.** Một pipeline trích xuất tài liệu liên tục thất bại validation ở trường `revenue` với một thiểu số tài liệu. Điều tra cho thấy các tài liệu đó thực sự không chứa số liệu doanh thu. Cách sửa?

- A) Retry các tài liệu thất bại tối đa năm lần trước khi đánh dấu là thất bại
- B) Cho `revenue` là nullable, và để logic phía sau xử lý việc nó vắng mặt
- C) Thêm few-shot example cho thấy revenue được trích xuất đúng
- D) Chuyển các tài liệu đó sang một model mạnh hơn có thể tìm ra số liệu

**Đáp án: B.** Đây là khoảng trống thông tin. Retry (A) và ví dụ (C) không thể tạo ra dữ liệu không có trong nguồn, và một model mạnh hơn (D) cũng không thể. Schema phải hấp thụ thực tế.

**Q5.** Coordinator của bạn sinh bốn scanner repository chạy song song. Một cái bị timeout. Giá trị trả về nào từ scanner thất bại phục vụ hệ thống tốt nhất?

- A) Một danh sách phát hiện rỗng, để bước hợp nhất không bị gián đoạn bởi lỗi
- B) Một exception được ném ra dừng cả cuộc kiểm toán để ai đó điều tra
- C) Thông điệp "Scan failed" với kết quả null thay cho các phát hiện
- D) Một lỗi có cấu trúc: timeout, đã thử gì, các file đã xong, các lựa chọn retry

**Đáp án: D.** Kết quả một phần cộng ngữ cảnh (chẳng hạn 47 trong 120 file đã quét) cho phép đưa ra quyết định khôi phục có cơ sở. Phương án A là coi rỗng là thành công, C là lỗi không có ngữ cảnh, và B vứt bỏ ba lần quét thành công.

**Q6. (Chọn HAI)** Những vị trí đặt nào làm cho yêu cầu cả nhóm "luôn chạy test trước khi commit" thực sự ràng buộc với mọi người?

- A) `.claude/CLAUDE.md` của project được commit
- B) `~/.claude/CLAUDE.md` riêng của từng developer
- C) Một ghi chú về việc test trong README của repository
- D) Một few-shot example trong cấu hình cá nhân của từng developer
- E) Một hook `PreToolUse` trong settings project được commit, trên `git commit`

**Đáp án: A và E.** Vị trí cấp project, được quản lý phiên bản, đến được với cả nhóm (A), và hook biến nó thành sự thực thi thay vì hướng dẫn (E). Hook là cái mạnh hơn trong hai cái; dòng trong CLAUDE.md đứng một mình mang tính xác suất nhưng ít nhất có phạm vi đúng. Phương án B và D thuộc phạm vi cá nhân, còn C vô hình với Claude trong hầu hết workflow.

**Q7.** Một job tuân thủ hằng đêm tóm tắt 40.000 bản ghi hỗ trợ. Chi phí là mối quan tâm; không ai đọc kết quả trước buổi sáng. Cơ chế giao hàng nào?

- A) Batch API, với một `custom_id` cho mỗi bản ghi
- B) Real-time API với prompt caching trên các chỉ dẫn
- C) Real-time API với streaming, để xong sớm hơn qua đêm
- D) Một vòng lặp agentic xử lý lần lượt các bản ghi

**Đáp án: A.** Qua đêm, hàng loạt, không ai chờ: mức tiết kiệm 50% của Batch không có SLA khớp chính xác, và `custom_id` ánh xạ kết quả trở lại. Phương án B và C trả giá real-time cho độ trễ không ai dùng, và D thêm điều phối ở nơi không cần.

**Q8.** Sau 30 phút điều tra code dài, Claude bắt đầu chạy lại các tìm kiếm đã chạy và mô tả "các mẫu phổ biến trong những codebase như thế này" thay vì trích dẫn các file nó đã đọc. Chuyện gì đang xảy ra, và phản ứng đúng là gì?

- A) Model đang hallucinate, nên session cần chuyển sang model lớn hơn
- B) Context window quá nhỏ, nên cần nâng nó lên cho session này
- C) Suy giảm context: dùng scratchpad, nén lịch sử, và chuyển bớt việc đi
- D) Các tool bị cấu hình sai, nên cần đăng ký lại các tool tìm kiếm từ đầu

**Đáp án: C.** Các lời gọi tool lặp lại và ngôn ngữ về mẫu chung chung là các tín hiệu suy giảm có tên; lưu các phát hiện chính vào scratchpad và chuyển các subtask còn lại cho các subagent tập trung. Phương án B là cái bẫy context lớn hơn, còn A và D đọc sai các tín hiệu.

**Q9.** Hệ thống trích xuất của bạn báo cáo độ chính xác 97% tổng thể, nhưng một khách hàng phàn nàn rằng các đơn mua hàng theo một định dạng khu vực luôn bị sai. Quy trình QA cần gì?

- A) Một mục tiêu độ chính xác tổng thể cao hơn cho cả hệ thống, chẳng hạn 99% từ nay trở đi
- B) Một model thứ hai bỏ phiếu cho mọi lần trích xuất trước khi nó được chấp nhận
- C) Các mẫu ngẫu nhiên lớn hơn, để các lỗi khu vực xuất hiện thường xuyên hơn
- D) Lấy mẫu phân tầng theo loại tài liệu và theo trường, với ngưỡng cho từng tầng

**Đáp án: D.** Số liệu tổng hợp che giấu thất bại theo từng loại; chỉ phân tầng mới phơi bày nó. Phương án A và C vẫn đo cùng một giá trị trung bình bị che giấu, và B thêm chi phí mà không đổi thứ được đo.

**Q10.** Một agent reviewer nên đánh giá code mà một agent generator vừa tạo ra. Thiết lập nào cho review đáng tin cậy nhất?

- A) Một session mới chỉ thấy code, với các lượt xét từng file và một lượt xuyên file
- B) Generator tự review output của nó trong cùng session, vì nó có context
- C) Generator review trong cùng session, với prompt bảo nó hoàn toàn khách quan
- D) Một session độc lập nhận code và toàn bộ lập luận của generator

**Đáp án: A.** Tính độc lập đòi hỏi không kế thừa lập luận sinh code, và các lượt từng file cộng tích hợp bắt được cả vấn đề cục bộ lẫn hệ thống. Phương án B và C giữ nguyên sự thiên lệch, và D đưa nó trở lại qua bản ghi hội thoại.

**Q11.** Một nhóm tuân thủ yêu cầu Claude Code không bao giờ được thực thi một lệnh shell chứa `curl` nhắm vào các host production, với mọi developer, không có ngoại lệ. Cách triển khai nào đáp ứng yêu cầu?

- A) Một quy tắc trong CLAUDE.md của project được commit: "Never run curl against production hosts"
- B) Một hook `PostToolUse` báo cáo từng vi phạm lên kênh bảo mật sau đó
- C) Một hook `PreToolUse` trên Bash trong settings project được commit để chặn các vi phạm
- D) Một ghi chú trong `~/.claude/CLAUDE.md` riêng của từng developer, thiết lập lúc onboarding

**Đáp án: C.** "Không bao giờ, với mọi developer, không ngoại lệ" là sự thực thi, và chỉ một hook `PreToolUse` có khả năng chặn trong settings *project được commit* mới đáp ứng được: script của nó kiểm tra lệnh và thoát với exit 2 (hoặc trả về quyết định deny), một cách tất định và trước khi thực thi. Phương án A là hướng dẫn mang tính xác suất, B kích hoạt sau khi thiệt hại đã xảy ra, và D thuộc phạm vi cá nhân không đến được ai khác.

**Q12.** Một developer giữ các URL sandbox cá nhân và đường dẫn tới thông tin xác thực test trong CLAUDE.md đã commit của project "để Claude nhớ chúng", và đồng đội phàn nàn về sự nhiễu. Nội dung đó thuộc về đâu?

- A) Một CLAUDE.md trong thư mục con của project, gần code mà nó liên quan
- B) `CLAUDE.local.md` ở thư mục gốc project, được liệt kê trong `.gitignore`
- C) System prompt của mỗi session, gõ vào khi session bắt đầu
- D) Một `@import` từ CLAUDE.md được commit tới thư mục home của developer

**Đáp án: B.** Nội dung cá nhân, riêng cho project có chỗ riêng: `CLAUDE.local.md`, được nạp cùng file project và không đưa vào version control. Phương án A vẫn đến với cả nhóm, C không được lưu lại, và D commit một tham chiếu tới thư mục home của một người vào file dùng chung, làm hỏng với mọi người khác.

## Kế hoạch học 30 ngày

- **Ngày 1-7: nền tảng chính thức.** Kiểm tra xem nơi bạn làm việc có thuộc [Claude Partner Network](https://claude.com/partners) không (đăng ký cần email công ty của bạn), hoàn thành các khóa học architect của Partner Academy, đọc hướng dẫn thi chính thức, và đối chiếu kinh nghiệm của bạn với năm lĩnh vực.
- **Ngày 8-21: xây dựng.** Học qua [tài liệu Claude Developer Platform](https://platform.claude.com/docs) và [tài liệu Claude Code](https://code.claude.com/docs) với một project đang mở: một agent có tool và vòng lặp thật, một MCP server, một thiết lập Claude Code với phân cấp CLAUDE.md, một hook, một skill, và một lời gọi CI headless. Phần I của hướng dẫn này là tài liệu đọc đi kèm của bạn; kỳ thi thưởng cho những người đã tự mình gặp các chế độ lỗi này.
- **Ngày 22-30: hiệu chuẩn.** Làm các bài thi thử. Xem lại kết quả theo từng lĩnh vực, đọc lại các ghi chú Phần II tương ứng, và dành những ngày cuối cho hai lĩnh vực yếu nhất của bạn. Đêm trước ngày thi, hãy xem lại các bảng của Phần III.


## Danh sách kiểm tra trước kỳ thi

Bạn đã sẵn sàng khi mọi dòng đều đúng:

- [ ] Tôi có thể giải thích vòng lặp agentic và vì sao `stop_reason` (không bao giờ là phân tích văn xuôi hay giới hạn số vòng) điều khiển việc kết thúc
- [ ] Tôi biết các quy tắc hub-and-spoke: context cô lập, truyền dữ liệu tường minh, giao tiếp qua trung gian coordinator, lỗi được cô lập
- [ ] Tôi có thể chọn thực thi song song vs tuần tự vs kết hợp từ các phụ thuộc dữ liệu
- [ ] Tôi biết các trigger của escalation (mơ hồ, không thể đảo ngược, yêu cầu rõ ràng, không có tiến triển) và non-trigger (cảm xúc, độ tự tin tự báo cáo)
- [ ] Tôi biết description của tool định tuyến việc chọn, và 4-5 tool có phạm vi riêng là khoảng đáng tin cậy
- [ ] Tôi có thể nêu cả ba giá trị `tool_choice` và các trường hợp dùng của chúng
- [ ] Tôi có thể phân loại lỗi theo khả năng retry và thiết kế response lỗi một phần có cấu trúc
- [ ] Tôi biết phân cấp CLAUDE.md, cái gì được quản lý phiên bản, và cái bẫy cấu hình-nhóm
- [ ] Tôi biết `.mcp.json` vs `~/.claude.json` và việc mở rộng secret `${ENV_VAR}`
- [ ] Tôi có thể phân biệt MCP tools, resources và prompts
- [ ] Tôi biết các sự kiện hook và vì sao hook thắng CLAUDE.md khi cần đảm bảo
- [ ] Tôi biết `context: fork`, `allowed-tools`, và rule theo phạm vi đường dẫn
- [ ] Tôi biết các cờ headless: `-p`, `--output-format json`, `--tools` (giới hạn) và `--allowedTools` (phê duyệt trước)
- [ ] Tôi có thể viết lại hướng dẫn prompt mơ hồ thành tiêu chí tường minh, kiểm chứng được
- [ ] Tôi biết few-shot dạy định dạng và lập luận nhưng không thể ép thứ tự
- [ ] Tôi biết schema sửa lỗi cú pháp, review bắt lỗi ngữ nghĩa
- [ ] Tôi có thể thiết kế schema nullable/unclear/other và một prompt validation-retry
- [ ] Tôi biết retry sửa lỗi thực thi, không bao giờ sửa khoảng trống thông tin
- [ ] Tôi biết đầy đủ bảng Batch vs real-time và cả hai hướng của bẫy
- [ ] Tôi biết vì sao các phiên review độc lập thắng tự review
- [ ] Tôi có thể giải thích lost-in-the-middle và các cách giảm thiểu
- [ ] Tôi có thể phát hiện suy giảm context và khắc phục bằng scratchpad, compaction và chuyển việc
- [ ] Tôi có thể thiết kế khôi phục sau crash dựa trên manifest với các tool idempotent
- [ ] Tôi biết vì sao độ chính xác tổng hợp che giấu lỗi theo từng loại và lấy mẫu phân tầng sửa nó thế nào
- [ ] Tôi đã nắm chắc bảy anti-pattern và năm mô hình tư duy
- [ ] Tôi đã làm ít nhất hai bài thi thử đầy đủ có tính giờ và xem lại mọi câu sai

## Tài nguyên

**Chính thức (miễn phí):**
- [Claude Certified Architect - Foundations](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) trên Anthropic Partner Academy: hướng dẫn thi, các khóa học ôn tập và đăng ký
- [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) (API, agent, tool use, MCP) và [tài liệu Claude Code](https://code.claude.com/docs)
- Các khóa học của Anthropic Academy, ánh xạ tới các lĩnh vực của kỳ thi này:
  - [Claude Code 101](https://anthropic.skilljar.com/claude-code-101) và [Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action): lĩnh vực Claude Code chiếm 20%
  - [Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol) và [MCP: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics): lĩnh vực thiết kế tool và MCP chiếm 18%
  - [Introduction to subagents](https://anthropic.skilljar.com/introduction-to-subagents) và [Introduction to agent skills](https://anthropic.skilljar.com/introduction-to-agent-skills): điều phối và cấu hình Claude Code
  - [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api): nền tảng API mà mọi thứ khác xây dựng trên đó



---

*Không liên kết với Anthropic. Thông tin về kỳ thi phản ánh chương trình tính đến tháng 11/2026; Partner Academy là nguồn có thẩm quyền.*
