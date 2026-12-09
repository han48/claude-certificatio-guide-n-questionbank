# Claude Certified Developer - Professional (CCDV-P): Hướng dẫn ôn thi đầy đủ

Hướng dẫn chuẩn bị toàn diện cho kỳ thi developer cấp Professional của Anthropic. Phần I dạy nội dung theo chủ đề, mỗi chương ứng với một lĩnh vực thi. Phần II sắp xếp lại nội dung theo các kỹ năng chính thức để ôn tập. Phần III đề cập các đáp án bẫy, câu hỏi có lời giải và checklist cuối cùng.

Thông tin được kiểm tra vào tháng 11 năm 2026 dựa trên hướng dẫn thi chính thức (phiên bản 1.0, tháng 11 năm 2026), các trang chương trình của Anthropic, và tài liệu hiện hành của Claude API và Claude Code.

---

## Mục lục

- [Giới thiệu](#giới-thiệu)
- [Định dạng kỳ thi](#định-dạng-kỳ-thi)
- **Phần I: Nội dung**
  - [Chương 1: Kiến trúc agent nâng cao và điều phối](#chương-1-kiến-trúc-agent-nâng-cao-và-điều-phối)
  - [Chương 2: Tích hợp production, độ tin cậy và grounding](#chương-2-tích-hợp-production-độ-tin-cậy-và-grounding)
  - [Chương 3: Observability và giám sát production](#chương-3-observability-và-giám-sát-production)
  - [Chương 4: Debug nâng cao và ứng phó sự cố](#chương-4-debug-nâng-cao-và-ứng-phó-sự-cố)
  - [Chương 5: Evaluation engineering và đảm bảo chất lượng](#chương-5-evaluation-engineering-và-đảm-bảo-chất-lượng)
  - [Chương 6: Chi phí và độ trễ ở quy mô lớn](#chương-6-chi-phí-và-độ-trễ-ở-quy-mô-lớn)
  - [Chương 7: Runtime guardrail và bảo mật production](#chương-7-runtime-guardrail-và-bảo-mật-production)
  - [Chương 8: Vận hành đội agent cho phân phối phần mềm](#chương-8-vận-hành-đội-agent-cho-phân-phối-phần-mềm)
- **Phần II: Ghi chú các lĩnh vực thi**
  - [Cả tám lĩnh vực](#phần-ii-ghi-chú-các-lĩnh-vực-thi)
- **Phần III: Chuẩn bị cho kỳ thi**
  - [Các bậc chuẩn bị](#các-bậc-chuẩn-bị)
  - [Mười đáp án bẫy](#mười-đáp-án-bẫy)
  - [Chiến lược ngày thi](#chiến-lược-ngày-thi)
  - [Câu hỏi có lời giải](#câu-hỏi-có-lời-giải)
  - [Kế hoạch học 6 tuần](#kế-hoạch-học-6-tuần)
  - [Checklist trước kỳ thi](#checklist-trước-kỳ-thi)
  - [Tài nguyên](#tài-nguyên)

---

## Giới thiệu

CCDV-P (Claude Certified Developer - Professional) là chứng chỉ Claude mới nhất, chính thức ra mắt từ ngày 17 tháng 11 năm 2026. Chứng chỉ này xác nhận kỹ sư **vận hành** các hệ thống Claude trong production: giữ chúng đáng tin cậy khi chịu tải, đo đạc và giám sát chúng, chẩn đoán các lỗi chỉ lộ ra qua hàng nghìn trace, chặn phát hành bằng evaluation, kiểm soát chi phí và độ trễ trên toàn đội, làm cứng các agent dùng tool trước đầu vào đối nghịch, và ngày càng nhiều là vận hành đội agent lập trình thực hiện công việc kỹ thuật dưới sự giám sát.

Kỳ thi giả định bạn đã nắm mọi thứ [CCDV-F](../ccdv-f/guide-vi.md) bao phủ (Messages API, tool, Agent SDK, Claude Code) và hỏi điều gì xảy ra sau khi ra mắt. Hầu hết các câu hỏi đưa ra bằng chứng từ một hệ thống đang chạy (tỷ lệ các loại lỗi, số liệu sử dụng, một trace, tỷ lệ đồng thuận của judge, một phát hiện red-team) và hỏi điều gì giải thích nó và cách khắc phục. Các phương án sai thường là những việc chỉ giúp được một chút hoặc giúp về sau; phương án đúng xử lý nguyên nhân mà bằng chứng chỉ ra.

**Ai nên thi:** kỹ sư senior và staff, kỹ sư platform và kỹ sư độ tin cậy hệ thống (SRE) đang mở rộng thực hành sang hệ thống LLM, và solutions engineer chịu trách nhiệm về các ứng dụng Claude đang chạy thực tế. Hướng dẫn của Anthropic kỳ vọng bạn làm việc hằng ngày với các Claude API và SDK (Messages API, Agent SDK, Claude Managed Agents), Claude Code và MCP, hiểu cách các triển khai API first-party khác với triển khai trên nền tảng đám mây, và đã xây dựng và triển khai ít nhất một agent dùng tool trong production. CCDV-F được khuyến nghị làm bước chuẩn bị nhưng không phải điều kiện bắt buộc.

**Khác biệt so với [CCAR-P](../ccar-p/guide-vi.md):** kỳ thi dành cho architect hỏi nên chọn thiết kế nào và cam kết gì với các bên liên quan; kỳ thi dành cho developer hỏi cách vận hành, đo lường và sửa lỗi khi hệ thống đã chạy thực tế.

## Định dạng kỳ thi

| | |
|---|---|
| Số câu hỏi | 70: 60 câu tính điểm và 10 câu thử nghiệm không tính điểm mà bạn không thể phân biệt được |
| Thời lượng | 120 phút làm bài, khoảng 135 phút tại phòng thi |
| Dạng câu hỏi | Trắc nghiệm theo tình huống, gồm chọn một và chọn nhiều đáp án; mỗi câu nêu rõ số đáp án cần chọn, không có điểm từng phần |
| Điểm đạt | 720 trên thang điểm quy đổi 100-1000, báo cáo kèm tỷ lệ phần trăm đúng theo từng lĩnh vực |
| Hình thức thi | Pearson VUE, giám sát trực tuyến (OnVUE) hoặc tại trung tâm khảo thí |
| Giá | $175 mỗi lần thi |
| Đăng ký | Anthropic Partner Academy, dành cho người làm việc tại các tổ chức thuộc Claude Partner Network (đăng nhập bằng email công ty); bạn thanh toán tại trang thanh toán của Pearson |
| Ngôn ngữ | Tiếng Anh hoặc tiếng Nhật, chọn khi đặt lịch |
| Điều kiện tiên quyết | Không có; khuyến nghị có CCDV-F |
| Đổi lịch | Miễn phí đến 1 giờ trước lịch hẹn OnVUE, 48 giờ trước lịch hẹn tại trung tâm khảo thí |
| Thi lại | Trả đủ phí mỗi lần thi; phải chờ 14, 30 và 90 ngày sau lần trượt thứ nhất, thứ hai và thứ ba; tối đa 4 lần thi trong mọi khoảng 12 tháng |
| Thời hạn hiệu lực | 12 tháng; gia hạn miễn phí không cần giám sát trước khi hết hạn, phải thi lại đầy đủ có giám sát sau khi để hết hạn |
| Hạng đối tác | Được tính vào điều kiện xếp hạng của Claude Partner Network |

### Các lĩnh vực thi

Đánh số theo hướng dẫn chính thức:

| Lĩnh vực | Trọng số | Số câu tính điểm (~) | Trọng tâm |
|----------|----------|----------------------|-----------|
| 1. Advanced Agent Architecture and Orchestration | 17% | ~10 | Các mẫu multi-agent, durable execution, kiến trúc ở quy mô lớn, context và memory |
| 2. Production Integration, Reliability, and Knowledge Grounding | 20% | ~12 | Xử lý theo lớp lỗi, throughput và quota, MCP và quản lý thay đổi, retrieval ở quy mô lớn |
| 3. Observability and Production Monitoring | 12% | ~7 | Telemetry, SLI và SLO, phát hiện drift, phân tích trace ở quy mô lớn |
| 4. Advanced Debugging and Incident Response | 10% | ~6 | Chẩn đoán lỗi phức tạp, ứng phó sự cố, vòng lặp học hỏi |
| 5. Evaluation Engineering and Quality Assurance | 12% | ~7 | Hệ thống eval offline và cổng chặn, kỹ thuật judge, chất lượng online |
| 6. Cost and Latency Optimization at Scale | 8% | ~5 | Kiến trúc chi phí toàn đội, routing, chẩn đoán caching, kỹ thuật độ trễ |
| 7. Runtime Guardrails and Production Security | 11% | ~7 | Guardrail nhiều lớp, phòng thủ mối đe dọa và red-teaming, danh tính và kiểm toán |
| 8. Agent Fleet Operations for Software Delivery | 10% | ~6 | Agent lập trình song song, review code bằng AI, chạy không giám sát, cấu hình toàn tổ chức |

---

# Phần I: Nội dung

## Chương 1: Kiến trúc agent nâng cao và điều phối

### 1.1 Điều phối multi-agent trong production

| Mẫu | Cách hoạt động | Cần lưu ý |
|-----|----------------|-----------|
| Supervisor / worker | Một orchestrator lập kế hoạch, giao các tác vụ con và tổng hợp kết quả | Context của supervisor bị lấp đầy bởi output thô của worker; hãy trả về bản tóm tắt gọn |
| Parallel dispatch | Các tác vụ con độc lập chạy đồng thời trong các context cô lập | Phụ thuộc ngầm giữa các tác vụ "độc lập"; kết quả mâu thuẫn mà không có quy tắc gộp |
| Delegation với cô lập context | Subagent chỉ nhận những gì tác vụ của nó cần và trả về một kết quả | Chia sẻ quá nhiều context (tốn chi phí, rò rỉ) hoặc quá ít (subagent phải đoán) |
| Approval flow | Một bước tạm dừng chờ con người trước khi thực hiện hành động có hệ quả lớn | Phê duyệt ở mọi bước (reviewer mệt mỏi) hoặc không có ở bước không thể đảo ngược |

Lỗi giữa các agent là phần hay được kiểm tra: một worker lỗi âm thầm và supervisor coi kết quả rỗng của nó là "không tìm thấy gì"; hai worker cùng sửa một tài nguyên; một orchestrator retry toàn bộ fan-out chỉ vì một worker bị timeout. Hãy thiết kế mỗi lần bàn giao với một hợp đồng tường minh: đầu vào là gì, trả về gì, và lỗi được báo cáo như thế nào.

### 1.2 Durable execution và state

Các agent chạy dài phải sống sót qua gián đoạn, khởi động lại, và **thay đổi phiên bản model** giữa chừng:

- **Session persistence:** cuộc hội thoại và state của agent nằm trong lưu trữ bền vững tồn tại lâu hơn bất kỳ process nào.
- **Checkpointing:** sau mỗi bước hoàn tất, ghi lại những gì đã làm và bước tiếp theo, để khi khởi động lại thì tiếp tục thay vì làm lại từ đầu.
- **Khả năng tiếp tục với các bước idempotent:** một bước được tiếp tục mà đã chạy rồi thì không được chạy side effect của nó hai lần.
- **Kiến trúc memory:** các sự kiện và quyết định cần giữ lâu dài được đưa vào một memory store mà agent đọc khi bắt đầu; transcript không phải là hệ thống memory.
- **Thay đổi phiên bản:** checkpoint nên có ý nghĩa với phiên bản model kế tiếp. Các artifact mờ, gắn với model (như thinking block, mà các model hiện tại gắn với model và cuộc hội thoại đã tạo ra chúng) không được mang sang; state và bản tóm tắt mà bạn ghi lại thì có.

### 1.3 Chọn kiến trúc ở quy mô lớn

Một hệ thống đang chạy tạo ra bằng chứng cho chính việc thiết kế lại nó. Chuyển **từ workflow sang agent** khi dữ liệu chất lượng cho thấy đường đi cố định không xử lý được sự đa dạng của đầu vào thực tế; chuyển **từ agent sang workflow** khi dữ liệu chi phí và độ tin cậy cho thấy nó luôn đi qua vài đường giống nhau, với giá của agent và độ biến thiên của agent. Các quyết định cấp đội bao gồm chuẩn hóa **agent harness** (vòng lặp tự viết, Agent SDK, hoặc Managed Agents), bất kỳ framework nào, và các mẫu tái sử dụng, để mỗi đội không phải tự giải quyết tracing, retry và phê duyệt theo cách khác nhau.

### 1.4 Kiến trúc context và memory

Với các agent sắp chạm giới hạn context hoặc trần chi phí:

| Kỹ thuật | Tác dụng | Phù hợp với |
|----------|----------|-------------|
| Context editing | Xóa các kết quả tool cũ (hoặc thinking block cũ) vượt ngưỡng | Vòng lặp nặng tool mà kết quả cũ chỉ là gánh nặng |
| Compaction | Tóm tắt lịch sử trước đó thành dạng ngắn hơn | Các cuộc hội thoại dài mà mạch quyết định quan trọng |
| Persistent memory | Agent ghi và đọc các ghi chú bền vững bên ngoài cửa sổ context | Kiến thức phải tồn tại lâu hơn một session |
| Mid-conversation system message | Thêm một chỉ dẫn của operator vào cuộc hội thoại (trên các model hỗ trợ) thay vì sửa system prompt đã được cache | Đổi chỉ dẫn giữa session mà không làm mất hiệu lực cache |
| Tool search với deferred loading | Giữ các danh mục tool lớn ngoài context cho đến khi một lần tìm kiếm tìm ra đúng tool | Hàng chục đến hàng trăm tool |
| Programmatic tool calling | Claude gọi tool từ code execution, nên kết quả trung gian không đi qua context | Nhiều lệnh gọi mà model không cần đọc output trung gian |

Cái bẫy là dùng cửa sổ context lớn hơn để giải quyết vấn đề context: nó chỉ dời vách đá đi chỗ khác thay vì quản lý thứ đang lấp đầy context.

## Chương 2: Tích hợp production, độ tin cậy và grounding

### 2.1 Kỹ thuật độ tin cậy: rẽ nhánh theo lớp lỗi

Một client production phải phân biệt được các lớp lỗi, vì mỗi lớp cần cách xử lý khác nhau:

| Tín hiệu | Lớp | Cách xử lý |
|----------|-----|------------|
| 429 `rate_limit_error` | Dung lượng | Back off theo `retry-after`, xếp hàng, loại bỏ tải ưu tiên thấp |
| 500 `api_error`, 529 `overloaded_error` | Lỗi dịch vụ tạm thời | Retry với exponential backoff và jitter, có giới hạn; circuit-break khi lỗi kéo dài |
| 400 `invalid_request_error` | Lỗi của bạn | Sửa request; không bao giờ retry nguyên trạng |
| `stop_reason: "refusal"` (HTTP 200) | Từ chối vì an toàn | Một đường xử lý an toàn: diễn đạt lại, định tuyến, hoặc model dự phòng đã được tài liệu hóa; không bao giờ retry mù quáng |
| `stop_reason: "max_tokens"` | Ngân sách output | Tăng ngân sách hoặc cho tiếp tục; retry sẽ lặp lại việc bị cắt cụt |
| `stop_reason: "model_context_window_exceeded"`, hoặc 400 "prompt is too long" | Context | Cắt bớt, compact, hoặc tách đầu vào |

Một đường retry duy nhất không phân biệt cho tất cả các lớp này là nguyên nhân gốc kinh điển: nó nhân chi phí lên ở các lần từ chối và cắt cụt trong khi chẳng giúp gì cho chúng.

Xung quanh client:

- **Circuit breaker** ngừng gọi một dependency đang lỗi trong một khoảng thời gian nguội, để model hoặc region suy giảm không làm timeout chồng chất.
- **Graceful degradation** giữ cho sản phẩm vẫn hữu ích khi model không còn như vậy: một câu trả lời đã cache, một đường đi đơn giản hơn, một lời "vui lòng thử lại sau" trung thực.
- **Fallback** giữa các model, region hoặc nền tảng giữ cho lưu lượng tiếp tục chạy, nhưng phải tôn trọng **feature parity**: một nền tảng hoặc model dự phòng có thể không hỗ trợ tính năng mà request chính dùng (một loại tool, một bản beta, một tham số), vì vậy hãy kiểm thử đường fallback với cùng các request đó.

Các SDK chính thức đã tự retry lỗi kết nối, 429 và 5xx với exponential backoff (mặc định hai lần, có thể cấu hình); lớp của bạn quyết định chính sách ở phía trên. Hãy log header `request-id` của mọi response: đó là cách bộ phận hỗ trợ của Anthropic tìm ra một request.

### 2.2 Quy mô và throughput

Rate limit được đo bằng **request mỗi phút**, **input token mỗi phút** và **output token mỗi phút**. Trên hầu hết các model, giới hạn input token chỉ tính input chưa cache: cache read không tính, cache write có tính. Vì vậy caching làm tăng throughput hiệu dụng bên cạnh việc cắt giảm chi phí. Hãy xác định **ràng buộc then chốt** trước khi hành động:

| Bằng chứng | Ràng buộc then chốt | Đòn bẩy |
|------------|---------------------|---------|
| 429 với lượng token thấp | Tốc độ request | Gom batch request, ít lệnh gọi hơn nhưng lớn hơn |
| 429 ở giới hạn input token với các prefix lớn lặp lại | Input token | Caching, cắt bớt context |
| Công việc hàng loạt không ai chờ đang tranh chấp với lưu lượng trực tiếp | Sai làn | Chuyển sang Message Batches API (giảm 50%, bất đồng bộ) |
| Đợt tăng đột biến của một tenant làm cạn quota của mọi người | Cô lập | Quota theo tenant, hàng đợi và workspace |

Các mẫu production: **xếp hàng với backpressure** (nhận việc theo tốc độ bạn phục vụ được, báo "chậm lại" ngược lên phía trên thay vì lỗi ngẫu nhiên), **workspace riêng** cho mỗi môi trường hoặc sản phẩm để giới hạn và trần chi tiêu áp dụng cho từng cái, và **lập kế hoạch dung lượng** từ số token đo được cho mỗi tác vụ nhân với khối lượng dự báo.

### 2.3 MCP production và quản lý thay đổi

- **Remote MCP server** cần xác thực thực sự (OAuth hoặc scoped token), versioning cho tool và schema (đổi tên một field là breaking change với mọi client), và giám sát như bất kỳ dịch vụ production nào.
- **Gateway và routing** tập trung hóa xác thực, logging, quota và chính sách cho lưu lượng model và MCP, đồng thời giữ **configuration parity** giữa các nền tảng (cùng cài đặt model, tool và giới hạn dù request đi đến đâu).
- **Migration phiên bản model** được kiểm thử với bộ regression để phát hiện thay đổi hành vi gây lỗi trước khi chuyển hẳn.
- **Cập nhật prompt** được versioning và phát hành như code: **progressive rollout** (trước hết một phần nhỏ lưu lượng, theo dõi chất lượng và chi phí) cùng đường **rollback** nhanh.

### 2.4 Retrieval và grounding ở quy mô lớn

| Lựa chọn | Ưu tiên khi |
|----------|-------------|
| Agentic search với tool | Câu hỏi mang tính khám phá, multi-hop; kho dữ liệu liên tục thay đổi; ưu tiên tính đúng hơn độ trễ |
| Pipeline RAG (chunk, embed, index, retrieve) | Kho dữ liệu lớn, câu hỏi dạng tra cứu, độ trễ chặt |
| Tìm kiếm lai keyword + semantic, sau đó re-ranking | Định danh chính xác lẫn với ngôn ngữ tự nhiên; nhiều kết quả gần giống |

Thực hành grounding: **trích dẫn nguồn** (tính năng citations của API hoặc các search-result content block trả về đoạn văn đứng sau mỗi khẳng định), **khai báo sự không chắc chắn** ("tài liệu không đề cập điều này" là một câu trả lời được phép), và đưa ra **tín hiệu độ tin cậy** cho các hệ thống phía sau (điểm retrieval, độ phủ citation) thay vì sự tự đánh giá của model.

Chẩn đoán lỗi chất lượng retrieval **theo từng giai đoạn**: query được xây dựng tốt chưa, retrieval có trả về đúng ứng viên không, re-ranking có giữ lại chúng không, generation có dùng chúng không? Câu trả lời sai dù đã retrieve đúng đoạn văn là lỗi generation hoặc grounding; câu trả lời sai khi không có đoạn đó là lỗi retrieval.

## Chương 3: Observability và giám sát production

### 3.1 Telemetry và instrumentation

Instrument đồng thời cho khả năng debug và quyền riêng tư:

- **Distributed trace** cho vòng lặp agent: một trace cho mỗi tác vụ, một span cho mỗi lệnh gọi model và mỗi lệnh gọi tool, với liên kết cha-con giữa các subagent. Các Claude SDK có thể phát OpenTelemetry span trong process của bạn, và API có thể gửi các span phía server của chính nó tới backend của bạn (cả hai đều ở dạng beta tại thời điểm viết), với một content mode quyết định prompt và response có được xuất ra hay không.
- **Metric token và chi phí** từ `usage` của mỗi response (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`), gắn tag model, tenant và feature, để chi phí theo tác vụ và theo tenant là một tổng mà bạn kiểm soát được.
- **Chẩn đoán cache:** cache hit rate (cache read trên tổng input); sụt giảm đột ngột sau một lần deploy thường nghĩa là prefix được cache đã thay đổi.
- **Truy vết grounding và suy luận:** mỗi câu trả lời dựa trên những đoạn văn và kết quả tool nào.
- **Structured log event** (stop reason, loại lỗi, request ID, độ trễ, số lần retry) thay vì văn bản tự do.
- **Ghi lại nội dung dưới ràng buộc quyền riêng tư:** mặc định chỉ ghi metadata, che hoặc lấy mẫu nội dung, giới hạn người được đọc, và tuân thủ cam kết zero-data-retention trong log của chính bạn cũng như ở nhà cung cấp.

Với báo cáo cấp tổ chức, Usage and Cost API báo cáo mức sử dụng và chi tiêu; Claude Code có thể xuất metric và event OpenTelemetry, mà tổ chức có thể bắt buộc thông qua managed settings.

### 3.2 SLI, SLO và cảnh báo

Dịch vụ LLM cần các chỉ số vượt ra ngoài uptime:

| SLI | Lý do |
|-----|-------|
| Tính sẵn sàng và tỷ lệ lỗi theo lớp | 429, 5xx và 400 có ý nghĩa khác nhau |
| Độ trễ: time to first token và tổng | Người dùng cảm nhận cái đầu; pipeline cảm nhận cái sau |
| Tỷ lệ từ chối và tỷ lệ cắt cụt | Tăng đột biến báo hiệu thay đổi prompt, model hoặc ngân sách |
| Điểm chất lượng từ online evaluation lấy mẫu | Tín hiệu duy nhất bắt được các câu trả lời sai mà tự tin |
| Chi phí theo tác vụ và theo tenant | Vòng lặp chạy mất kiểm soát và lạm dụng lộ ra ở đây đầu tiên |

Đặt SLO cho chúng, cảnh báo theo burn rate thay vì các đốm nhất thời, và theo dõi đặc biệt **drift sau khi cập nhật model**: một regression hành vi thường lộ ra dưới dạng thay đổi về độ dài, tỷ lệ từ chối, số lệnh gọi tool hoặc điểm chất lượng hơn là dưới dạng lỗi. Mức sử dụng bất thường (lượng token của một tenant tăng gấp mười) vừa là tín hiệu chi phí vừa là tín hiệu bảo mật.

### 3.3 Phân tích trace ở quy mô lớn

Với hàng nghìn trace mỗi phút, không ai đọc từng trace một:

- **Sampling:** giữ mọi lỗi và mọi trace chậm hoặc tốn kém (tail-based), cộng với một mẫu ngẫu nhiên của phần còn lại.
- **Aggregation:** nhóm theo phiên bản model, phiên bản prompt, tool, tenant và loại đầu vào.
- **Phân tích failure cohort:** tìm điểm chung của các trace lỗi (một định dạng tài liệu, một tool, một khung thời gian, một tenant) và định lượng nó giải thích được bao nhiêu phần của lỗi. Một vấn đề mang tính hệ thống vô hình trong từng trace riêng lẻ nhưng hiển nhiên trong cohort.

## Chương 4: Debug nâng cao và ứng phó sự cố

### 4.1 Chẩn đoán lỗi phức tạp

Cô lập nơi một lỗi bắt nguồn: **output của model**, **agent harness** (vòng lặp, hook, xử lý state của bạn), một **tool**, hay **dữ liệu** (nội dung được retrieve, đầu vào).

- **Lỗi multi-turn:** tìm lượt đầu tiên mà trace rẽ khỏi một lần chạy tốt; lỗi nhìn thấy được thường xuất hiện vài lượt sau đó.
- **Lỗi multi-agent:** kiểm tra từng lần bàn giao: worker lỗi, hay supervisor đọc sai kết quả của nó?
- **Lỗi không tất định:** tái hiện bằng nhiều lần chạy cùng một đầu vào trước khi kết luận bất cứ điều gì; một lỗi 1 trên 20 cần 20+ lần chạy mới thấy.
- **Từ chối** là một lớp lỗi riêng (`stop_reason: "refusal"`, kèm một category trong `stop_details`): tìm xem điều gì trong đầu vào kích hoạt chúng trước khi thay đổi bất cứ thứ gì khác.
- **Lỗi retrieval-grounding:** xem phần chẩn đoán theo giai đoạn ở mục 2.4 của Chương 2.
- **Một vòng lặp server-tool bị tạm dừng** (`stop_reason: "pause_turn"`) không phải là lỗi: gửi lại response nguyên trạng và lượt sẽ tiếp tục.

### 4.2 Ứng phó sự cố và vòng lặp học hỏi

Trong một sự cố ngừng dịch vụ hoặc regression chất lượng:

1. **Triage:** phạm vi (model, tenant, feature nào), mức độ nghiêm trọng, và thay đổi xảy ra trước đó.
2. **Giảm thiểu:** rollback phiên bản prompt hoặc model, chuyển sang fallback, tắt tính năng, hoặc loại bỏ bớt tải. Khôi phục dịch vụ trước khi tìm nguyên nhân gốc.
3. **Truyền thông:** thông báo trạng thái cho người dùng và các bên liên quan, với phạm vi trung thực.
4. **Học hỏi:** một postmortem không đổ lỗi với đầu ra cụ thể: **một eval case regression** cho lỗi đó, **độ phủ giám sát** có thể phát hiện nó sớm hơn, và các sửa chữa cho quy trình đã để nó được phát hành.

Một sự cố không trở thành eval case và monitor thì nhiều khả năng sẽ tái diễn mà không ai hay biết.

## Chương 5: Evaluation engineering và đảm bảo chất lượng

### 5.1 Hệ thống evaluation offline

- **Golden set** lấy từ lưu lượng thực, bao gồm các trường hợp hiếm và khó theo tỷ lệ đã biết.
- **Bộ regression** chạy với mỗi thay đổi prompt, model, tool hoặc agent.
- **Kiểm tra hành vi:** schema hợp lệ, gọi đúng tool, có citation, từ chối ở nơi được kỳ vọng.
- **Metric retrieval:** precision và recall của retrieval, và **groundedness** của các câu trả lời.
- **CI/CD gate** với **tiêu chí phát hành** tường minh: không slice nào được regress quá một ngưỡng, bất kể mức trung bình ra sao.
- **Tính hợp lệ của bộ test theo thời gian:** **contamination** (test case rò rỉ vào prompt hoặc ví dụ), **saturation** (mọi thứ đạt 100%, nên bộ test không còn phân biệt được), và **khoảng trống độ phủ** (tính năng và loại đầu vào mới chưa có case). Làm mới và mở rộng bộ test khi sản phẩm thay đổi.

### 5.2 Kỹ thuật LLM-as-judge

Judge là một dụng cụ đo; hãy hiệu chỉnh nó trước khi tin dùng:

- **Mức đồng thuận với nhãn của con người** trên một tập lấy mẫu, đo bằng thống kê độ tin cậy giữa các người chấm như Cohen's kappa, vốn hiệu chỉnh cho sự đồng thuận do ngẫu nhiên.
- **Thiết kế rubric:** tiêu chí cụ thể, thang điểm tường minh, một câu bằng chứng bắt buộc cho mỗi điểm, và một grader suy luận trước khi chấm điểm.
- **Thiên lệch và hiệu ứng vị trí:** trong so sánh theo cặp, hãy ngẫu nhiên hóa hoặc hoán đổi thứ tự và chỉ giữ các phán quyết nhất quán; kiểm soát độ dài dòng; ưu tiên judge từ model khác với model đang được chấm.
- **Judge drift qua các phiên bản:** hiệu chỉnh lại khi model judge thay đổi.
- **Quyền chặn phát hành (gating)** chỉ được trao khi mức đồng thuận chấp nhận được. Một gate do judge chưa hiệu chỉnh điều khiển sẽ cho qua tất cả hoặc không cái nào vì những lý do sai.

### 5.3 Đo chất lượng online

Bộ test offline bỏ sót những gì người dùng thật làm. Hãy đo trực tiếp: **lấy mẫu lưu lượng production** để chấm điểm, chạy **A/B test** với metric và cỡ mẫu xác định trước, và nối các **vòng phản hồi** (thumbs, chỉnh sửa, chuyển cấp) vào eval set. Chọn metric phù hợp với tác vụ: độ chính xác ở mức field cho extraction, điểm rubric cho generation, tỷ lệ hoàn thành tác vụ và số bước cho agent, groundedness cho các câu trả lời dựa trên retrieval.

## Chương 6: Chi phí và độ trễ ở quy mô lớn

### 6.1 Kiến trúc chi phí

- **Mô hình hóa chi phí và dự báo chúng** từ số token mỗi tác vụ nhân với khối lượng, chia theo route và tenant.
- **Routing và cascade:** model rẻ xử lý những gì nó làm được và chuyển cấp phần còn lại; định tuyến theo loại tác vụ, dựa trên đo lường. Trước khi xây một cascade, hãy đo phương án đơn giản hơn: một model mạnh hơn ở effort thấp có thể sánh được với model cũ hơn ở effort cao.
- **Chiến lược caching:** nội dung ổn định đặt trước, breakpoint theo nhịp thay đổi (tối đa 4 mỗi request), và chẩn đoán qua `cache_read_input_tokens` và hit rate. Cache write có giá 1.25x (5 phút) hoặc 2x (1 giờ) giá input; read có giá một phần mười hoặc thấp hơn. Cache bị giới hạn theo từng model, nên một cascade qua nhiều model sẽ mất khả năng tái sử dụng giữa chúng.
- **Batch so với realtime:** Message Batches API giảm một nửa giá của mọi thứ không ai chờ đợi.
- **Ngân sách theo tenant:** áp trần chi tiêu theo tenant hoặc workspace trong gateway của bạn, và giới hạn các lần chạy tự động bằng ngân sách token hoặc đô la.

### 6.2 Kỹ thuật độ trễ

Phân biệt **time to first token** (TTFT, điều người dùng đang chờ trong chat cảm nhận) với **tổng độ trễ** (điều pipeline chờ kết quả đầy đủ cảm nhận):

| Đòn bẩy | Cải thiện |
|---------|-----------|
| Streaming | Độ trễ cảm nhận (TTFT cho người dùng); tổng thời gian không đổi |
| Cache checkpoint trên các prefix ổn định dài | TTFT và chi phí |
| Thực thi tool song song | Tổng thời gian của các lượt nặng tool |
| Effort thấp hơn ở các route không cần suy luận sâu | Tổng thời gian và chi phí |
| Một tier nhanh hơn, hoặc fast mode nếu có | Tốc độ output, đánh đổi bằng chất lượng hoặc giá |

Đo hồ sơ độ trễ trước khi chọn: TTFT chậm trên prompt dài chỉ đến caching; tổng thời gian chậm với nhiều lệnh gọi tool tuần tự chỉ đến song song hóa.

## Chương 7: Runtime guardrail và bảo mật production

### 7.1 Hệ thống runtime guardrail

Phân lớp các biện pháp kiểm soát theo hồ sơ rủi ro của agent:

- **Lọc input và output**, và **che PII** trước khi nội dung đến model và log
- **Thực thi chính sách dựa trên hook** (hook của Claude Code và Agent SDK) và **ngăn chặn hành động phá hủy** được thực thi trong code
- **Sandboxing** cho agent quyền truy cập tool và web mà không phơi bày hệ thống production hay credential
- **Approval gate** cho các hành động không thể đảo ngược, với **thực thi tất định**: model không thể nói khéo để vượt qua chúng
- **Xử lý từ chối và fallback an toàn:** một lần từ chối được định tuyến đến một đường đã định nghĩa thay vì vòng lặp retry
- **Tinh chỉnh false-positive / false-negative:** một bộ lọc chặn công việc hợp lệ sẽ bị vượt qua; hãy đo cả hai loại lỗi trên lưu lượng thực và tinh chỉnh

Trong Claude Code, các permission rule được đánh giá theo thứ tự **deny, rồi ask, rồi allow**: một rule allow không thể tạo ngoại lệ khỏi một rule deny. Managed settings đứng trên cài đặt project và user, và các tổ chức có thể giới hạn tập trung những thứ như effort hay các MCP server được phép.

### 7.2 Phòng thủ mối đe dọa và kiểm thử đối nghịch

Tổ hợp rủi ro cao nhất đối với một agent dùng tool là **truy cập dữ liệu riêng tư + đầu vào không đáng tin + kênh giao tiếp ra bên ngoài**. Khi có đủ cả ba, các chỉ dẫn bị chèn vào có thể biến agent thành đường rò rỉ dữ liệu. Các mối đe dọa cần biết:

- **Prompt injection** qua ticket, email, trang web, tài liệu và kết quả tool
- **Tool và memory poisoning:** mô tả tool bị xâm phạm hoặc một memory được cài cắm để lái hành vi về sau
- **Đường rò rỉ dữ liệu (exfiltration):** email, web request, liên kết có dữ liệu trong URL, ghi file vào những nơi dùng chung
- **Tự chủ không an toàn:** các hành động có hệ quả lớn không có gate, với tốc độ máy móc

Phòng thủ nhiều lớp phá vỡ tổ hợp trên bằng các biện pháp **tất định**: giới hạn quyền truy cập dữ liệu theo tác vụ (tài khoản của chính ticket), allowlist người nhận và domain hoặc yêu cầu phê duyệt cho việc gửi ra ngoài, giữ nội dung không đáng tin trong kết quả tool ở vai trò dữ liệu, và kiểm tra cũng như ghim phiên bản các MCP server. Lời cảnh báo trong system prompt không phải là ranh giới có thể thực thi. Các bài tập **red-team** nhắm cụ thể vào các đường rủi ro cao và trở thành regression test. Các framework mà hướng dẫn nêu tên: **OWASP Top 10 for LLM Applications** và **NIST AI Risk Management Framework** cùng **Generative AI Profile** của nó.

### 7.3 Danh tính, secret và kiểm toán

- **Danh tính agent:** mỗi agent hoặc dịch vụ có danh tính và quyền riêng, tách biệt với những người dùng mà nó hành động thay, để hành động có thể quy trách nhiệm.
- **Workload identity federation** thay thế các API key tĩnh sống lâu: workload đổi danh tính nền tảng của chúng lấy credential ngắn hạn, nên không có key nào để bị lộ hay phải xoay vòng.
- **Quản lý secret:** các secret còn lại nằm trong secret manager, không bao giờ nằm trong prompt, code hay image.
- **Quyền tool theo nguyên tắc đặc quyền tối thiểu** cho từng agent và từng tác vụ.
- **Audit logging** các hành động liên quan đến bảo mật: lệnh gọi tool có side effect, phê duyệt, thay đổi quyền, ai đã hành động thay cho ai.

## Chương 8: Vận hành đội agent cho phân phối phần mềm

### 8.1 Agent lập trình song song

Với các tác vụ kỹ thuật lớn, hãy fan out: chia thành các đơn vị độc lập (theo module, theo service, theo test lỗi), chạy **các agent song song trên các git worktree cô lập** để chúng không đạp lên file của nhau, và lên kế hoạch **chiến lược merge và xử lý xung đột** từ đầu (các thay đổi nhỏ, tách rời được; một thứ tự merge; một integration agent hoặc một người giải quyết xung đột). Telemetry của đội agent làm lộ ra các kiểu lỗi ở cấp đội: nhiều agent cùng lỗi trên một test flaky, công việc trùng lặp trên các tác vụ chồng lấn, chi phí tập trung vào vài session chạy mất kiểm soát.

### 8.2 Xác minh và review code bằng AI

Khi việc sinh code vượt tốc độ review của con người, xác minh trở thành nút thắt:

1. Đưa AI code review vào ở **shadow mode**: nó để lại comment nhưng không chặn gì.
2. **Hiệu chỉnh** nó so với review của con người trên cùng các pull request: nó bắt được gì, bỏ sót gì, sai thường xuyên đến đâu?
3. Chỉ sau đó mới cho nó **chặn merge**, với những nhóm mà nó đã chứng tỏ đáng tin cậy.
4. Giữ **sự giám sát của con người** ở những nơi quan trọng: một người sở hữu và phê duyệt thay đổi; AI review nâng mức sàn lên, không thay thế trách nhiệm giải trình.

### 8.3 Chạy không giám sát và theo sự kiện

Agent chạy hướng tới một mục tiêu, theo lịch, hoặc để đáp ứng sự kiện (ví dụ **phản ứng đầu tiên với sự cố CI/CD**: một agent triage một pipeline lỗi và đề xuất cách sửa). Các lần chạy không giám sát cần:

- **Quyền tường minh:** một lần chạy bị treo đến khi CI timeout thường là đang chờ một permission prompt mà không ai trả lời được. Hãy đặt tường minh permission mode (ví dụ `dontAsk`, từ chối mọi thứ chưa được phê duyệt trước) và các tool được phép.
- **Ngân sách:** trần chi tiêu hoặc token cho mỗi lần chạy (`claude -p` chấp nhận ngân sách tối đa), để một vòng lặp không thể tạo ra hóa đơn khổng lồ qua đêm.
- **Checkpointing** để các lần chạy dài tiếp tục được, **thông báo** khi chúng xong hoặc lỗi, và **chuyển cấp** cho con người với mọi việc nằm ngoài thẩm quyền của chúng.
- **Cấu hình sạch:** các lần chạy theo script chỉ nên nạp cấu hình mà pipeline chủ định (`claude -p --bare` bỏ qua các hook, plugin, MCP server và file CLAUDE.md được phát hiện cục bộ).

### 8.4 Cấu hình coding agent toàn tổ chức

- **Managed settings và chính sách** (triển khai tập trung; người dùng không thể ghi đè): lệnh bị cấm, permission mặc định, trần effort, yêu cầu sandbox, telemetry.
- **MCP allowlist:** chỉ các server đã được phê duyệt mới kết nối được.
- **Telemetry** được bắt buộc cho mọi developer, để tổ chức thấy được mức sử dụng, chi phí và lỗi.
- **Gateway routing** lưu lượng model cho xác thực, logging và quota.
- **Quản trị việc chia sẻ:** một chuẩn về chất lượng và an toàn (review, test, người sở hữu, phiên bản) trước khi một prompt, Skill hoặc MCP server được chia sẻ giữa các đội, thường được phân phối dưới dạng plugin có phiên bản thông qua một marketplace nội bộ.

---

# Phần II: Ghi chú các lĩnh vực thi

## Lĩnh vực 1: Advanced Agent Architecture and Orchestration (17%)

**Kỹ năng được kiểm tra:** Multi-Agent Orchestration; Durable Execution and State Management; Architecture Selection at Scale; Context and Memory Architecture.

**Cần biết:** supervisor/worker, parallel dispatch, cô lập và approval flow cùng cách mỗi cái thất bại; persistence, checkpointing, tiếp tục idempotent, memory, và sống sót qua thay đổi model; bằng chứng để tiến hóa từ workflow sang agent hoặc ngược lại; sáu kỹ thuật context và memory.

**Cần làm được:** tìm ra lần bàn giao bị lỗi trong một trace multi-agent; làm cho agent chạy dài có thể khởi động lại; quyết định từ dữ liệu production có nên đổi mẫu hay không; chọn chính sách context cho agent gần chạm giới hạn.

**Anti-pattern:** output thô của worker làm ngập supervisor; khởi động lại làm lại các side effect; cửa sổ lớn hơn cho vấn đề context; sửa system prompt đã cache giữa session.

## Lĩnh vực 2: Production Integration, Reliability, and Knowledge Grounding (20%)

**Kỹ năng được kiểm tra:** Reliability Engineering for Claude Services; Scale and Throughput Management; Production MCP and Change Management; Retrieval and Knowledge Grounding at Scale.

**Cần biết:** bảng lớp lỗi; circuit breaker, degradation, fallback có feature parity; RPM, ITPM, OTPM và cách caching ảnh hưởng đến chúng; queueing, backpressure, batch, workspace; xác thực remote MCP, versioning schema, gateway, progressive rollout; agentic search so với RAG, tìm kiếm lai và re-ranking, citation và sự không chắc chắn, chẩn đoán từng giai đoạn.

**Cần làm được:** tách một đường retry thành xử lý theo từng lớp; gọi tên ràng buộc throughput then chốt; triển khai thay đổi prompt hoặc model một cách an toàn; xác định vị trí lỗi grounding theo giai đoạn.

**Anti-pattern:** retry các lần từ chối và cắt cụt; fallback không bao giờ được kiểm thử với request thật; tool schema không versioning; thêm nhiều chunk được retrieve cho vấn đề về precision.

## Lĩnh vực 3: Observability and Production Monitoring (12%)

**Kỹ năng được kiểm tra:** Telemetry and Instrumentation; Production Monitoring and Alerting; Trace Analysis at Scale.

**Cần biết:** trace với span cho mỗi lệnh gọi model và tool; các trường usage và cache hit rate; structured event với request ID; ghi nội dung có chú ý quyền riêng tư; SLI đặc thù cho LLM; cảnh báo theo burn rate; tín hiệu drift sau cập nhật model; tail-based sampling và failure cohort.

**Cần làm được:** instrument một vòng lặp agent từ đầu đến cuối trong giới hạn quyền riêng tư; định nghĩa SLI và SLO; phát hiện một regression hành vi không sinh ra lỗi nào; định lượng một vấn đề hệ thống từ các cohort trace.

**Anti-pattern:** mặc định log toàn bộ nội dung; giám sát chỉ dựa vào uptime; đọc từng trace riêng lẻ để tìm vấn đề hệ thống.

## Lĩnh vực 4: Advanced Debugging and Incident Response (10%)

**Kỹ năng được kiểm tra:** Complex Failure Diagnosis; Incident Response and Learning Loops.

**Cần biết:** bốn nguồn gốc (output của model, harness, tool, dữ liệu); chẩn đoán multi-turn, multi-agent và không tất định; xử lý refusal và pause_turn; triage, giảm thiểu, rollback, truyền thông; postmortem tạo ra eval case và monitor.

**Cần làm được:** cô lập nguồn gốc của một lỗi từ một trace; tái hiện một lỗi hiếm; khôi phục dịch vụ trước khi tìm nguyên nhân gốc; biến một sự cố thành độ phủ regression.

**Anti-pattern:** kết luận từ một lần chạy; coi pause_turn là lỗi; fix-forward trong lúc ngừng dịch vụ khi đã có rollback; postmortem không có eval hay monitor.

## Lĩnh vực 5: Evaluation Engineering and Quality Assurance (12%)

**Kỹ năng được kiểm tra:** Evaluation System Design; LLM-as-Judge Engineering; Online Quality Measurement.

**Cần biết:** golden set, bộ regression, kiểm tra hành vi, metric retrieval, CI gate và tiêu chí phát hành; contamination, saturation và khoảng trống độ phủ; hiệu chỉnh judge, độ tin cậy giữa các người chấm, thiên lệch vị trí và độ dài dòng, judge drift; lấy mẫu trực tiếp, A/B test, vòng phản hồi, metric theo loại tác vụ.

**Cần làm được:** thiết kế một release gate cho các thay đổi prompt, model và agent; giữ bộ test hợp lệ theo thời gian; hiệu chỉnh một judge và chưa trao quyền chặn cho đến khi nó đồng thuận với con người; đo chất lượng trên lưu lượng trực tiếp.

**Anti-pattern:** chặn phát hành dựa trên judge chưa hiệu chỉnh; bộ test bão hòa luôn đạt; mức trung bình che đi một slice đang lỗi.

## Lĩnh vực 6: Cost and Latency Optimization at Scale (8%)

**Kỹ năng được kiểm tra:** Cost Architecture at Scale; Latency Engineering.

**Cần biết:** mô hình hóa và dự báo chi phí; routing và cascade; chiến lược caching, giá và chẩn đoán; kinh tế của batch; ngân sách theo tenant; TTFT so với tổng độ trễ; streaming, tool song song, cache checkpoint, effort.

**Cần làm được:** tìm nơi chi tiêu tập trung và chọn đòn bẩy; áp ngân sách theo tenant; chọn đòn bẩy độ trễ khớp với hồ sơ đo được.

**Anti-pattern:** cascade trước khi đo một model đơn lẻ ở effort thấp hơn; streaming để sửa tổng độ trễ của pipeline; ngân sách không giới hạn cho các lần chạy tự động.

## Lĩnh vực 7: Runtime Guardrails and Production Security (11%)

**Kỹ năng được kiểm tra:** Runtime Guardrail Systems; Threat Defense and Adversarial Testing for Agentic Systems; Identity, Secrets, and Audit at Scale.

**Cần biết:** các lớp guardrail; deny-ask-allow và managed settings; tổ hợp rủi ro cao gồm dữ liệu riêng tư, đầu vào không đáng tin và giao tiếp ra bên ngoài; injection, poisoning, exfiltration, tự chủ không an toàn; red-teaming; OWASP Top 10 for LLM Applications và NIST AI RMF; danh tính agent, workload identity federation, audit logging.

**Cần làm được:** đóng một đường exfiltration bằng biện pháp tất định; tinh chỉnh false positive và false negative của một bộ lọc; thiết kế một bài tập red-team; thay key tĩnh bằng danh tính liên kết (federated identity).

**Anti-pattern:** coi lời cảnh báo trong prompt là ranh giới bảo mật; phát hiện (logging) ở nơi cần ngăn chặn; key tĩnh dùng chung; rule allow để thoát khỏi deny.

## Lĩnh vực 8: Agent Fleet Operations for Software Delivery (10%)

**Kỹ năng được kiểm tra:** Parallel Agent Orchestration for Engineering Work; Verification and AI Code Review Operations; Unattended and Event-Driven Agent Operations; Organization-Wide Coding Agent Configuration.

**Cần biết:** cô lập worktree và chiến lược merge; telemetry của đội agent; shadow mode, hiệu chỉnh, rồi mới chặn merge cho AI review; permission mode, ngân sách, checkpoint, thông báo và chuyển cấp cho các lần chạy không giám sát; managed settings, MCP allowlist, telemetry, gateway và quản trị việc chia sẻ.

**Cần làm được:** fan out một thay đổi lớn một cách an toàn; đưa AI review vào mà không mất quyền sở hữu của con người; làm cho một CI agent chạy không giám sát mà không bị treo hay tiêu quá tay; đặt chính sách toàn tổ chức.

**Anti-pattern:** các agent song song trong cùng một working tree; AI review chặn merge trước khi hiệu chỉnh; lần chạy không giám sát chờ prompt; chia sẻ Skill và MCP server chưa được review.

---

# Phần III: Chuẩn bị cho kỳ thi

## Các bậc chuẩn bị

Hai lớp, theo thứ tự. Bài thi thử của Anthropic đã bị ngừng khi các kỳ thi chuyển sang Pearson VUE; ba câu hỏi mẫu trong hướng dẫn thi chính thức là những gì còn lại.

| Bước | Tài nguyên | Chi phí |
|------|------------|---------|
| 1. Học từ vựng | Hướng dẫn thi chính thức và các khóa chuẩn bị Developer - Professional miễn phí trên Anthropic Academy; hướng dẫn CCDV-F như kiến thức mặc định phải có | Miễn phí |
| 2. Đi đến nguồn | [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) (lỗi, rate limit, caching, quản lý context, observability, bảo mật) và [tài liệu Claude Code](https://code.claude.com/docs) (settings, permissions, hooks, plugins, headless) | Miễn phí |
| 5. Vận hành một thứ gì đó | Chạy một agent dùng tool với tracing, telemetry chi phí, SLO, bộ eval làm cổng chặn, guardrail nhiều lớp và thực hành postmortem, như hướng dẫn chính thức khuyến nghị | Miễn phí |

## Mười đáp án bẫy

| Bẫy | Vì sao thất bại |
|-----|-----------------|
| Retry-everything | Từ chối, cắt cụt và 400 cần đường xử lý riêng; retry nhân chi phí của chúng lên |
| Bigger-window | Cửa sổ context lớn hơn chỉ dời vách đá; hãy quản lý thứ đang lấp đầy nó |
| Prompt-as-boundary | Lời cảnh báo trong system prompt không ngăn được exfiltration; biện pháp tất định thì có |
| Detect-instead-of-prevent | Log và cảnh báo không chặn được một hành động không thể đảo ngược |
| Uncalibrated-gate | Một judge bất đồng với con người không thể chặn phát hành |
| One-run-conclusion | Lỗi không tất định cần chạy lặp lại |
| Fix-forward-in-an-incident | Khôi phục dịch vụ trước; rollback trước nguyên nhân gốc |
| Untested-fallback | Một fallback thiếu tính năng mà request dùng sẽ lỗi đúng lúc bạn cần |
| Unattended-without-limits | Không có permission mode, ngân sách hay chuyển cấp nghĩa là bị treo và chi phí mất kiểm soát |
| Allow-overrides-deny | Deny thắng; managed settings đứng trên cài đặt project và user |

Với các câu chọn nhiều đáp án, hãy kiểm tra từng lựa chọn riêng lẻ: một cái bẫy trong số các lựa chọn của bạn làm mất cả câu.

## Chiến lược ngày thi

70 câu trong 120 phút là khoảng 1,7 phút mỗi câu, và mười câu là câu không tính điểm mà bạn không nhận ra được. Hầu hết đề bài đưa sẵn bằng chứng: hãy đọc nó trước và gọi tên những gì nó cho thấy (một lớp lỗi hỗn hợp, một thiên lệch vị trí, một biện pháp kiểm soát còn thiếu, một ràng buộc then chốt) trước khi đọc các phương án. Ưu tiên phương án xử lý nguyên nhân mà bằng chứng chỉ ra hơn các phương án chỉ giúp ích nói chung. Đọc xem câu hỏi yêu cầu chọn bao nhiêu đáp án, đánh dấu mọi câu quá ba phút, và chỉ đổi đáp án khi bạn tìm thấy một lỗi chắc chắn.

## Câu hỏi có lời giải

Mười hai câu hỏi mới theo phong cách của kỳ thi. (Được viết cho hướng dẫn này.)

**Q1.** Một dịch vụ xử lý tài liệu gửi mỗi request qua một wrapper retry duy nhất: mọi kết quả không thành công đều được retry tối đa năm lần với backoff. Sau một thay đổi prompt, chi phí tăng 40% mà số tài liệu hoàn thành không tăng. Log cho thấy hầu hết các lần retry xảy ra sau `stop_reason: "max_tokens"`. Nên thay đổi gì?

- A) Tăng giới hạn retry từ năm lên mười để nhiều tài liệu dài hơn cuối cùng cũng qua được
- B) Bỏ mọi retry khỏi wrapper để chi tiêu trùng lặp dừng ngay lập tức
- C) Cho các lần dừng do độ dài một đường riêng (ngân sách output lớn hơn hoặc tách đầu vào); giữ backoff cho 429 và 5xx
- D) Chuyển dịch vụ sang một model nhỏ hơn, rẻ hơn để mỗi lần retry tốn ít hơn hiện nay

**Đáp án: C.** Một lần dừng do độ dài sẽ lặp lại khi retry, nên mỗi lần retry lại trả tiền cho cùng một lần cắt cụt; nó cần thay đổi ngân sách hoặc đầu vào. Phương án A nhân lãng phí lên, B làm mất các lần retry vốn có ích với lỗi tạm thời, còn D đánh đổi chất lượng chỉ để làm một vòng lặp hỏng rẻ hơn.

**Q2.** Các lỗi rate-limit 429 của một trợ lý đa tenant tập trung vào lúc đồng bộ ban đêm của một khách hàng lớn, và các request tương tác của tenant khác cũng lỗi cùng lúc. Thiết kế nào khắc phục nguyên nhân?

- A) Chuyển đồng bộ ban đêm sang Message Batches API và cấp cho mỗi tenant quota và hàng đợi riêng
- B) Tăng số lần retry ở mọi client để các request tương tác trụ được qua đợt tăng đột biến ban đêm
- C) Yêu cầu khách hàng lớn lên lịch đồng bộ vào một khung giờ vắng hơn trong đêm
- D) Nâng cấp mọi tenant lên model nhanh hơn để request xong trước khi chạm giới hạn theo phút

**Đáp án: A.** Công việc hàng loạt không ai chờ thuộc về batch, và cô lập theo tenant ngăn đợt tăng đột biến của một tenant làm cạn các giới hạn dùng chung. Phương án B thêm tải trong đợt tăng đột biến, C chỉ dời vấn đề mà không ngăn được lần sau, còn D không đổi rate limit.

**Q3.** Một research agent chạy hàng giờ qua hàng trăm lệnh gọi tool. Về cuối mỗi lần chạy nó lặp lại các tìm kiếm đã làm và chi phí tăng vọt. Context chủ yếu là các kết quả tìm kiếm cũ. Chính sách nào phù hợp?

- A) Chuyển agent sang model có cửa sổ context lớn hơn để các kết quả cũ vẫn nhìn thấy được
- B) Khởi động lại agent từ đầu mỗi giờ để mỗi lần chạy bắt đầu với context trống
- C) Tăng mức effort để model suy luận kỹ hơn về những tìm kiếm nó đã chạy
- D) Xóa các kết quả tool cũ bằng context editing, và giữ các phát hiện trong persistent memory

**Đáp án: D.** Các kết quả tool cũ là gánh nặng, và các phát hiện thuộc về memory bền vững hơn là một transcript sắp bị cắt bớt. Phương án A dời vách đá, B vứt bỏ tiến độ, còn C không thể khôi phục context chưa từng được quản lý.

**Q4.** Sau một lần cập nhật phiên bản model, tỷ lệ lỗi và độ trễ không đổi, nhưng độ dài response trung bình giảm 30% và tỷ lệ câu trả lời trích dẫn nguồn giảm từ 92% xuống 71%. Không ai được cảnh báo. Giám sát nào đã bị thiếu?

- A) Kiểm tra uptime trên endpoint API từ nhiều region, cảnh báo kỹ sư trực trong vòng một phút
- B) Các tín hiệu drift hành vi như độ dài, tỷ lệ citation và chất lượng lấy mẫu, theo phiên bản model
- C) Ghi log lỗi chi tiết hơn, kèm toàn bộ request body ở mỗi lần lỗi
- D) Báo cáo chi phí hằng ngày theo feature, gửi cho đội sở hữu trợ lý

**Đáp án: B.** Regression này không sinh lỗi nào, nên chỉ các chỉ báo hành vi và chất lượng, được so sánh trước và sau khi đổi phiên bản, mới bắt được. Phương án A và C theo dõi những lỗi chưa từng xảy ra, còn D không đo chất lượng.

**Q5.** Một lỗi ảnh hưởng khoảng 3% cuộc hội thoại hỗ trợ: agent áp dụng sai chính sách hoàn tiền. Không trace đơn lẻ nào giải thích được. Bước tiếp theo hiệu quả nhất là gì?

- A) Đọc từng trace lỗi một cho đến khi đội nhận ra một quy luật
- B) Tăng mức logging trên mọi request để các lỗi tiếp theo mang nhiều chi tiết hơn
- C) Nhóm các trace lỗi theo region, phiên bản tài liệu, đường đi của tool và model, so với các trace đạt
- D) Rollback ngay thay đổi prompt gần nhất, vì đó là nguyên nhân có khả năng nhất của các lỗi

**Đáp án: C.** Một vấn đề hệ thống ở mức 3% hiện ra trong cohort chứ không nằm trong trace đơn lẻ nào. Phương án A không mở rộng được, B thêm khối lượng mà không phân tích, còn D hành động dựa trên một phỏng đoán mà dữ liệu có thể xác nhận hoặc loại trừ.

**Q6.** Một regression chất lượng ập vào trợ lý hướng tới khách hàng 20 phút sau một lần phát hành prompt. Các trace gợi ý prompt mới là nguyên nhân, nhưng nguyên nhân chính xác chưa rõ. Việc gì đến trước?

- A) Rollback về phiên bản prompt trước, xác nhận đã phục hồi, và báo cho người dùng biết chuyện gì đã xảy ra
- B) Debug trực tiếp prompt mới trên production cho đến khi tìm ra nguyên nhân chính xác của regression
- C) Chờ đủ một ngày lưu lượng để đo regression một cách tin cậy
- D) Chuyển mọi request sang model fallback cho đến khi đội xem xét xong

**Đáp án: A.** Khôi phục dịch vụ trước khi đã có rollback; sau đó tìm nguyên nhân gốc và thêm lỗi đó như một eval case regression. Phương án B kéo dài sự cố, C để người dùng ở lại phiên bản đã biết là xấu, còn D thay đổi một biến không liên quan.

**Q7.** Bộ eval của một đội đã đạt mọi lần phát hành suốt bốn tháng với điểm 99-100%. Người dùng báo các loại lỗi mới ở những tính năng vừa ra mắt. Bộ test có vấn đề gì?

- A) Không có gì sai: bốn tháng điểm gần tuyệt đối cho thấy chất lượng cao
- B) Ngưỡng đạt đặt quá cao, nên các regression nhỏ bị che đi do làm tròn
- C) Model judge quá mạnh, nên chấm output rộng rãi hơn người review
- D) Nó đã bão hòa và thiếu case cho các tính năng mới, nên không còn đo được chất lượng

**Đáp án: D.** Một bộ test luôn đạt và thiếu case cho tính năng mới chỉ đo quá khứ; hãy làm mới nó với các case khó hơn và các case lấy từ lưu lượng mới. Phương án A tin một dụng cụ hỏng, B hiểu sai tác dụng của ngưỡng, còn C đổ lỗi cho người chấm trong khi vấn đề nằm ở các case.

**Q8. (Chọn HAI)** Người dùng của một sản phẩm chat phải chờ 9 giây mới thấy văn bản, trong khi một pipeline phía sau dùng cùng model phải cắt giảm tổng thời gian xử lý. Hai thay đổi nào giải quyết đúng từng nhu cầu?

- A) Streaming response trong pipeline nữa, để nó xong mỗi tài liệu sớm hơn
- B) Streaming response trong sản phẩm chat để người dùng thấy văn bản sớm hơn
- C) Tăng effort trong sản phẩm chat để câu trả lời xứng đáng với thời gian chờ
- D) Chạy song song các lệnh gọi tool độc lập của pipeline thay vì từng cái một
- E) Chuyển sản phẩm chat sang Message Batches API để giảm chi phí

**Đáp án: B và D.** Streaming sửa độ trễ cảm nhận (time to first token) cho người dùng đang chờ; thực thi tool song song cắt tổng thời gian cho pipeline. Phương án A nhầm time to first token với tổng thời gian, C làm chat chậm thêm, còn E đặt một người dùng đang chờ vào một làn bất đồng bộ.

**Q9.** Một agent nội bộ đọc email nhà cung cấp gửi đến, có thể truy vấn cơ sở dữ liệu tài chính, và có thể gửi email. Biện pháp nào ngăn trực tiếp nhất việc một email bị chèn lệnh khiến nó gửi hóa đơn cho kẻ tấn công?

- A) Một rule trong system prompt bảo agent không bao giờ làm theo bất kỳ chỉ dẫn nào nó thấy trong email
- B) Một log mọi email agent gửi, do đội tài chính xem lại mỗi sáng
- C) Allowlist người nhận hoặc phê duyệt trên tool email, và quyền truy cập cơ sở dữ liệu giới hạn theo nhà cung cấp này
- D) Mức effort thấp hơn, để agent ít có khả năng thực hiện các chỉ dẫn nhiều bước được nhúng

**Đáp án: C.** Agent kết hợp dữ liệu riêng tư, đầu vào không đáng tin và giao tiếp ra bên ngoài; các giới hạn tất định trên kênh gửi và phạm vi dữ liệu phá vỡ tổ hợp đó. Phương án A không thể thực thi, B phát hiện sau khi thiệt hại đã xảy ra, còn D không loại bỏ khả năng.

**Q10.** Các CI agent của một công ty xác thực với Claude API bằng một API key tĩnh duy nhất lưu trong secrets của pipeline, dùng chung cho mọi repository. Thay đổi nào cải thiện danh tính và kiểm toán nhiều nhất?

- A) Xoay vòng key dùng chung mỗi tuần và thông báo từng key mới cho chủ sở hữu repository
- B) Dùng workload identity federation, để mỗi pipeline nhận credential ngắn hạn của riêng nó
- C) Commit key vào mỗi repository ở dạng mã hóa, để mỗi đội giữ một bản của riêng mình
- D) Cấp cho mỗi developer một key cá nhân và cho các job CI chạy bằng key của người commit

**Đáp án: B.** Danh tính liên kết loại bỏ secret tĩnh và làm cho hành động của mỗi workload có thể quy trách nhiệm trong audit log. Phương án A rút ngắn cửa sổ phơi nhiễm nhưng vẫn giữ một danh tính dùng chung, C vẫn phát tán một secret, còn D gắn các job tự động với cá nhân.

**Q11.** Một đội platform muốn có AI code review trên mọi pull request, vì reviewer là con người không theo kịp các thay đổi do agent viết. Cách triển khai đúng là gì?

- A) Cho AI review chặn merge ngay từ ngày đầu, vì agent viết phần lớn các thay đổi
- B) Thay thế hoàn toàn review của con người, vì dù sao code được review cũng do AI viết
- C) Chỉ chạy AI review trên các pull request do con người viết, và merge thay đổi của agent sau khi test đạt
- D) Bắt đầu ở shadow mode, so sánh với review của con người, rồi chỉ chặn ở những nơi nó chứng tỏ đáng tin cậy

**Đáp án: D.** AI review giành được quyền chặn thông qua hiệu chỉnh so với review của con người trên cùng các pull request, và một người vẫn sở hữu việc phê duyệt. Phương án A chặn trước khi ai biết tỷ lệ lỗi của nó, B xóa bỏ quyền sở hữu, còn C bỏ qua các thay đổi cần xác minh nhất.

**Q12.** Một job Claude Code không giám sát chạy hằng đêm trong CI đôi khi chạy đến hết timeout 6 giờ của pipeline mà không xong, và một lần tạo ra hóa đơn ngoài dự kiến. Cấu hình nào giải quyết cả hai vấn đề?

- A) Một permission mode và danh sách tool tường minh, một ngân sách chi tiêu, và thông báo khi nó kết thúc
- B) Timeout pipeline dài hơn, để job có đủ thời gian hoàn thành công việc
- C) Chế độ `bypassPermissions` trên CI runner, để không lệnh gọi tool nào phải chờ phê duyệt
- D) Một developer trực để theo dõi job mỗi đêm và dừng nó thủ công khi nó chạy quá lâu

**Đáp án: A.** Các lần treo trong chạy không giám sát thường đến từ permission prompt mà không ai trả lời, và ngân sách giới hạn chi phí mất kiểm soát. Phương án B chỉ làm lần treo dài hơn, C loại bỏ mọi kiểm tra an toàn trên một máy có quyền truy cập code, còn D đi ngược mục đích của một lần chạy không giám sát.

## Kế hoạch học 6 tuần

- **Tuần 1: đánh giá nền tảng.** Đọc hướng dẫn thi chính thức và các khóa chuẩn bị Developer - Professional miễn phí. Đọc lại [hướng dẫn CCDV-F](../ccdv-f/guide-vi.md) như kiến thức mặc định phải có và đối chiếu bản thân với 25 kỹ năng.
- **Tuần 2-3: độ tin cậy, observability và evaluation.** Xây dựng xử lý lỗi theo lớp và fallback cho một agent bạn đang chạy; thêm trace, metric usage và cache hit rate; định nghĩa ba SLI cùng SLO; xây dựng một bộ regression và hiệu chỉnh một LLM judge so với nhãn của con người.
- **Tuần 4: bảo mật và chi phí.** Red-team agent của bạn với tổ hợp dữ liệu riêng tư + đầu vào không đáng tin + giao tiếp ra bên ngoài và đóng những gì bạn tìm thấy bằng các biện pháp tất định; mô hình hóa chi phí mỗi tác vụ của nó và thử các thay đổi về caching, routing và effort.
- **Tuần 5: đội agent.** Chạy các Claude Code agent song song trên worktree, cấu hình một job CI không giám sát với permission mode và ngân sách, và viết managed settings cho một tổ chức giả định.
- **Tuần 6: hiệu chỉnh.** Làm các bài thi thử và xem lại từng câu sai theo lĩnh vực. Đêm trước kỳ thi: Phần III ở đây.


## Checklist trước kỳ thi

- [ ] Tôi có thể tìm ra lần bàn giao bị lỗi trong một trace multi-agent và thiết kế hợp đồng bàn giao
- [ ] Tôi có thể làm cho một agent chạy dài checkpoint và tiếp tục mà không lặp lại side effect
- [ ] Tôi có thể dùng dữ liệu production để quyết định giữa mẫu workflow và agent
- [ ] Tôi có thể chọn context editing, compaction, memory, mid-conversation system message, tool search hoặc programmatic tool calling
- [ ] Tôi xử lý 429, 5xx, 400, refusal, max_tokens và các lần dừng do context trên các đường riêng biệt
- [ ] Tôi có thể thêm circuit breaker, degradation và fallback tôn trọng feature parity
- [ ] Tôi có thể gọi tên ràng buộc throughput then chốt và dùng batch, hàng đợi, quota và workspace
- [ ] Tôi có thể triển khai dần các thay đổi prompt, model và MCP với rollback
- [ ] Tôi có thể chọn agentic search hoặc RAG và chẩn đoán lỗi grounding theo giai đoạn
- [ ] Tôi có thể instrument một vòng lặp agent với trace, metric usage và cache hit rate trong giới hạn quyền riêng tư
- [ ] Tôi có thể định nghĩa SLI và SLO đặc thù cho LLM và phát hiện drift sau cập nhật model
- [ ] Tôi có thể tìm ra vấn đề hệ thống thông qua sampling và failure cohort
- [ ] Tôi có thể cô lập một lỗi về output của model, harness, tool hoặc dữ liệu, và tái hiện các lỗi không tất định
- [ ] Tôi khôi phục dịch vụ trước khi tìm nguyên nhân gốc và biến sự cố thành eval case và monitor
- [ ] Tôi có thể thiết kế release gate và giữ cho bộ test không bị contamination, saturation và khoảng trống độ phủ
- [ ] Tôi có thể hiệu chỉnh một judge, đo độ tin cậy giữa các người chấm và kiểm soát thiên lệch vị trí
- [ ] Tôi có thể đo chất lượng trên lưu lượng trực tiếp bằng metric phù hợp với tác vụ
- [ ] Tôi có thể mô hình hóa chi phí toàn đội và chọn routing, caching, batching, effort và ngân sách theo tenant
- [ ] Tôi phân biệt được time to first token với tổng độ trễ và chọn đòn bẩy tương ứng
- [ ] Tôi có thể phân lớp guardrail và tinh chỉnh false positive và false negative của chúng
- [ ] Tôi có thể phá vỡ tổ hợp dữ liệu riêng tư + đầu vào không đáng tin + giao tiếp ra bên ngoài bằng biện pháp tất định
- [ ] Tôi có thể thay key tĩnh bằng workload identity federation và kiểm toán hành động của agent
- [ ] Tôi có thể chạy các agent lập trình song song trên worktree với một chiến lược merge
- [ ] Tôi có thể đưa AI code review vào thông qua shadow mode và hiệu chỉnh
- [ ] Tôi có thể cấu hình các lần chạy không giám sát với permission, ngân sách, checkpoint và chuyển cấp
- [ ] Tôi có thể đặt managed settings toàn tổ chức, MCP allowlist, telemetry và quản trị việc chia sẻ
- [ ] Tôi thuộc nằm lòng mười cái bẫy và áp dụng chúng cho từng phương án ở các câu chọn nhiều đáp án
- [ ] Tôi đã làm ít nhất hai đề thi thử đủ độ dài có bấm giờ và xem lại mọi câu sai

## Tài nguyên

**Chính thức (miễn phí):**
- [Claude Certified Developer - Professional](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification) trên Anthropic Partner Academy: hướng dẫn thi, các khóa chuẩn bị miễn phí và đăng ký
- [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) và [tài liệu Claude Code](https://code.claude.com/docs)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) và [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), cả hai đều được nêu tên trong hướng dẫn chính thức



---

*Không liên kết với Anthropic. Chi tiết kỳ thi phản ánh chương trình tính đến tháng 11 năm 2026; Partner Academy là nguồn có thẩm quyền.*