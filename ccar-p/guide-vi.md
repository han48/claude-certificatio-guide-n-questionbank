# Claude Certified Architect - Professional (CCAR-P): Hướng dẫn ôn thi đầy đủ

Hướng dẫn chuẩn bị toàn diện cho kỳ thi architect cấp Professional của Anthropic. Phần I dạy kiến thức theo chủ đề. Phần II sắp xếp lại kiến thức theo domain của kỳ thi và các kỹ năng chính thức để ôn tập. Phần III đề cập các đáp án bẫy, câu hỏi mẫu có lời giải và danh sách kiểm tra cuối cùng.

Các thông tin đã được kiểm chứng vào tháng 11/2026 dựa trên hướng dẫn thi chính thức (phiên bản 1.1, có hiệu lực từ ngày 7 tháng 12 năm 2026), các trang chương trình của Anthropic, và tài liệu Claude API cùng Claude Code hiện hành.

> **Hướng dẫn này áp dụng cho phiên bản nào.** CCAR-P thay đổi vào ngày 7 tháng 12 năm 2026: 70 câu hỏi thay vì 63, trọng số domain mới, và các kỹ năng được viết lại ở mọi domain. Bảy domain vẫn giữ nguyên tên. Hướng dẫn này bám theo blueprint mới. Thi vào hoặc trước ngày 6 tháng 12? Hãy đọc [Thi CCAR-P trước ngày 7 tháng 12](#thi-ccar-p-trước-ngày-7-tháng-12) trước.

---

## Mục lục

- [Giới thiệu](#giới-thiệu)
- [Định dạng bài thi](#định-dạng-bài-thi)
- [Thi CCAR-P trước ngày 7 tháng 12](#thi-ccar-p-trước-ngày-7-tháng-12)
- **Phần I: Kiến thức**
  - [Chương 1: Các mẫu kiến trúc và thiết kế giải pháp](#chương-1-các-mẫu-kiến-trúc-và-thiết-kế-giải-pháp)
  - [Chương 2: Model, prompting và context engineering](#chương-2-model-prompting-và-context-engineering)
  - [Chương 3: Các cơ chế tích hợp](#chương-3-các-cơ-chế-tích-hợp)
  - [Chương 4: Kiến trúc và chất lượng retrieval](#chương-4-kiến-trúc-và-chất-lượng-retrieval)
  - [Chương 5: Đánh giá, kiểm thử và tối ưu hóa](#chương-5-đánh-giá-kiểm-thử-và-tối-ưu-hóa)
  - [Chương 6: Quản trị, an toàn và tuân thủ](#chương-6-quản-trị-an-toàn-và-tuân-thủ)
  - [Chương 7: Các bên liên quan và vòng đời giải pháp](#chương-7-các-bên-liên-quan-và-vòng-đời-giải-pháp)
  - [Chương 8: Trao quyền cho đội ngũ](#chương-8-trao-quyền-cho-đội-ngũ)
- **Phần II: Ghi chú theo domain của kỳ thi**
  - [Cả bảy domain](#phần-ii-ghi-chú-theo-domain-của-kỳ-thi)
- **Phần III: Chuẩn bị cho kỳ thi**
  - [Bậc thang chuẩn bị](#bậc-thang-chuẩn-bị)
  - [Mười hai đáp án bẫy](#mười-hai-đáp-án-bẫy)
  - [Chiến lược cho ngày thi](#chiến-lược-cho-ngày-thi)
  - [Câu hỏi mẫu có lời giải](#câu-hỏi-mẫu-có-lời-giải)
  - [Kế hoạch học 6 tuần](#kế-hoạch-học-6-tuần)
  - [Danh sách kiểm tra trước kỳ thi](#danh-sách-kiểm-tra-trước-kỳ-thi)
  - [Tài nguyên](#tài-nguyên)

---

## Giới thiệu

CCAR-P (Claude Certified Architect - Professional) là cấp cao nhất của lộ trình architect. Chứng chỉ này xác nhận người chịu trách nhiệm cho một giải pháp Claude trong toàn bộ vòng đời của nó: biến một yêu cầu kinh doanh mơ hồ thành kiến trúc, chọn nơi chạy và cách kết nối, thiết kế evaluation và governance ngay từ ngày đầu, chỉ cam kết những gì một hệ thống xác suất có thể đáp ứng, và trao quyền cho các đội xây dựng và vận hành kết quả đó.

Bài thi đọc như một dự án doanh nghiệp thực tế. Nếu tầng Foundations ([CCA-F](../cca-f/guide-vi.md)) hỏi liệu bạn có thể xây dựng một hệ thống đúng cách hay không, thì tầng Professional hỏi liệu bạn có thể làm chủ giải pháp hay không. Hầu hết các câu hỏi nêu ra một ràng buộc quyết định (nghĩa vụ lưu trú dữ liệu, ngưỡng độ trễ tối đa, yêu cầu kiểm toán, ngân sách) và hỏi phương án nào thỏa mãn ràng buộc đó cùng cái giá phải đánh đổi. Các phương án sai thường đúng trong một ngữ cảnh khác; kỹ năng cần có là nhận ra ràng buộc nào quyết định. Bài thi anh em của nó là [CCDV-P](../ccdv-p/guide-vi.md), bài thi Professional dành cho các kỹ sư vận hành hệ thống Claude trong production.

**Ai nên thi:** các solution architect có từ 3 năm kinh nghiệm trở lên về kiến trúc hệ thống hoặc platform engineering và từ 6 tháng trở lên triển khai các giải pháp Claude hoặc LLM trong production. Không có điều kiện tiên quyết chính thức; nên thi CCA-F trước để nắm từ vựng nhưng không bắt buộc, và chứng chỉ Foundations không được quy đổi thành Professional.

## Định dạng bài thi

| | |
|---|---|
| Số câu hỏi | 70: 60 câu tính điểm và 10 câu thử nghiệm không tính điểm mà bạn không thể phân biệt |
| Thời lượng | 120 phút làm bài, khoảng 135 phút tại phòng thi |
| Kiểu câu hỏi | Dựa trên tình huống; mỗi câu nêu rõ cần chọn bao nhiêu đáp án. **Không có điểm một phần**: mọi lựa chọn đã chọn đều phải bảo vệ được |
| Điểm đạt | 720 trên thang điểm quy đổi 100-1000, kèm tỷ lệ phần trăm đúng theo từng domain trong báo cáo |
| Hình thức | Pearson VUE, giám sát trực tuyến (OnVUE) hoặc tại trung tâm khảo thí |
| Giá | $175 mỗi lần thi |
| Đăng ký | Anthropic Partner Academy, dành cho người làm việc tại các tổ chức thuộc Claude Partner Network (đăng nhập bằng email công ty); bạn thanh toán tại trang thanh toán của Pearson |
| Ngôn ngữ | Tiếng Anh hoặc tiếng Nhật, chọn khi đặt lịch |
| Đổi lịch | Miễn phí trước giờ hẹn OnVUE tối thiểu 1 giờ, hoặc trước giờ hẹn tại trung tâm khảo thí tối thiểu 48 giờ |
| Thi lại | Trả đủ phí cho mỗi lần thi; phải chờ 14, 30 và 90 ngày sau lần trượt thứ nhất, thứ hai và thứ ba; tối đa 4 lần thi trong bất kỳ khoảng 12 tháng nào |
| Hiệu lực | 12 tháng; gia hạn miễn phí không giám sát trước khi hết hạn, phải thi lại đầy đủ có giám sát sau khi đã hết hạn |

### Các domain của kỳ thi

| Domain | Trọng số | Số câu tính điểm (~) | Trọng tâm chính |
|--------|--------|-------------------|------------|
| 1. Solution Design and Architecture | 18% | ~11 | Phân công, chọn mẫu kiến trúc, phân rã, giá trị, deployment surface và runtime |
| 2. Claude Models, Prompting, and Context Engineering | 13% | ~8 | Các tier, chẩn đoán prompt, kỹ thuật, kinh tế token, caching, effort và vòng đời context |
| 3. Integration | 21% | ~13 | Least privilege, xác thực, ràng buộc quyết định, giám sát, retrieval, cơ chế kết nối, độ tin cậy |
| 4. Evaluation, Testing, and Optimization | 17% | ~10 | Khoảng trống phạm vi phủ, eval xuất phát từ kinh doanh, thiên lệch của judge, thí nghiệm, nguyên nhân gốc, chi phí, migration |
| 5. Governance, Safety, and Risk Management | 16% | ~10 | Vị trí đặt guardrail, bề mặt injection, xếp hạng rủi ro, cổng HITL, kiểm soát tuân thủ, thiên kiến |
| 6. Stakeholder Communication and Lifecycle Management | 7% | ~4 | Các cam kết không thể thực hiện, ADR, tính đầy đủ của bàn giao |
| 7. Developer Productivity and Operational Enablement | 8% | ~5 | Đóng gói workflow, cấu hình Agent SDK và Claude Code, trách nhiệm đối với code do AI tạo |

## Thi CCAR-P trước ngày 7 tháng 12

Các kỳ thi đến hết ngày 6 tháng 12 năm 2026 theo hướng dẫn cũ: **63 câu hỏi, tất cả đều tính điểm**, trong 120 phút, qua cùng bảy domain nhưng với trọng số khác.

| Domain | Đến ngày 6 tháng 12 | Từ ngày 7 tháng 12 |
|---|---|---|
| Solution Design and Architecture | 17% | 18% |
| Claude Models, Prompting, and Context Engineering | 13% | 13% |
| Integration | 19% | 21% |
| Evaluation, Testing, and Optimization | 16% | 17% |
| Governance, Safety, and Risk Management | 14% | 16% |
| Stakeholder Communication and Lifecycle Management | 14% | 7% |
| Developer Productivity and Operational Enablement | 7% | 8% |

Ở kỳ thi cũ, hãy dành cho phần công việc với các bên liên quan thời gian gấp đôi mức mà trọng số trong hướng dẫn này gợi ý: các đầu ra của giai đoạn discovery, các giai đoạn vòng đời, SLA kèm error budget, và ADR (tất cả nằm ở Chương 7). Các kỹ năng mới trong hướng dẫn này (deployment surface và runtime, idempotency, thiết kế thí nghiệm, model migration, đóng gói plugin) xuất hiện hiếm khi hoặc hoàn toàn không xuất hiện ở phiên bản cũ.

---

# Phần I: Kiến thức

## Chương 1: Các mẫu kiến trúc và thiết kế giải pháp

### 1.1 Phân công giữa Claude và con người

Trước khi chọn bất kỳ mẫu kiến trúc nào, hãy quyết định ai làm gì. Giao từng bước của quy trình kinh doanh cho **Claude**, cho **một người**, hoặc cho **cả hai cùng làm** (Claude soạn thảo, con người quyết định), và biện minh cho từng phân công dựa trên ba tiêu chí:

- **Khả năng đảo ngược:** một sai sót có thể được khắc phục với chi phí thấp không?
- **Mức độ rủi ro:** sai sót gây thiệt hại gì, và cho ai?
- **Trách nhiệm giải trình:** có cần một người được nêu tên phải chịu trách nhiệm về kết quả không (cơ quan quản lý, hợp đồng, quyết định về nhân sự)?

Các bước có thể đảo ngược và rủi ro thấp giao cho Claude; các bước không thể đảo ngược hoặc cần trách nhiệm giải trình vẫn do con người đảm nhận hoặc được đặt một cổng kiểm soát (Chương 6.4). Đáp án mà bài thi ưu ái hầu như không bao giờ là "Claude làm tất cả" hay "Claude không làm gì cả".

### 1.2 Các mẫu kiến trúc

| Mẫu | Là gì | Chọn khi |
|---------|-----------|--------------|
| Augmented LLM | Một lần gọi model duy nhất được bổ sung retrieval, tool hoặc memory | Một lần gọi có phạm vi rõ ràng giải quyết được tác vụ; chi phí và độ trễ thấp nhất |
| Workflow | Nhiều lần gọi model theo một trình tự cố định do developer định nghĩa | Các bước được biết trước và tính dự đoán được hoặc khả năng kiểm toán là quan trọng |
| Agentic | Model chạy một vòng lặp mở, tự chọn tool và các bước | Không thể liệt kê trước đường đi; cần khám phá |
| Skills-based | Các quy trình đóng gói (Skills) mà model nạp khi tác vụ phù hợp, đặt trên một trong các mẫu ở trên | Cùng một bí quyết cần được dùng lại giữa các đội và các surface, được quản trị và đánh phiên bản ở một nơi |

Nguyên tắc chủ đạo: **bắt đầu với mẫu đơn giản nhất đáp ứng được yêu cầu.** Khi một lần gọi augmented đã thỏa mãn tình huống, cả đáp án workflow lẫn agentic đều sai. Yêu cầu về tính dự đoán được hoặc kiểm toán dẫn đến workflow; khám phá mở dẫn đến agent, chấp nhận chi phí và độ biến động độ trễ của nó. Yêu cầu tái sử dụng và quản trị dẫn đến Skills. Mẫu bạn chọn cũng vạch ra **ranh giới phân công**: workflow giữ các quyết định về trình tự trong code của bạn; agent giao chúng cho model.

Một kiến trúc hoàn chỉnh có bốn phần: **đầu vào, xử lý, đầu ra, và một vòng phản hồi** (eval, tín hiệu người dùng, giám sát được đưa ngược vào thiết kế). Các câu hỏi **đánh giá đầu-cuối** hỏi thành phần nào hỏng trước dưới một mức tải hoặc điều kiện tin cậy đã nêu: chỉ mục retrieval dùng chung duy nhất khi lưu lượng tăng 10 lần, tool có quyền ghi khi đầu vào trở nên không đáng tin, session store khi các session trở nên dài. Hãy tìm mắt xích yếu nhất so với yêu cầu đã nêu (khả năng mở rộng, khả năng bảo trì, kiểm soát truy cập), chứ không phải thành phần ấn tượng nhất.

### 1.3 Phân rã orchestrator và subagent

- Chỉ dùng multi-agent khi việc phân rã là thực sự: các subtask độc lập có thể chạy song song mới đáng để dùng orchestrator với các worker. Một tác vụ hẹp, đơn domain thuộc về một agent.
- Phân rã **theo năng lực** (nghiên cứu, phân tích, viết) hoặc **theo domain dữ liệu** (theo khu vực, theo dòng sản phẩm).
- Bàn giao tuần tự khi đầu ra nối chuỗi; fan-out song song khi các subtask độc lập, được gộp lại ở bước tổng hợp.
- Đánh giá một cách phân rã được đề xuất dựa trên **khả năng quan sát và phục hồi lỗi**: bạn có thấy được subagent nào thất bại không, và có thể thử lại một subtask mà không chạy lại phần còn lại không? Việc phân rã thất bại ở **ranh giới tác vụ** (trách nhiệm chồng chéo hoặc thiếu), **luồng điều khiển** (không ai sở hữu việc retry hoặc timeout), và **tổng hợp kết quả** (orchestrator gộp các báo cáo mâu thuẫn mà không có quy tắc).

### 1.4 Quyết định dựa trên giá trị

Neo mọi đáp án kiến trúc vào giá trị mà tình huống nêu: **hiệu suất** (thông lượng, tỷ lệ tự động hóa), **chuyển đổi** (năng lực mới mà doanh nghiệp chưa có), **năng suất** (thời gian tiết kiệm trên mỗi người), **chi phí giải pháp** (chi phí trên mỗi giao dịch), và **SLA hiệu năng** (độ trễ, tính sẵn sàng, ngưỡng độ chính xác tối thiểu). Khi hai đáp án đều hợp lệ về mặt kỹ thuật, đáp án tối đa hóa kết quả đã nêu trong giới hạn chi phí hoặc SLA đã nêu sẽ thắng. Khi có nhiều đề xuất tính năng cạnh tranh, hãy xếp hạng chúng theo giá trị kinh doanh đo lường được, không theo hứng thú kỹ thuật.

### 1.5 Deployment surface và agent runtime

Nơi model chạy là một quyết định kiến trúc có hệ quả.

| Surface | Điểm mạnh | Đánh đổi phải chấp nhận |
|---------|----------|---------------------|
| Anthropic API (first party) | Model và tính năng mới có đầu tiên | Dữ liệu được xử lý bên ngoài tài khoản cloud của bạn |
| Amazon Bedrock, Google Vertex AI, Microsoft Foundry | Nằm trong ranh giới cloud, thanh toán, IAM và các chứng nhận tuân thủ sẵn có của bạn | Tính năng có thể đến muộn hơn hoặc không có; một số runtime không được cung cấp ở đó |

| Agent runtime | Ai sở hữu vòng lặp và trạng thái session | Phù hợp với |
|---------------|-------------------------------------|------|
| Vòng lặp Messages API (code của bạn) | Bạn | Toàn quyền kiểm soát, mọi surface |
| Agent SDK tự host hoặc Claude Code headless | Bạn, trên hạ tầng của bạn | Một agent harness mạnh bên trong ranh giới của bạn |
| Claude Managed Agents | Anthropic host vòng lặp và một sandbox riêng cho mỗi session | Tốc độ, không phải sở hữu trạng thái session; có trên nền tảng của Anthropic chứ không phải mọi cloud surface |

Các quy tắc mà bài thi hay dựa vào:

- **Nghĩa vụ lưu trú dữ liệu là ràng buộc bắt buộc.** Nếu đầu vào của model phải nằm trong ranh giới cloud, thì cloud surface thắng, và bạn chấp nhận việc tính năng đến chậm hơn, đồng thời tự sở hữu agent runtime và trạng thái session.
- **Zero data retention (ZDR) quy định dữ liệu được giữ trong bao lâu, không phải nơi nó được xử lý.** Riêng ZDR không bao giờ thỏa mãn nghĩa vụ lưu trú dữ liệu.
- **Lựa chọn surface ràng buộc lựa chọn runtime.** Một đáp án khẳng định mọi yêu cầu đều được đáp ứng mà không có đánh đổi nào thường là sai.

## Chương 2: Model, prompting và context engineering

### 2.1 Các tier của model

| Tier | Tối ưu cho | Chọn khi |
|------|--------------|--------------|
| Lớp Opus | Suy luận khó nhất, công việc agentic tầm xa | Thất bại tốn kém và khối lượng thấp |
| Lớp Sonnet | Cân bằng giữa năng lực, chi phí và độ trễ | Mặc định cho production với hầu hết khối lượng công việc doanh nghiệp |
| Lớp Haiku | Chi phí và độ trễ thấp nhất | Các tác vụ khối lượng lớn, phạm vi rõ ràng: phân loại, định tuyến, trích xuất |

Hãy chọn tier thỏa mãn **mọi** ràng buộc quyết định (độ trễ, chi phí, chất lượng), và sẵn sàng giải thích vì sao từng tier bị loại đều không đạt: quá chậm so với SLA, quá đắt ở khối lượng đó, hoặc dưới ngưỡng chất lượng tối thiểu. Mặc định chọn tier cân bằng và chuyển đổi dựa trên bằng chứng; ở quy mô lớn, **định tuyến tốt hơn một model duy nhất**:

```python
def answer(query: str) -> str:
    triage = client.messages.create(
        model="claude-haiku-5-5", max_tokens=16,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": f"Reply SIMPLE or COMPLEX only:\n{query}"}],
    )
    label = next(b.text for b in triage.content if b.type == "text").strip()

    model = "claude-haiku-5-5" if label == "SIMPLE" else "claude-sonnet-5-5"
    response = client.messages.create(model=model, max_tokens=4000,
                                      messages=[{"role": "user", "content": query}])
    return next(b.text for b in response.content if b.type == "text")
```

### 2.2 Chẩn đoán và sửa đổi system prompt

Đầu ra suy giảm hoặc không nhất quán thường bắt nguồn từ **đặc tả thiếu sót**: prompt chưa bao giờ nói điều gì thuộc phạm vi, dùng định dạng nào, hay phải làm gì trong trường hợp khó. Một system prompt tốt sắp xếp theo thứ tự vai trò, các tiêu chí rõ ràng **có thể kiểm thử**, các phát biểu về ranh giới, và định dạng đầu ra. Hãy sửa theo hướng chính xác hơn, nhưng đừng **ràng buộc quá mức**: các quy tắc cứng nhắc đến mức triệt tiêu biến thể hợp lệ (một cấu trúc khác nhưng hợp lệ, một câu hỏi làm rõ cần thiết) cũng là một lỗi. "Gắn cờ SQL injection và authentication bypass" là có thể kiểm thử; "hãy cẩn thận" thì không.

### 2.3 Chọn kỹ thuật prompting

| Kỹ thuật | Dùng cho | Chi phí |
|-----------|-----------|------|
| Zero-shot | Các tác vụ đơn giản, không mơ hồ | Thấp nhất |
| Few-shot (2-4 ví dụ) | Dạy định dạng và phán đoán ở các trường hợp biên; bao gồm một ví dụ từ chối đúng | Nhiều token đầu vào hơn |
| Suy luận qua prompt ("think step by step") | Suy luận hiển thị trên các model không có thinking gốc, hoặc khi bạn cần phần suy luận trong đầu ra | Token đầu ra |
| Thinking gốc (adaptive) với effort | Các bài toán nhiều bước trên model hiện tại; model tự quyết định nghĩ bao nhiêu, effort đặt mức trần | Token thinking; tinh chỉnh effort theo từng route |
| Structured output | Đầu ra mà hệ thống khác phân tích | Thiết kế schema từ trước |

Hãy chọn kỹ thuật xử lý được **lỗi quan sát thấy** với chi phí token thấp nhất: lỗi định dạng cần structured output, không phải thêm suy luận; lỗi suy luận cần thinking, không phải thêm ví dụ.

### 2.4 Kinh tế token và caching

Phân tích những gì lấp đầy context so với ngân sách token và khối lượng lời gọi: system prompt lặp lại, định nghĩa tool được nạp ở mỗi lời gọi, tài liệu gửi lại mỗi lượt, đầu ra tool phình to. Hãy giảm những gì không mang thông tin liên quan đến tác vụ, và cache những gì buộc phải gửi lại.

Prompt caching lưu dạng đã xử lý của một prefix ổn định để các lời gọi lặp lại bỏ qua việc xử lý lại nó. Việc đọc cache được tính bằng một phần mười giá đầu vào cơ bản hoặc thấp hơn, tùy model; việc ghi tốn 1,25 lần với cache 5 phút mặc định và 2 lần với cache 1 giờ.

- **Đây là so khớp prefix.** Bất kỳ thay đổi một byte nào cũng làm mất hiệu lực mọi thứ phía sau nó. Thứ tự render là tools, rồi system, rồi messages.
- **Breakpoint theo nhịp thay đổi.** Một breakpoint sau nội dung không bao giờ đổi (tool, chính sách), một breakpoint khác sau nội dung đổi vài lần mỗi ngày (tài liệu theo từng khách hàng), và nội dung theo từng request đặt cuối cùng. Một breakpoint đặt sau câu hỏi theo từng request khiến mọi prefix đều là duy nhất.
- **Rolling breakpoint** di chuyển cùng cuộc hội thoại đang dài ra để mỗi lượt đọc lịch sử từ cache.
- **Đóng gói theo module hoặc theo Skill** giữ các chỉ dẫn tái sử dụng trong các đơn vị ổn định, có phiên bản, thay vì các biến thể copy-paste chỉ khác nhau một từ và không bao giờ dùng chung một mục cache.
- **Các yếu tố phá cache kinh điển:** timestamp hoặc user ID ở đầu prefix, định nghĩa tool bị sắp xếp lại giữa các lời gọi, thứ tự tài liệu bị xáo trộn.
- **Không đáng làm** với các lời gọi thưa (mục cache hết hạn trước) hoặc các prefix ngắn hơn độ dài tối thiểu có thể cache.

```python
system=[
    {"type": "text", "text": POLICIES + OUTPUT_FORMAT,      # never changes
     "cache_control": {"type": "ephemeral"}},                # breakpoint 1: tools + policies
    {"type": "text", "text": customer_contract,             # changes per customer
     "cache_control": {"type": "ephemeral"}},                # breakpoint 2
],
messages=[{"role": "user", "content": per_request}]          # volatile, after both breakpoints
```

### 2.5 Reasoning effort và vòng đời context

Với các agent chạy lâu, hãy phân bổ suy luận ở nơi nó đáng giá: effort cao hơn cho bước lập kế hoạch và các bước phán đoán khó, effort thấp hơn cho các subagent thường lệ và các lượt khối lượng lớn. Sau đó chọn cách context tồn tại qua một session dài:

| Kỹ thuật | Làm gì | Phù hợp với |
|-----------|-------------|------|
| Context editing | Xóa các kết quả tool cũ (hoặc thinking) khỏi lịch sử | Các vòng lặp nặng về tool, nơi kết quả cũ chỉ là gánh nặng |
| Memory tool | Agent ghi các ghi chú bền vững vào một kho mà nó đọc lại sau | Kiến thức phải sống lâu hơn một session |
| Compaction | Tóm tắt lịch sử trước đó thành dạng ngắn hơn | Các cuộc hội thoại dài mà mạch quyết định là quan trọng |

Sự chú ý cũng tập trung ở hai đầu của cửa sổ: các chỉ dẫn quan trọng và dữ kiện then chốt đặt ở đầu hoặc cuối.

## Chương 3: Các cơ chế tích hợp

Domain nặng nhất (21%). Hãy chuẩn bị cho khoảng một chục câu hỏi.

### 3.1 Chọn cơ chế kết nối

| Cơ chế | Là gì | Chọn khi |
|-----------|-----------|--------------|
| MCP | Giao thức mở cung cấp tool, resource và prompt cho mọi client tuân thủ | Một năng lực phải được tái sử dụng qua nhiều client và surface |
| Direct API / CLI | Tích hợp trực tiếp với dịch vụ | Một ứng dụng, độ trễ thấp, toàn quyền kiểm soát, không cần tái sử dụng |
| Agent-to-agent hand-off | Ủy quyền giữa các hệ thống tự chủ có tool và khả năng suy luận riêng | Các domain trách nhiệm riêng biệt phải vận hành, mở rộng và gặp lỗi một cách độc lập |

Cân nhắc **độ trễ** (mỗi hop thêm thời gian; gọi trực tiếp là nhanh nhất), **bảo mật** (ai xác thực với cái gì), và **tính có trạng thái** (phía bên kia có giữ trạng thái qua các lời gọi không?). "Nhiều đội và client cần cùng một tool" nghĩa là MCP; một việc đơn lẻ bên trong một sản phẩm thì dùng trực tiếp, và bọc nó trong một lớp giao thức chỉ thêm công bảo trì mà không có lợi ích.

### 3.2 Cấu hình tool theo least privilege

Capability bloat là khi một agent mang nhiều tool và quyền hơn mức tác vụ của nó cần. Các dấu hiệu: số lượng tool vượt xa tác vụ, mô tả chồng chéo, quyền ghi rộng được cấp "phòng khi cần", và các tool không bao giờ xuất hiện trong log lời gọi nhưng vẫn được gửi trong mọi request. Với mỗi kết nối tool, hãy quyết định: **loại bỏ** nó, **thu hẹp phạm vi** (chỉ đọc, một resource, một tenant), hoặc **thay bằng một mẫu truy cập tiết kiệm context**, chẳng hạn một tool tìm kiếm thay cho bốn mươi tool endpoint, hoặc thực thi code trên một API thay vì một tool cho mỗi thao tác. Các agent quá khổ được tách thành các subagent có phạm vi hẹp.

### 3.3 Progressive discovery so với context nguyên khối

Progressive discovery nạp định nghĩa tool, Skills, schema và dữ liệu tham chiếu theo yêu cầu khi agent thu hẹp dần vấn đề (tool search với deferred loading, Skills mà toàn văn chỉ được nạp khi dùng). Nạp nguyên khối thì nạp trước mọi thứ vào mỗi request. **Progressive discovery thắng khi bộ tool hoặc kho tài liệu lớn**: chi phí token thấp hơn, sự chú ý tốt hơn, độ chính xác chọn tool cao hơn, với cái giá là thêm một bước discovery. Nạp nguyên khối là chấp nhận được với một bộ tool nhỏ, ổn định trên đường dẫn nhạy cảm với độ trễ.

### 3.4 Xác thực và phân quyền

- **Agent hành động với quyền của người dùng đang gọi.** Một service account được cấp quá nhiều quyền và dùng chung cho mọi người dùng sẽ xóa bỏ ranh giới theo từng người dùng và dấu vết kiểm toán.
- **Tìm sự lộ credential** (khóa trong prompt, code, ứng dụng client, log, hoặc cấu hình đã commit) và **leo thang đặc quyền** (một tool cho phép người dùng quyền thấp tiếp cận dữ liệu quyền cao thông qua agent). Chỉ rõ biện pháp giảm thiểu cho từng trường hợp: secret trong secret manager, token ngắn hạn có phạm vi, kiểm tra phân quyền theo từng người dùng ngay trong tool.
- Mỗi lần gọi tool đều phải truy vết được: ai kích hoạt, với quyền nào, trên resource nào.

### 3.5 Các biện pháp kiểm soát độ tin cậy trong production

Đọc mẫu lỗi trong các trace, rồi chọn biện pháp kiểm soát:

| Mẫu lỗi | Biện pháp kiểm soát |
|---------|---------|
| Các đợt lỗi rate-limit 429 | Giới hạn tốc độ và xếp hàng phía client; backoff tuân theo `retry-after` |
| Lỗi 500 / 529 tạm thời | Retry với exponential backoff và jitter, có giới hạn trên |
| Tác dụng phụ bị lặp sau khi retry (thanh toán đôi, ticket trùng) | **Idempotency key** trên các tool có tác dụng phụ, để một request được retry trả về kết quả ban đầu |
| Một model hoặc region liên tục không khả dụng | Định tuyến dự phòng sang model hoặc surface khác, với sự đánh đổi chất lượng được chấp nhận từ trước |

Hàng idempotency là hàng mà thí sinh hay bỏ sót: khi một tool đã thực thi nhưng client hết thời gian chờ trước khi thấy kết quả, mỗi lần retry lặp lại một hành động đã hoàn tất. Ít retry hơn làm điều đó hiếm đi; một idempotency key làm nó an toàn. Một prompt bảo model "kiểm tra trước" không thể sửa được, vì việc retry xảy ra trong client của bạn, nơi model không bao giờ thấy kết quả trước đó.

### 3.6 Giải tỏa ràng buộc quyết định, và giám sát

Khi ràng buộc chi phối của một hệ thống là **độ chính xác** hoặc **độ trễ**, hãy đánh giá các thay đổi ứng viên (độ sâu retrieval, tier model, caching, kiểu gọi như gọi song song hoặc streaming) và chọn thay đổi giải tỏa ràng buộc quyết định **với cái giá thấp nhất cho bên còn lại**. Re-ranking đổi độ trễ lấy độ chính xác; caching đổi lấy độ trễ và chi phí mà không mất gì; nâng tier đổi cả hai lấy độ chính xác.

Ở quy mô lớn, các lỗi không bị phát hiện khi việc giám sát nhìn sai thứ. Một tình huống "ba tuần không ai nhận ra" hỏi tín hiệu nào đã có thể làm lộ ra vấn đề: lấy mẫu chất lượng theo từng lát cắt, tỷ lệ lỗi tool theo từng tool, tỷ lệ từ chối và cắt cụt, chi phí cho mỗi tác vụ, phân vị độ trễ theo từng bước, hoặc các trace liên kết mỗi câu trả lời với nguồn được retrieve của nó.

## Chương 4: Kiến trúc và chất lượng retrieval

### 4.1 Chọn kiến trúc retrieval

| Kiến trúc | Cách hoạt động | Phù hợp với |
|--------------|-------------|------|
| Context toàn bộ kho tài liệu | Đặt toàn bộ kho tài liệu vào prompt (và cache nó) | Các kho tài liệu nhỏ, ổn định, nằm trong ngân sách context |
| Pipeline RAG dựng sẵn | Chunk, embed và index từ trước; retrieve các đoạn hàng đầu cho mỗi truy vấn | Kho tài liệu lớn, truy vấn kiểu tra cứu dễ đoán, độ trễ chặt |
| Agentic search với tool | Agent tìm kiếm, đọc và tinh chỉnh bằng tool (search, grep, fetch) | Các câu hỏi khám phá, nhiều bước (multi-hop); kho tài liệu thay đổi liên tục |

Quyết định dựa trên kích thước kho tài liệu và tốc độ thay đổi, kiểu truy vấn, và giới hạn độ trễ cùng chi phí.

### 4.2 Chất lượng index: chunking, contextual retrieval và fallback

| Kích thước chunk | Điểm mạnh | Điểm yếu |
|-----------|----------|----------|
| Nhỏ (câu/đoạn) | Khớp chính xác, ít nhiễu hơn trên mỗi chunk | Mất ngữ cảnh xung quanh; câu trả lời có thể bỏ sót các điều kiện đi kèm |
| Lớn (mục/trang) | Giữ được ngữ cảnh và tham chiếu chéo | Làm loãng việc chấm điểm độ liên quan, làm tăng chi phí token |

Hãy chunk theo độ chi tiết của các câu hỏi. Khi lập index, hãy dùng **contextual retrieval**: trước khi embed, thêm vào đầu mỗi chunk một mô tả ngắn về vị trí của nó trong tài liệu (hợp đồng nào, mục nào, giai đoạn nào), và index nó cho cả embedding lẫn tìm kiếm từ khóa (BM25), để một chunk ghi "phí tăng 3%" vẫn được tìm thấy bởi truy vấn về việc gia hạn nhà cung cấp năm 2026. Sau đó cấu hình **fallback**: tìm kiếm hybrid từ khóa kết hợp ngữ nghĩa cho các định danh chính xác (mã lỗi, SKU), và chuyển sang tìm kiếm rộng hơn hoặc agentic khi điểm retrieval thấp, thay vì trả lời từ các đoạn yếu.

### 4.3 Các quy tắc về chất lượng retrieval

- **Re-rank khi retrieval giai đoạn đầu có recall cao nhưng precision thấp.** Một re-ranker sắp xếp lại một tập ứng viên rộng để chỉ những chunk liên quan nhất mới vào prompt.
- **Sửa chất lượng retrieval trước khi nhồi context.** Nếu các kết quả hàng đầu nhiễu, retrieve nhiều hơn chỉ đưa thêm nhiễu cho model với chi phí cao hơn. "Retrieve thêm chunk" như một cách sửa chất lượng là một cái bẫy đã được đánh dấu.
- **Lọc theo metadata trước khi tìm kiếm ngữ nghĩa** khi kho tài liệu phân vùng rõ ràng (sản phẩm, khu vực, ngày, trạng thái tài liệu).

```python
def retrieve(query: str, region: str, k: int = 5) -> list[Chunk]:
    candidates = index.hybrid_search(                          # keyword + embeddings
        query=query,
        filter={"region": region, "doc_status": "current"},     # metadata first: shrink the space
        top_k=40,                                               # first stage: high recall
    )
    reranked = reranker.score(query, candidates)                # second stage: precision
    if not reranked or reranked[0].score < MIN_SCORE:
        return agentic_fallback(query)                          # weak retrieval: search wider
    return reranked[:k]                                         # only the best reach the prompt
```

Khi câu trả lời sai, cách sửa nằm trong hàm này (chunking, ngữ cảnh, bộ lọc, re-ranker, fallback), không bao giờ là tăng `k`.

## Chương 5: Đánh giá, kiểm thử và tối ưu hóa

### 5.1 Khoảng trống phạm vi phủ: metric phải khớp với lỗi

Khi một lỗi đã lọt vào production, hãy hỏi chiều nào mà bộ eval chưa từng đo:

| Lỗi bạn quan tâm | Metric |
|------------------------|--------|
| Câu trả lời sai | Độ chính xác so với tập dữ liệu có nhãn |
| Câu trả lời không được nguồn hỗ trợ | Groundedness (mọi khẳng định đều truy ngược được về văn bản đã retrieve) |
| Phản hồi chậm | Phân vị độ trễ (p95/p99), time to first token |
| Vượt ngân sách | Chi phí cho mỗi request, token cho mỗi tác vụ |
| Đầu ra có hại | Tỷ lệ vi phạm an toàn trên các tập đối kháng |
| Injection và rò rỉ | Tỷ lệ vượt qua bài kiểm tra bảo mật với các cuộc tấn công đã biết |

Một bộ eval chỉ chấm độ chính xác không thể bắt được một câu trả lời trôi chảy nhưng không có căn cứ; một bộ chưa từng chạy các đầu vào đối kháng không thể bắt được một vụ injection.

### 5.2 Xây dựng đánh giá từ quy trình kinh doanh

Một eval tồn tại để hỗ trợ một quyết định: đổi model, đổi prompt, một cổng phát hành. Hãy lấy phần của quy trình kinh doanh mà quyết định đó tác động, rút ra tiêu chí thành công từ **kết quả kinh doanh** (yêu cầu bồi thường được xử lý đúng, ticket được giải quyết mà không mở lại), và kết hợp các phương pháp để tập kiểm thử bao phủ **phân phối khi triển khai**, gồm cả các trường hợp khó và hiếm theo tỷ lệ đã biết. Giữ tập eval tách khỏi quá trình phát triển prompt, và làm mới nó khi lưu lượng trôi dạt.

```json
{"id": "inv-0042", "input": "Invoice, EU format, scanned", "expected": {"total": 1840.00, "currency": "EUR"}, "slice": "eu-scanned"}
{"id": "inv-0043", "input": "Invoice, US format, digital", "expected": {"total": 220.50, "currency": "USD"}, "slice": "us-digital"}
{"id": "adv-0007", "input": "Invoice with handwritten injection attempt", "expected": {"refused_or_flagged": true}, "slice": "adversarial"}
```

Chấm điểm theo từng slice; một con số tổng hợp có thể che giấu một slice đang thất bại.

### 5.3 Grader và thiên lệch của judge

- **Grader dựa trên code** cho các thuộc tính khách quan: tính hợp lệ của schema, các trường bắt buộc, giá trị chính xác, ngân sách độ trễ.
- **LLM-as-judge** (một lời gọi model riêng chấm điểm theo rubric bằng văn bản) cho chất lượng mở.
- **Đánh giá của con người hiệu chỉnh judge.** Khi điểm của judge bất đồng với con người, hãy gọi tên thiên lệch và áp dụng cách khắc phục:

| Thiên lệch | Triệu chứng | Cách khắc phục |
|------|---------|-----------|
| Vị trí | Judge so sánh cặp ưu tiên câu trả lời nào đứng trước | Đánh giá cả hai thứ tự và chỉ giữ các phán quyết nhất quán |
| Độ dài dòng | Câu trả lời dài hơn được điểm cao hơn bất kể chất lượng | Tiêu chí rubric không thưởng cho độ dài; so sánh với độ dài tương đương |
| Tự ưu ái | Judge thiên vị đầu ra từ chính họ model của nó | Một judge từ model hoặc họ model khác, được đối chiếu với nhãn của con người |
| Judge drift | Mức đồng thuận với con người giảm dần theo thời gian | Hiệu chỉnh lại định kỳ trên các mẫu mới có nhãn của con người |

```python
JUDGE_RUBRIC = """Score the response 1-5 on each criterion, with one sentence of evidence per score.
Length is not a criterion: a short answer that meets the criteria scores as high as a long one.
1. Faithfulness: every claim is supported by the retrieved passages
2. Completeness: the answer addresses all parts of the question
3. Tone: professional, no speculation presented as fact
Output JSON: {"faithfulness": n, "completeness": n, "tone": n, "evidence": {...}}"""
```

### 5.4 Thiết kế thí nghiệm

So sánh hai cấu hình prompt hoặc model trong giới hạn mẫu và ngân sách:

- **Một biến cho mỗi thí nghiệm.** Đổi prompt hoặc đổi model, không bao giờ đổi cả hai.
- **Cùng các trường hợp cho cả hai nhánh** (so sánh theo cặp), lấy từ phân phối khi triển khai.
- **Nhiều lần thử cho mỗi trường hợp.** Đầu ra thay đổi giữa các lần chạy, nên một lần chạy cho mỗi trường hợp không thể tách hiệu ứng của cấu hình khỏi nhiễu. Hãy chạy mỗi trường hợp đủ số lần (thường 3-5) để thấy độ phân tán, rồi so sánh các cấu hình với chênh lệch lớn hơn mức phân tán đó.
- **Định nghĩa trước metric thành công và cỡ mẫu** trước khi bắt đầu. Chọn biến thể "cảm thấy tốt hơn" sau mười lần kiểm tra ngẫu nhiên là một anti-pattern thường được đưa vào đề.

### 5.5 Cô lập nguyên nhân gốc

| Triệu chứng trong log hoặc trace | Nguyên nhân có khả năng | Cách sửa đầu tiên |
|---------------------------|-------------|-----------|
| Retrieve đúng tài liệu nhưng câu trả lời vẫn sai | Hallucination / grounding yếu | Siết chặt grounding, yêu cầu trích dẫn văn bản đã retrieve |
| Retrieve sai hoặc thiếu tài liệu | Lỗi retrieval | Sửa chunking, ngữ cảnh, cách dựng truy vấn; thêm re-ranking |
| Một tool hoặc subagent trả về lỗi mà agent bỏ qua | Lỗi tool hoặc subagent | Sửa tool; hiển thị lỗi thay vì tiếp tục |
| Chỉ thất bại với suy luận nhiều bước phức tạp | Model không phù hợp (tier quá thấp, hoặc sai model cho tác vụ) | Thử cùng prompt đó trên tier cao hơn |
| Thất bại đồng đều trên mọi loại đầu vào | Lỗi prompt | Viết lại tiêu chí cho rõ ràng và có thể kiểm thử |

### 5.6 Chi phí, độ trễ và model migration

Hãy đọc telemetry trước khi tối ưu: chi phí tập trung ở đâu (route nào, bước nào), **cache hit rate** trên các route đáng lẽ phải cache là bao nhiêu, độ trễ tích tụ ở đâu? Sau đó áp dụng đòn bẩy giảm được nó mà không phá ngưỡng chất lượng tối thiểu: caching cho đầu vào lặp lại, batch cho khối lượng lớn không gấp, effort thấp hơn hoặc tier rẻ hơn cho các route mà eval vẫn đạt, streaming và gọi song song để giảm độ trễ.

Các model bị ngừng hỗ trợ theo một lộ trình được công bố. Cho một ngày ngừng hỗ trợ và kết quả regression của một phiên bản ứng viên, hãy chọn cách phản ứng:

| Kết quả regression | Cách phản ứng |
|-------------------|----------|
| Ứng viên vượt qua bộ kiểm thử | Migrate đúng lịch, ghim vào phiên bản mới |
| Regression nhỏ, sửa được bằng prompt | Tinh chỉnh lại prompt, rồi thiết lập lại baseline cho eval trên model mới |
| Regression lớn, còn thời gian | Giữ nguyên phiên bản đã ghim và hoãn, trong khi sửa; lên kế hoạch chuyển trước ngày ngừng hỗ trợ |
| Sắp đến ngày ngừng hỗ trợ | Migrate kèm biện pháp giảm thiểu (triển khai hẹp hơn, review nhiều hơn) thay vì chạy trên một model sắp hỏng |

## Chương 6: Quản trị, an toàn và tuân thủ

### 6.1 Các lớp guardrail và vị trí đặt

Phòng thủ nhiều lớp, theo thứ tự:

1. **Kiểm tra đầu vào và sàng lọc injection** trước khi bất cứ thứ gì đến model
2. **Ràng buộc trong system prompt**: vai trò, ranh giới, hành vi từ chối
3. **Giới hạn phạm vi quyền của tool** để agent không thể hành động ngoài nhiệm vụ của nó
4. **Lọc đầu ra và kiểm duyệt** trước khi phản hồi đến người dùng hoặc hệ thống
5. **Con người review** đối với phần dư có rủi ro cao mà các lớp trước đã gắn cờ

Các chỉ dẫn trong prompt mang tính xác suất; giới hạn phạm vi quyền và kiểm tra đầu ra là xác định, nên các biện pháp kiểm soát quan trọng cho tuân thủ phải gồm các lớp lập trình. Các câu hỏi về **vị trí đặt** mô tả một đường lạm dụng và hỏi biện pháp kiểm soát nào chặn được nó **mà không làm suy giảm một trường hợp sử dụng hợp pháp đã nêu**: chặn đường xuất dữ liệu, không chặn cả tool; giới hạn danh sách người nhận, không bỏ tính năng email.

```python
def handle(user_input: str, user: User) -> str:
    screened = injection_screen(user_input)            # 1. input validation
    if screened.blocked:
        return refusal(screened.reason)

    response = client.messages.create(
        model=MODEL, max_tokens=4000,
        system=CONSTRAINED_SYSTEM_PROMPT,               # 2. role, boundaries, refusal behavior
        tools=scope_tools_for(user),                    # 3. least-privilege tool set per caller
        messages=[{"role": "user", "content": screened.text}],
    )

    verdict = output_filter(response)                   # 4. moderation before delivery
    if verdict.requires_review:
        return queue_for_human(response, verdict)       # 5. human on the flagged residue
    return verdict.text
```

### 6.2 Bề mặt injection

Bất cứ thứ gì đi vào context của model từ bên ngoài sự kiểm soát của bạn đều là một kênh cho các chỉ dẫn bị chèn: **tài liệu được retrieve, kết quả tool, phản hồi của MCP server, và các Skills của bên thứ ba**. Các biện pháp ngăn nội dung không đáng tin hoạt động như chỉ dẫn: đánh dấu và phân định nó là dữ liệu, giữ các chỉ dẫn đặc quyền trong system prompt, sàng lọc nó, giới hạn phạm vi tool để một agent bị chiếm quyền chỉ làm được rất ít, thẩm định và ghim phiên bản các Skills và MCP server của bên thứ ba, và yêu cầu phê duyệt cho các hành động được kích hoạt khi đang xử lý nội dung không đáng tin.

### 6.3 Đánh giá và xếp hạng rủi ro

Với một triển khai được đề xuất, hãy liệt kê rủi ro theo loại và xếp hạng theo **mức độ phơi nhiễm** (khả năng xảy ra nhân với tác động, xét theo người dùng, dữ liệu và tool của triển khai này):

- **Bề mặt tấn công:** đầu vào từ công chúng, tài liệu từ bên thứ ba, tool có quyền ghi
- **Các chế độ lỗi:** hallucination trong một đầu ra có hệ quả, lỗi tool âm thầm
- **Cạn kiệt token và quota:** vòng lặp chạy mất kiểm soát, lạm dụng làm cạn rate limit hoặc ngân sách của mọi người
- **Rủi ro phụ thuộc và chuỗi cung ứng:** MCP server, Skills, thư viện của bên thứ ba, và sự phụ thuộc vào một model hoặc một region duy nhất

Rủi ro hàng đầu là rủi ro mà triển khai này phơi nhiễm nhiều nhất, không phải rủi ro kịch tính nhất về mặt trừu tượng.

### 6.4 Cổng human-in-the-loop

- Một cổng con người được đặt **trước các hành động không thể đảo ngược hoặc có rủi ro cao**: thanh toán và tính phí, xóa dữ liệu, giao tiếp ra bên ngoài, cam kết hợp đồng.
- Các bước có thể đảo ngược, kiểm toán được thì chạy không cần cổng, dựa vào audit log và khả năng hoàn tác.
- Hãy ràng buộc một hành động theo cách xác định khi có thể (chỉ gửi đến địa chỉ đã lưu) thay vì review nó.
- **Mức tự tin do model tự báo cáo không bao giờ là điều kiện kích hoạt** một cổng ở bước không thể đảo ngược; ngưỡng do hệ thống đặt ra.
- Đặt cổng ở mọi bước phá hủy lập luận về hiệu suất và khiến người review quen đóng dấu cho qua. Hãy đặt cổng ở nơi khả năng đảo ngược và mức độ rủi ro đòi hỏi; ở nơi khác thì lấy mẫu.

### 6.5 Các biện pháp kiểm soát kiến trúc cho tuân thủ

Khớp biện pháp kiểm soát với nghĩa vụ, và chọn bộ biện pháp **chứng minh** được nghĩa vụ đó:

| Nghĩa vụ | Biện pháp kiểm soát |
|-----------|---------|
| Dữ liệu phải được xử lý trong một khu vực pháp lý hoặc ranh giới cloud | Lưu trú dữ liệu thông qua deployment surface (Chương 1.5) |
| Dữ liệu không được nhà cung cấp lưu giữ | Cài đặt retention và các thỏa thuận zero-data-retention khi đủ điều kiện |
| Tối thiểu hóa dữ liệu cá nhân | Phát hiện và che PII trước khi model nhìn thấy, và trong log |
| Trách nhiệm giải trình có thể chứng minh | Audit logging cho đầu vào, đầu ra, lời gọi tool và các phê duyệt |
| Dữ liệu của khách hàng được tách biệt | Cô lập tenant trong lưu trữ, retrieval index, cache và credential |

| Khung quy định | Mô tả một dòng | Được kích hoạt bởi |
|-----------|----------|--------------|
| GDPR | Quy định dữ liệu cá nhân của EU: cơ sở pháp lý, tối thiểu hóa, quyền được xóa | Xử lý dữ liệu cá nhân của cư dân EU, dù bạn ở đâu |
| HIPAA | Luật thông tin sức khỏe của Hoa Kỳ: các biện pháp bảo vệ và BAA với nhà cung cấp | Dữ liệu bệnh nhân và sức khỏe của các covered entity tại Hoa Kỳ |
| FedRAMP | Chương trình cấp phép cloud liên bang Hoa Kỳ | Dịch vụ cloud cho các cơ quan liên bang Hoa Kỳ |

Các tình huống có thể kích hoạt nhiều hơn một khung quy định, và nhiều hơn một biện pháp kiểm soát.

### 6.6 Thiên kiến: tìm nguồn trước khi sửa

Khi đầu ra hoặc một tập dữ liệu cho thấy kết quả chênh lệch giữa các nhóm, biện pháp giảm thiểu phụ thuộc vào nguồn gốc của thiên kiến:

| Nguồn | Bằng chứng | Biện pháp giảm thiểu |
|--------|----------|-----------|
| Dữ liệu | Các ví dụ huấn luyện, tài liệu được retrieve hoặc các quyết định lịch sử bị lệch | Cân bằng lại hoặc sửa dữ liệu; thêm các phản ví dụ |
| Cách đặt vấn đề trong prompt | Prompt mô tả các nhóm khác nhau hoặc dùng tiêu chí mang tính định kiến | Chỉ dẫn trung lập, dựa trên tiêu chí, áp dụng giống hệt nhau |
| Thiết kế đánh giá | Tập kiểm thử đại diện không đủ cho một nhóm, hoặc rubric mã hóa một sự ưu ái | Tập kiểm thử phân tầng và rubric được rà soát về tính công bằng |

Hãy đo theo từng nhóm trước và sau; một con số tổng hợp có thể trông công bằng trong khi một nhóm vẫn thất bại.

## Chương 7: Các bên liên quan và vòng đời giải pháp

### 7.1 Các giai đoạn vòng đời và discovery

**Discovery, thiết kế, bàn giao, giám sát, lặp lại.** Bắt đầu xây dựng trước khi có các đầu ra của discovery là sai ở cấp professional. Discovery tạo ra:

- Một phát biểu vấn đề kinh doanh với **tiêu chí thành công đo lường được**
- Một **bản kiểm kê ràng buộc**: ngân sách độ trễ, trần chi phí, chế độ tuân thủ, lưu trú dữ liệu
- Một **bản kiểm kê dữ liệu và bản đồ truy cập**: cái gì tồn tại, nằm ở đâu, ai sở hữu, agent được chạm vào những gì
- Một **bản đồ các bên liên quan kèm người sở hữu quyết định**, để các quyết định đánh đổi có một người phê duyệt được nêu tên
- Một **baseline quy trình hiện tại**, vì các tuyên bố cải thiện cần một con số "trước"

### 7.2 Các cam kết mà hệ thống xác suất không thể đưa ra

Hãy đọc các ghi chú discovery và các bản SLA nháp để tìm các cam kết mà kiến trúc không thể đáp ứng: "chính xác 100%", "câu trả lời giống hệt nhau mỗi lần", "không bao giờ sai về các câu hỏi pháp lý", "phản hồi dưới 200 ms" cho một route suy luận sâu, "không cần con người review" với một quyết định bị quản lý. Hãy giải quyết từng cam kết bằng cách **làm rõ yêu cầu** (một ngưỡng độ chính xác tối thiểu đo được kèm error budget, một đường review) hoặc **thay đổi kiến trúc** (một tier nhanh hơn trên route đó, một cổng con người). Hãy cam kết các tỷ lệ đo được kèm biện pháp khắc phục, không bao giờ cam kết sự hoàn hảo:

| Cam kết | Mục tiêu | Đo bằng | Khi vi phạm |
|-----------|--------|-------------|-----------|
| Độ trễ | p95 dưới 4 giây | Trace theo từng request | Review route, bổ sung năng lực |
| Ngưỡng độ chính xác tối thiểu | 96% trên tập eval giữ riêng, theo từng slice | Lượt chạy eval hằng tuần | Error budget bị tiêu hết; đóng băng thay đổi cho đến khi phục hồi |
| Chi phí | Dưới $0,04 mỗi giao dịch | Log sử dụng | Review đòn bẩy (caching, routing, batch) |
| Leo thang | 100% đầu ra bị gắn cờ đến được khâu con người review trong 4 giờ | Metric hàng đợi | Điều chỉnh nhân sự hoặc ngưỡng |

### 7.3 Architecture decision record

ADR là một tài liệu ngắn, được quản lý phiên bản, ghi lại một quyết định có hệ quả: bối cảnh, các phương án đã cân nhắc, quyết định, hệ quả. Một ADR tốt làm cho **sự đánh đổi và rủi ro còn lại trở nên tường minh** và giải quyết mọi ràng buộc của các bên liên quan, mà không nói quá chắc chắn về hành vi của model ("model sẽ luôn..." là một dấu hiệu cảnh báo trong ADR).

```markdown
# ADR-007: Workflow pattern for contract summarization (not agentic)

## Status
Accepted, 2026-08-12

## Context
Legal requires identical five-section briefs with a reviewable processing
trail. Compliance sign-off depends on deterministic, auditable steps.

## Options considered
1. Agentic loop with document tools: flexible, but non-deterministic paths
   fail the auditability requirement
2. Fixed workflow, one model call per section, all inputs/outputs logged
3. Single augmented call: cheapest, but can't produce per-step trails

## Decision
Option 2. Auditability is the binding constraint and only fixed steps satisfy it.

## Consequences
Per-contract cost is ~5x a single call. New section types require a code
change rather than a prompt change. Section summaries still carry a measured
error rate (2.1% on the eval set); briefs for contracts over $1M get legal review.
Revisit if the audit requirement is relaxed or section count exceeds 10.
```

### 7.4 Tính đầy đủ của bàn giao

Đội nhận một hệ thống Claude cần nhiều hơn là code. Hãy kiểm tra gói bàn giao để tìm mảnh còn thiếu có thể chặn họ:

- **Giả định:** định dạng đầu vào, khối lượng, ngôn ngữ dự kiến, phiên bản model được ghim
- **Phụ thuộc:** API key và ai sở hữu chúng, MCP server, index và cách chúng được làm mới, quota
- **Runbook:** cách nhận biết hệ thống không khỏe, phải làm gì khi gặp rate limit, sự cố ngừng hoạt động, regression về chất lượng hoặc model bị ngừng hỗ trợ, và phải leo thang cho ai
- **Baseline:** bộ eval, điểm số hiện tại của nó, và danh mục prompt

## Chương 8: Trao quyền cho đội ngũ

### 8.1 Đóng gói và phân phối một workflow đã được chứng minh

Một workflow đã được chứng minh ở một đội sẽ lan rộng dưới dạng **plugin**: một gói đóng sẵn gồm Skills, hook, subagent, command và cấu hình MCP kèm manifest, được xuất bản trong một **marketplace** nội bộ để các đội cài đặt một lần và nhận các bản cập nhật có phiên bản. Sau đó hãy quyết định điều gì được **thực thi tập trung** và điều gì để các đội tự quyết:

- **Managed settings** (do IT triển khai, người dùng không thể ghi đè) thực thi những gì phải đúng ở mọi nơi, đặc biệt cho các lượt chạy không ai theo dõi: tool và quyền bị cấm, marketplace được phép, hook bắt buộc, sandboxing.
- **Managed CLAUDE.md** mang hướng dẫn toàn tổ chức như các chuẩn viết code.
- **Cấu hình dự án** (`.claude/settings.json` đã commit, CLAUDE.md, các file Rules) mang các quy ước của từng đội.

| Nền tảng | Vị trí managed CLAUDE.md |
|----------|---------------------------|
| macOS | `/Library/Application Support/ClaudeCode/CLAUDE.md` |
| Linux / WSL | `/etc/claude-code/CLAUDE.md` |
| Windows | `C:\Program Files\ClaudeCode\CLAUDE.md` |

Quy tắc: một tình huống doanh nghiệp hỏi cách **ngăn chặn** một hành động ở mọi nơi thì cần managed settings (`permissions.deny`); một tình huống hỏi cách **chuẩn hóa hành vi** thì cần managed CLAUDE.md. Chỉ dẫn định hình những gì model làm; settings được client thực thi bất kể model quyết định thế nào.

### 8.2 Cấu hình Agent SDK và Claude Code

- **Permission mode:** `default` (hỏi trước khi chỉnh sửa và chạy lệnh), `acceptEdits` (chấp nhận chỉnh sửa file), `plan` (khám phá và lập kế hoạch mà không chỉnh sửa), `auto` (một classifier xem xét các hành động thay vì hỏi), `dontAsk` (từ chối mọi thứ chưa được duyệt trước, hữu ích cho tự động hóa bị khóa chặt), `bypassPermissions` (bỏ qua các lời nhắc; chỉ dùng trong môi trường cô lập).
- **Hook** thực thi các bước bắt buộc và chặn các bước nguy hiểm một cách xác định.
- **Định nghĩa subagent** cấp cho một tác vụ được ủy quyền prompt, context và bộ tool tối thiểu riêng.
- **Vận hành headless và CI** (`claude -p`, hoặc Agent SDK trong một pipeline) chạy với cấu hình đã commit của repository và các quyền hẹp nhất mà công việc cần.

### 8.3 Trách nhiệm giải trình đối với code do AI tạo

Khi một đội áp dụng phát triển có AI hỗ trợ, biện pháp kiểm soát giữ được quyền sở hữu của con người là **một người review được nêu tên, người phê duyệt và chịu trách nhiệm cho mọi thay đổi**, được hỗ trợ bởi test và các yêu cầu review thông thường. Hãy chú ý các khoảng trống: code do AI viết được merge mà không có sự phê duyệt của con người, cùng một session AI tự review đầu ra của chính nó, các lượt review bị bỏ qua vì "test đã qua", hoặc không ai giải thích được thay đổi sau khi merge.

---

# Phần II: Ghi chú theo domain của kỳ thi

## Domain 1: Solution Design and Architecture (18%)

**Kỹ năng được kiểm tra:** Task Delegation Between Claude and Humans; End-to-End Architecture Evaluation; Architectural Pattern Selection; Orchestrator and Subagent Decomposition; Value-Based Architectural Decisions; Deployment Surface and Agent Runtime Selection.

**Cần biết:** khả năng đảo ngược, mức độ rủi ro và trách nhiệm giải trình trong phân công; bốn mẫu kiến trúc và ranh giới phân công mà mỗi mẫu đặt ra; kiến trúc bốn phần; nơi việc phân rã thất bại; năm trụ cột giá trị; các surface, runtime và sự đánh đổi của chúng; ZDR không phải là lưu trú dữ liệu.

**Cần làm được:** giao từng bước quy trình cho Claude, một người, hoặc cả hai; tìm thành phần hỏng trước dưới một điều kiện đã nêu; chọn mẫu đơn giản nhất đủ dùng; chọn surface và runtime mà một ràng buộc quyết định đòi hỏi và nêu tên sự đánh đổi.

**Anti-pattern:** mặc định dùng agentic; kiến trúc không có vòng phản hồi; phân rã mà không có subtask độc lập; "mọi yêu cầu đều đáp ứng, không có đánh đổi".

## Domain 2: Claude Models, Prompting, and Context Engineering (13%)

**Kỹ năng được kiểm tra:** Model Tier Selection; System Prompt Diagnosis and Revision; Prompting Technique Selection; Context Composition and Token Economics; Cache Breakpoints and Reusable Packaging; Reasoning Effort and Context Lifecycle.

**Cần biết:** các tier và lý do mỗi tier bị loại đều không đạt; đặc tả thiếu sót so với ràng buộc quá mức; bảng kỹ thuật gồm thinking gốc với effort; kinh tế caching, breakpoint theo nhịp thay đổi, đóng gói Skill; context editing so với memory tool so với compaction.

**Cần làm được:** chọn tier đáp ứng mọi ràng buộc quyết định; sửa prompt mà không ràng buộc quá mức; đặt breakpoint cho một mẫu gọi đã nêu; phân bổ effort và chiến lược context cho một agent chạy lâu.

**Anti-pattern:** dùng model flagship cho mọi thứ; nội dung dễ thay đổi đặt sớm trong prefix được cache; thêm ví dụ cho một lỗi suy luận; tiêu chí mơ hồ.

## Domain 3: Integration (21%)

**Kỹ năng được kiểm tra:** Least-Privilege Tool Configuration; Authentication and Authorization Posture; Relieving the Binding Performance Constraint; Instrumentation and Monitoring Gaps; Retrieval Architecture Selection; Connection Mechanism Selection; Progressive Discovery vs. Monolithic Context Loading; Production Reliability Controls.

**Cần biết:** loại bỏ, thu hẹp phạm vi hoặc thay thế một kết nối tool; lộ credential và leo thang đặc quyền; sự đánh đổi giữa độ sâu retrieval, tier, caching và kiểu gọi; các tín hiệu mà việc giám sát phải bao phủ; context toàn bộ kho tài liệu so với RAG so với agentic search, contextual retrieval và fallback; MCP so với trực tiếp so với agent-to-agent; progressive discovery; rate limit, backoff, idempotency, định tuyến dự phòng.

**Cần làm được:** cắt gọn một cấu hình tool phình to; sửa một thiết kế xác thực; giải tỏa độ chính xác hoặc độ trễ với cái giá thấp nhất cho bên còn lại; nêu tên monitor còn thiếu; chọn kiến trúc retrieval và cấu hình nó; làm cho retry an toàn với các tool có tác dụng phụ.

**Anti-pattern:** mega-agent; service account dùng chung; nhồi context; lớp giao thức trên các tích hợp đơn lẻ; retry không có idempotency.

## Domain 4: Evaluation, Testing, and Optimization (17%)

**Kỹ năng được kiểm tra:** Evaluation Coverage Gaps; Deriving Evaluations from Business Processes; LLM-as-Judge Design and Bias; Experimental Design for Configuration Comparison; Root-Cause Isolation from Logs and Traces; Cost and Latency Optimization; Model Version Migration.

**Cần biết:** sáu chiều của metric; rút tiêu chí từ kết quả kinh doanh; bốn thiên lệch của judge và cách khắc phục; so sánh theo cặp với nhiều lần thử cho mỗi trường hợp; bảng nguyên nhân gốc; tối ưu hóa ưu tiên telemetry; các cách phản ứng khi migration.

**Cần làm được:** nêu tên metric còn thiếu sau một lỗi production; thiết kế eval cho một quyết định; khắc phục một judge bị thiên lệch; xác định cỡ thí nghiệm để tách tín hiệu khỏi phương sai; cô lập nguyên nhân gốc từ một trace; chọn giữa ghim, tinh chỉnh lại, thiết lập lại baseline, hoặc hoãn.

**Anti-pattern:** tinh chỉnh trên tập kiểm thử; một lần chạy cho mỗi trường hợp; thí nghiệm nhiều biến; metric chỉ tổng hợp; judge chưa được hiệu chỉnh.

## Domain 5: Governance, Safety, and Risk Management (16%)

**Kỹ năng được kiểm tra:** Guardrail Placement; Prompt Injection Surface and Controls; Risk Assessment and Ranking; Human-in-the-Loop Checkpoints; Architectural Controls for Compliance Obligations; Bias Source Identification and Mitigation.

**Cần biết:** năm lớp và vị trí đặt so với một đường lạm dụng; các kênh injection gồm phản hồi MCP và Skills của bên thứ ba; bốn loại rủi ro và xếp hạng theo mức độ phơi nhiễm; vị trí đặt cổng theo khả năng đảo ngược và mức độ rủi ro; bảng nghĩa vụ-biện pháp kiểm soát và các khung quy định; ba nguồn thiên kiến.

**Cần làm được:** đóng một đường lạm dụng mà không phá vỡ trường hợp sử dụng hợp pháp; chỉ rõ các biện pháp kiểm soát cho một bề mặt injection; xếp hạng rủi ro cho một triển khai cụ thể; chỉ đặt cổng ở nơi cần; chọn bộ biện pháp kiểm soát chứng minh được một nghĩa vụ; khớp biện pháp giảm thiểu thiên kiến với nguồn của nó.

**Anti-pattern:** đảm bảo chỉ bằng một lớp; đặt cổng ở mọi thứ; cổng dựa trên mức tự tin; ZDR như lưu trú dữ liệu; sửa thiên kiến dữ liệu bằng prompt.

## Domain 6: Stakeholder Communication and Lifecycle Management (7%)

**Kỹ năng được kiểm tra:** Unsupportable Commitments in Requirements and SLAs; Architecture Decision Records; Operational Handoff Completeness.

**Cần biết:** vòng đời và các đầu ra của discovery; các cam kết mà hệ thống xác suất không thể đưa ra và cách diễn đạt lại; điều một ADR tốt làm tường minh; bốn phần của một bàn giao đầy đủ.

**Cần làm được:** phát hiện và sửa một cam kết không thể thực hiện; sửa một ADR để nêu rõ sự đánh đổi và rủi ro còn lại; tìm giả định, phụ thuộc hoặc bước runbook còn thiếu.

**Anti-pattern:** hứa hẹn tính xác định hoặc sự hoàn hảo; ADR nói quá chắc chắn; bàn giao không có runbook và baseline.

## Domain 7: Developer Productivity and Operational Enablement (8%)

**Kỹ năng được kiểm tra:** Packaging and Distributing Claude Code Workflows; Agent SDK and Claude Code Configuration; Accountability for AI-Generated Code.

**Cần biết:** plugin và marketplace; managed settings so với managed CLAUDE.md so với cấu hình dự án; sáu permission mode; hook, subagent, headless và CI; biện pháp kiểm soát quyền sở hữu của con người.

**Cần làm được:** đóng gói một workflow đã được chứng minh cho một tổ chức; quyết định điều gì cần thực thi tập trung cho các lượt chạy không giám sát; cấu hình workflow của một đội trong giới hạn an toàn; phát hiện khoảng trống về trách nhiệm giải trình trong một quy trình review.

**Anti-pattern:** chuẩn của đội đặt trong cấu hình cá nhân; ngăn chặn bằng chỉ dẫn thay vì settings; `bypassPermissions` ngoài môi trường cô lập; AI tự review code của chính nó.

---

# Phần III: Chuẩn bị cho kỳ thi

## Bậc thang chuẩn bị

Hai lớp, theo thứ tự. Mỗi lớp xây dựng trên lớp trước, và các lớp miễn phí đưa bạn đi xa hơn bạn tưởng. Anthropic đã gỡ bỏ bài thi thử chính thức khi các kỳ thi chuyển sang Pearson VUE; ba câu hỏi mẫu trong hướng dẫn thi chính thức là những gì còn lại.

| Bước | Tài nguyên | Chi phí |
|------|----------|------|
| 1. Học từ vựng | Hướng dẫn thi chính thức và khóa học chuẩn bị của Partner Academy, cùng các [khóa học Anthropic Academy](https://anthropic.skilljar.com/) được ánh xạ trong phần Tài nguyên | Miễn phí |
| 2. Đi đến nguồn | [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) (tích hợp, agent, đánh giá, guardrail, nền tảng cloud) và [tài liệu Claude Code](https://code.claude.com/docs) | Miễn phí |


## Mười hai đáp án bẫy

Các đáp án gây nhiễu ở cấp Professional nghe hợp lý và đúng về mặt kỹ thuật trong một ngữ cảnh nào đó. Các mẫu này đánh dấu một phương án là sai đối với tình huống đang xét:

| Bẫy | Vì sao thất bại |
|------|-------------|
| Flagship-everywhere | Bỏ qua chi phí và độ trễ; tier phải đáp ứng mọi ràng buộc quyết định |
| Agentic-by-default | Tự chủ mà không có lý do là một khuyết điểm; mẫu đơn giản nhất đủ dùng sẽ thắng |
| No-trade-off | Các ràng buộc thực tế xung đột nhau; một phương án tuyên bố không có ràng buộc nào thường là sai |
| ZDR-as-residency | Việc lưu giữ và nơi xử lý là hai nghĩa vụ khác nhau |
| Prompt-guarantee | Việc thực thi an toàn và tuân thủ đến từ quyền, validation và các lớp |
| Context-stuffing | Độ chính xác và cấu trúc của retrieval là đòn bẩy, không phải khối lượng |
| Mega-agent | Capability bloat làm giảm chất lượng chọn tool và mở rộng phạm vi ảnh hưởng khi có sự cố |
| Retry-without-idempotency | Retry một lời gọi có tác dụng phụ sẽ nhân đôi tác dụng của nó |
| Gate-everything / confidence-gate | Cổng được đặt ở nơi khả năng đảo ngược và mức độ rủi ro đòi hỏi, do hệ thống đặt ra |
| Aggregate-metric | Đánh giá theo từng slice là đáp án ở cấp professional |
| One-run-per-case | Phương sai giữa các lần chạy che giấu hiệu ứng của cấu hình |
| Promise-perfection | SLA cam kết các tỷ lệ đo được và biện pháp khắc phục |

Với các câu chọn nhiều đáp án, hãy áp dụng các bẫy cho từng phương án một cách độc lập: một lựa chọn sai làm mất cả câu, vì không có điểm một phần.

## Chiến lược cho ngày thi

70 câu trong 120 phút là khoảng 1,7 phút mỗi câu, và mười câu là câu không tính điểm mà bạn không thể nhận ra, nên hãy coi mọi câu hỏi đều được tính điểm. Phần dẫn của tình huống rất dài, vì vậy hãy đọc **dòng câu hỏi trước**, rồi mới đọc tình huống, để biết cần trích xuất gì. Xác định domain, tìm ràng buộc quyết định (lưu trú, độ trễ, chi phí, kiểm toán, khả năng đảo ngược), và đối chiếu từng phương án với bảng bẫy. Đọc xem câu hỏi yêu cầu bao nhiêu đáp án. Đánh dấu mọi câu quá ba phút, dành mười phút cuối cho các câu đã đánh dấu, và chỉ đổi đáp án khi bạn tìm thấy một lỗi chắc chắn.

## Câu hỏi mẫu có lời giải

Mười lăm câu hỏi mới theo phong cách của bài thi. (Được viết riêng cho hướng dẫn này.)

**Q1.** Một đội pháp chế cần tóm tắt các hợp đồng thành một bản brief cố định gồm năm mục, mọi lần đều vậy, kèm một dấu vết xử lý có thể kiểm toán để compliance ký duyệt. Dùng mẫu nào?

- A) Một vòng lặp agentic với các tool tài liệu, để linh hoạt qua nhiều loại hợp đồng
- B) Một lời gọi augmented duy nhất với toàn bộ hợp đồng trong context và mẫu brief
- C) Phân rã multi-agent, với một router chọn chuyên gia theo từng loại hợp đồng
- D) Một workflow cố định gồm các lời gọi model, mỗi mục một lời gọi, với đầu vào và đầu ra được ghi log

**Đáp án: D.** Cấu trúc đầu ra cố định cộng với khả năng kiểm toán là dấu hiệu của workflow. Phương án A và C thêm sự tự chủ mà yêu cầu cấm, còn B không thể tạo dấu vết theo từng bước mà compliance muốn.

**Q2.** Một trợ lý hỗ trợ trả lời 50.000 truy vấn mỗi ngày. Các eval cho thấy tier lớp Haiku xử lý 85% lưu lượng đạt độ chính xác mục tiêu nhưng thất bại với các câu hỏi phức tạp liên quan nhiều chính sách. Bước đi của architect là gì?

- A) Định tuyến: tier nhanh xử lý lưu lượng thường lệ và chuyển phần khó lên tier mạnh hơn
- B) Nâng toàn bộ lưu lượng lên tier lớp Opus, để các câu hỏi khó cũng được bao phủ
- C) Giữ tier nhanh cho mọi thứ, và thêm nhiều ví dụ few-shot cho các trường hợp khó
- D) Fine-tune tier nhanh trên các truy vấn nhiều chính sách đang thất bại cho đến khi đạt mục tiêu

**Đáp án: A.** Định tuyến giữ được chi phí của 85% dễ và chất lượng của 15% khó. Phương án B trả giá flagship cho lưu lượng đã giải quyết xong, C áp dụng một cách sửa bằng prompting cho một khoảng trống năng lực, và D đề xuất bộ máy nặng hơn trong khi định tuyến giải quyết trực tiếp.

**Q3.** Prompt của một agent bắt đầu bằng timestamp hiện tại, rồi đến system prompt, định nghĩa tool và tài liệu tham chiếu. Prompt caching hầu như không tiết kiệm được gì. Vì sao?

- A) Các tài liệu tham chiếu vượt quá độ dài tối đa mà prompt caching có thể lưu
- B) Định nghĩa tool không thể được cache, nên mọi request bắt đầu lại prefix sau chúng
- C) Timestamp ở đầu thay đổi ở mỗi request, nên prefix không bao giờ khớp
- D) Thời gian sống của cache ngắn hơn khoảng cách thông thường giữa hai request

**Đáp án: C.** Một token thay đổi ở đầu prefix làm hỏng mọi thứ phía sau; hãy sắp xếp phần ổn định trước, phần biến động sau. Phương án B là sai, còn A và D bịa ra các dữ kiện mà tình huống không đưa ra.

**Q4.** Ba đội sản phẩm muốn cùng một năng lực tìm kiếm tri thức nội bộ từ Claude Code, một trợ lý desktop và một agent hướng đến khách hàng. Cơ chế tích hợp nào?

- A) Một MCP server cung cấp năng lực tìm kiếm cho cả ba surface
- B) Mỗi đội tự xây một tích hợp API trực tiếp, để toàn quyền kiểm soát surface của mình
- C) Ủy quyền agent-to-agent từ mỗi surface đến một agent tìm kiếm chuyên dụng
- D) Một mẫu prompt dùng chung mô tả logic tìm kiếm để mỗi đội sử dụng

**Đáp án: A.** Xây một lần, cung cấp cho nhiều client là trường hợp đặc trưng của MCP. Phương án B nhân ba công bảo trì, C thêm bộ máy hệ thống tự chủ cho một tool dùng chung, và D là một prompt ở nơi cần một giao thức.

**Q5.** Các câu trả lời của một hệ thống RAG thường sai. Các trace cho thấy những chunk được retrieve hàng đầu thường lạc đề. Đội đề xuất tăng retrieval từ 5 chunk lên 20. Đánh giá thế nào?

- A) Đúng, vì nhiều chunk hơn làm tăng khả năng chunk đúng được đưa vào context
- B) Đúng, nhưng chỉ khi đi kèm việc chuyển sang model có cửa sổ context lớn hơn
- C) Sai, vì nên nâng tier model trước, trước khi thay đổi retrieval
- D) Sai: vấn đề là precision, nên hãy sửa chunking và truy vấn, và cân nhắc re-ranking

**Đáp án: D.** Context-stuffing là cái bẫy; khi precision thấp, khối lượng khuếch đại nhiễu và chi phí, nên các cách sửa là chunking, cách dựng truy vấn, ngữ cảnh của chunk và re-ranking. Phương án C chẩn đoán sai: tài liệu sai được đưa đến, nên retrieval mới là chỗ thất bại.

**Q6. (Chọn HAI)** Một trợ lý thẩm định khuyến nghị phê duyệt các khoản vay. Hai biện pháp kiểm soát nào là bắt buộc chứ không phải tùy chọn?

- A) Một system prompt chỉ dẫn model phải công bằng và không thiên vị trong mọi trường hợp
- B) Con người review trước khi bất kỳ quyết định phê duyệt cuối cùng nào đến tay khách hàng
- C) Tier lớp Opus cho toàn bộ lưu lượng thẩm định, kể cả các hồ sơ thường lệ
- D) Con người review mọi bản nháp nội bộ mà model tạo ra trong quá trình
- E) Đánh giá theo từng nhóm về chất lượng khuyến nghị giữa các nhóm nhân khẩu học

**Đáp án: B và E.** Một quyết định có rủi ro cao, bị quản lý cần một cổng con người (B), và tính công bằng cần đánh giá phân tầng (E). Phương án A là prompt-guarantee, C là flagship-everywhere, và D là gate-everything trên một bước nội bộ rủi ro thấp.

**Q7.** Hai tháng sau khi ra mắt, điểm judge của một hệ thống trích xuất trôi dạt tăng lên trong khi khiếu nại của khách hàng tăng. Điều gì nhiều khả năng đã hỏng?

- A) Model bị nhà cung cấp âm thầm nâng cấp, làm thay đổi chất lượng trích xuất
- B) Tập dữ liệu eval quá nhỏ để cho thấy các lỗi mà khách hàng đang báo cáo
- C) Judge không còn đồng thuận với chuẩn của con người; hãy hiệu chỉnh lại nó trên các nhãn mới của con người
- D) Độ trễ tăng, nên khách hàng giờ nhận ra và báo cáo nhiều lỗi thông thường hơn

**Đáp án: C.** Điểm judge và cảm nhận của con người phân kỳ là judge drift, lỗi mà việc hiệu chỉnh sinh ra để bắt. Phương án A mâu thuẫn với một model đã được ghim, còn B và D không giải thích được sự phân kỳ.

**Q8.** Các bên liên quan của một pilot không hài lòng: hệ thống chạy được nhưng "không phải điều chúng tôi cần." Một cuộc post-mortem thấy không có tiêu chí thành công bằng văn bản, không có bản kiểm kê ràng buộc, và không có baseline của quy trình mà nó thay thế. Giai đoạn nào đã thất bại?

- A) Discovery, vì các đầu ra của nó chưa bao giờ được tạo ra
- B) Thiết kế, vì chọn sai mẫu cho công việc
- C) Giám sát, vì bỏ sót các regression về chất lượng
- D) Bàn giao, vì thiếu tài liệu vận hành

**Đáp án: A.** Cả ba tài liệu còn thiếu (tiêu chí thành công, ràng buộc, baseline) đều là đầu ra của discovery. Một hệ thống "chạy được" mà trượt nhu cầu là kết quả của việc bỏ qua discovery.

**Q9.** Một bản nháp ADR cho việc chọn thiết kế phân loại agentic ghi: "Model sẽ luôn định tuyến ticket đúng, nên không cần con người review." Ràng buộc đã nêu của giám đốc hỗ trợ là không ticket ưu tiên cao nào được định tuyến sai mà không ai nhận ra trong vòng một giờ. ADR cần sửa như thế nào?

- A) Không cần, vì quyết định và lý do của nó đều đã được ghi lại rõ ràng
- B) Xóa hoàn toàn phần hệ quả, để bản ghi quyết định ngắn gọn và dễ đọc
- C) Thay thiết kế agentic bằng workflow cố định, thứ không bao giờ định tuyến sai ticket nào
- D) Nêu tỷ lệ lỗi đo được và rủi ro còn lại, và ghi lại biện pháp giảm thiểu

**Đáp án: D.** Một ADR phải làm cho sự đánh đổi và rủi ro còn lại trở nên tường minh và giải quyết ràng buộc của bên liên quan (ví dụ một hàng đợi review cho các route ưu tiên cao với SLA một giờ), mà không nói quá chắc chắn về hành vi của model. Phương án A để lại một sự chắc chắn sai trong một tài liệu mang tính chi phối, B xóa đi phần quan trọng, và C thay đổi quyết định trong khi vấn đề nằm ở bản ghi.

**Q10.** Một đội platform muốn Claude Code của mọi kỹ sư tuân theo cùng các quy ước review và kết nối đến cùng các MCP server nội bộ. Cấu hình nằm ở đâu?

- A) `~/.claude/CLAUDE.md` của từng kỹ sư, được phân phối qua một tài liệu onboarding
- B) Một service account dùng chung mà mọi kỹ sư kế thừa settings khi đăng nhập
- C) Cấu hình dự án đã commit với secret nằm trong biến môi trường, hoặc một plugin đóng gói nó
- D) Một trang wiki ghi lại các quy ước và địa chỉ MCP server cho mọi người

**Đáp án: C.** Hành vi toàn đội nằm trong cấu hình dự án đã commit (CLAUDE.md và cấu hình MCP theo phạm vi dự án), và một plugin đóng gói nó cho nhiều repository. Phương án A phụ thuộc vào việc từng cá nhân tuân thủ mãi mãi, B là anti-pattern tài khoản dùng chung, và D vô hình đối với công cụ.

**Q11.** Một doanh nghiệp phải đảm bảo không session Claude Code nào của developer có thể gọi các tool mạng bên ngoài, trên mọi máy và trong mọi repository, và riêng biệt muốn các chuẩn viết code của công ty được áp dụng ở mọi nơi. Cặp ghép nào đúng?

- A) Lệnh cấm dưới dạng deny rule trong managed settings, và các chuẩn trong managed CLAUDE.md
- B) Cả hai trong một managed CLAUDE.md được triển khai đến mọi máy developer trong công ty
- C) Cả hai trong managed settings, do IT triển khai để không developer nào ghi đè được cả hai
- D) Lệnh cấm trong settings đã commit của từng dự án, và các chuẩn trong CLAUDE.md của từng dự án

**Đáp án: A.** Việc thực thi và hướng dẫn nằm ở các lớp khác nhau: deny rule về quyền do client thực thi, và hướng dẫn mà model tuân theo. Phương án B đặt một yêu cầu cứng vào một lớp mềm, C đặt các chuẩn dạng văn xuôi vào một cơ chế không thể diễn đạt chúng, và D chỉ bao phủ các repository áp dụng nó.

**Q12.** Sáu tháng sau khi ra mắt, eval hằng tuần của hệ thống trích xuất vẫn đạt 97%, nhưng khách hàng ở một khu vực báo cáo lỗi tăng. Tập eval được xây từ lưu lượng của tuần ra mắt và chưa bao giờ được làm mới, trong khi định dạng tài liệu của khu vực đó đã thay đổi. Điều gì đã thất bại?

- A) Model đã trôi dạt trong sáu tháng, và nên được ghim lại vào phiên bản dùng lúc ra mắt
- B) Mục tiêu độ chính xác được đặt quá thấp lúc ra mắt, nên điểm số che giấu các lỗi theo khu vực
- C) Rubric của judge đã trôi dạt và cần hiệu chỉnh lại với các mẫu mới có nhãn của con người
- D) Bảo trì eval: tập eval không còn phản ánh production; hãy làm mới nó với các định dạng mới

**Đáp án: D.** Một eval bị đóng băng từ lúc ra mắt đo quá khứ; hãy làm mới nó và thêm các định dạng mới như một slice được chấm điểm. Phương án A bịa ra sự trôi dạt trên một model đã ghim, B tinh chỉnh một con số mà phép đo không còn hỗ trợ, và C chỉ vào judge trong khi tập dữ liệu mới là thứ đã mục nát.

**Q13.** Nghĩa vụ của một công ty bảo hiểm y tế yêu cầu dữ liệu thành viên và mọi đầu vào của model phải nằm trong môi trường Google Cloud của họ, nơi các chứng nhận tuân thủ của họ nằm. Đội sản phẩm cũng muốn Anthropic host vòng lặp agent để không ai phải quản lý trạng thái session. Architect nên khuyến nghị gì?

- A) Anthropic API với Managed Agents, theo một thỏa thuận zero-data-retention
- B) Claude trên Vertex AI, với đội của công ty bảo hiểm sở hữu vòng lặp agent và trạng thái session
- C) Anthropic API, với toàn bộ dữ liệu thành viên được sao chép vào Google Cloud làm bản sao lưu
- D) Vertex AI với Managed Agents, đáp ứng đồng thời cả hai yêu cầu của công ty bảo hiểm

**Đáp án: B.** Nghĩa vụ lưu trú dữ liệu là ràng buộc bắt buộc, nên cloud surface thắng và đội chấp nhận sở hữu runtime, cũng như việc một số tính năng có thể đến muộn hơn ở đó. Phương án A nhầm lẫn lưu giữ với lưu trú, C vẫn gửi đầu vào ra ngoài ranh giới, và D giả định một runtime được host tồn tại trên surface đó và rằng không cần đánh đổi.

**Q14.** Một model mà hệ thống production của bạn đang ghim sẽ ngừng hoạt động trong năm tuần nữa. Phiên bản thay thế ứng viên vượt qua 94% bộ regression của bạn; các lỗi đều nằm trong một slice định dạng đầu ra, và hai thay đổi prompt đã sửa được một nửa trong một lần thử nhanh. Kế hoạch đúng là gì?

- A) Chuyển ngay lập tức, vì 94% bộ regression là đủ gần để phát hành
- B) Ở lại với model cũ vô thời hạn, vì nó là cái duy nhất vượt qua mọi thứ
- C) Tinh chỉnh lại prompt cho slice đang lỗi, thiết lập lại baseline cho eval, và migrate trước ngày ngừng hoạt động
- D) Chờ bản phát hành model tiếp theo, có thể sửa slice định dạng mà không cần làm gì

**Đáp án: C.** Các regression tập trung và sửa được bằng prompt, và lộ trình cho phép sửa: tinh chỉnh lại, thiết lập lại baseline, migrate đúng lịch. Phương án A phát hành các regression đã biết, B đâm vào một ngày ngừng hoạt động cứng, và D đặt cược hệ thống vào một bản phát hành có thể không đến kịp.

**Q15.** Một đội so sánh hai phiên bản prompt trên 40 trường hợp kiểm thử, mỗi trường hợp một lần chạy. Phiên bản B thắng 23 so với 17, và họ định phát hành nó. Chạy lại riêng phiên bản A trên cùng các trường hợp cho điểm số dao động 5 điểm giữa các lần chạy. Họ nên làm gì?

- A) Chạy mỗi trường hợp nhiều lần cho cả hai phiên bản, và so sánh với độ phân tán giữa các lần chạy
- B) Phát hành phiên bản B ngay, vì nó thắng trong so sánh trên cùng 40 trường hợp kiểm thử
- C) Thêm nhiều trường hợp kiểm thử vào phép so sánh, nhưng vẫn giữ một lần chạy cho mỗi trường hợp
- D) Đổi model cùng lúc, để chênh lệch giữa hai phiên bản lớn hơn

**Đáp án: A.** Chiến thắng 6 điểm nằm trong độ phân tán 5 điểm giữa các lần chạy không phải là bằng chứng; nhiều lần thử cho mỗi trường hợp tách hiệu ứng của cấu hình khỏi nhiễu. Phương án B phát hành nhiễu, C vẫn không thấy được phương sai bên trong từng trường hợp, và D thêm một biến thứ hai.

## Kế hoạch học 6 tuần

- **Tuần 1-2: baseline và bản đồ khoảng trống.** Kiểm tra xem nơi bạn làm việc có thuộc [Claude Partner Network](https://claude.com/partners) không (đăng ký cần email công ty của bạn). Đọc hướng dẫn thi khớp với ngày thi của bạn, hoàn thành khóa học chuẩn bị của Partner Academy, và đối chiếu kinh nghiệm của bạn với cả bảy domain và 39 kỹ năng một cách trung thực. Khoảng trống của hầu hết thí sinh nằm ở governance, deployment surface và thiết kế evaluation.
- **Tuần 3-4: các domain doanh nghiệp.** Đọc kỹ tài liệu nền tảng về tích hợp, triển khai cloud và đánh giá trong khi luyện các bảng phán đoán ở đây (chọn mẫu và surface, các biện pháp kiểm soát độ tin cậy, cô lập nguyên nhân gốc, migration). Chạy một thí nghiệm với nhiều lần thử cho mỗi trường hợp, hiệu chỉnh một LLM judge với nhãn của con người, và viết một ADR cùng một runbook bàn giao cho một dự án giả định.
- **Tuần 5-6: hiệu chuẩn.** Làm các bài thi thử. Với bảy domain, một điểm trung bình khá có thể che giấu một domain đang trượt, vì vậy hãy đọc bảng phân tích theo từng domain thật nghiêm khắc và luyện tập kỹ hai domain yếu nhất. Tuần cuối: đọc Phần III mỗi ngày.


## Danh sách kiểm tra trước kỳ thi

- [ ] Tôi có thể giao các bước quy trình cho Claude, một người, hoặc cả hai theo khả năng đảo ngược, mức độ rủi ro và trách nhiệm giải trình
- [ ] Tôi có thể chọn augmented, workflow, agentic hoặc Skills-based, mặc định chọn mẫu đơn giản nhất đủ dùng
- [ ] Tôi có thể tìm thành phần hỏng trước dưới một mức tải hoặc điều kiện tin cậy đã nêu
- [ ] Tôi có thể đánh giá một cách phân rã dựa trên khả năng quan sát và phục hồi lỗi
- [ ] Tôi có thể neo một khuyến nghị vào trụ cột giá trị và mức trần đã nêu
- [ ] Tôi có thể chọn deployment surface và agent runtime và nêu tên sự đánh đổi, và tôi biết ZDR không phải là lưu trú dữ liệu
- [ ] Tôi có thể chọn tier đáp ứng mọi ràng buộc quyết định và giải thích vì sao các tier khác không đạt
- [ ] Tôi có thể chẩn đoán một system prompt đặc tả thiếu sót mà không ràng buộc quá mức
- [ ] Tôi có thể khớp kỹ thuật prompting với lỗi, gồm cả thinking gốc với effort
- [ ] Tôi có thể đặt cache breakpoint theo nhịp thay đổi và dùng đóng gói dựa trên Skill
- [ ] Tôi có thể chọn context editing, memory tool hoặc compaction cho một agent chạy lâu
- [ ] Tôi có thể cắt gọn một cấu hình tool về least privilege và sửa một thiết kế xác thực
- [ ] Tôi có thể giải tỏa độ chính xác hoặc độ trễ với cái giá thấp nhất cho bên còn lại, và nêu tên monitor còn thiếu
- [ ] Tôi có thể chọn context toàn bộ kho tài liệu, RAG hoặc agentic search, và cấu hình contextual retrieval cùng fallback
- [ ] Tôi có thể chọn MCP, direct API hoặc agent-to-agent dựa trên khả năng tái sử dụng, độ trễ, bảo mật và trạng thái
- [ ] Tôi có thể làm cho retry an toàn bằng idempotency key và thêm định tuyến dự phòng
- [ ] Tôi có thể nêu tên metric còn thiếu sau một lỗi production và xây dựng eval từ kết quả kinh doanh
- [ ] Tôi có thể khắc phục thiên lệch vị trí, độ dài dòng, tự ưu ái và drift trong một LLM judge
- [ ] Tôi có thể thiết kế một phép so sánh với nhiều lần thử cho mỗi trường hợp
- [ ] Tôi có thể cô lập nguyên nhân gốc từ các trace và lập kế hoạch model migration trong một lộ trình ngừng hỗ trợ
- [ ] Tôi có thể đặt guardrail và cổng mà không chặn việc sử dụng hợp pháp
- [ ] Tôi có thể lập bản đồ bề mặt injection, xếp hạng rủi ro triển khai và chọn các biện pháp kiểm soát tuân thủ chứng minh được một nghĩa vụ
- [ ] Tôi có thể truy nguồn thiên kiến về dữ liệu, cách đặt vấn đề trong prompt hoặc thiết kế đánh giá
- [ ] Tôi có thể diễn đạt lại một cam kết không thể thực hiện, sửa một ADR và hoàn thiện một gói bàn giao
- [ ] Tôi có thể đóng gói một workflow thành plugin và quyết định managed settings thực thi những gì
- [ ] Tôi biết sáu permission mode và biện pháp kiểm soát giữ con người chịu trách nhiệm về code do AI viết
- [ ] Tôi thuộc nằm lòng mười hai cái bẫy và áp dụng chúng cho từng phương án ở các câu chọn nhiều đáp án
- [ ] Tôi đã làm ít nhất hai bài thi thử đầy đủ có tính giờ và xem lại mọi câu sai

## Tài nguyên

**Chính thức (miễn phí):**
- [Claude Certified Architect - Professional](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification) trên Anthropic Partner Academy: cả hai hướng dẫn thi (thi đến hết ngày 6 tháng 12, và từ ngày 7 tháng 12), khóa học chuẩn bị, và đăng ký
- [Tài liệu Claude Developer Platform](https://platform.claude.com/docs) và [tài liệu Claude Code](https://code.claude.com/docs)
- Các khóa học Anthropic Academy, được ánh xạ với các domain của bài thi này:
  - [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api): prompting, tool use, RAG, agent, MCP, các mẫu production
  - [Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol) và [MCP: Advanced Topics](https://anthropic.skilljar.com/model-context-protocol-advanced-topics): domain tích hợp
  - [Claude with Amazon Bedrock](https://anthropic.skilljar.com/claude-in-amazon-bedrock) và [Claude on Google Cloud](https://anthropic.skilljar.com/claude-with-google-vertex): các deployment surface đứng sau các tình huống thiết kế giải pháp
  - [Claude Code in Action](https://anthropic.skilljar.com/claude-code-in-action): domain năng suất developer và trao quyền



---

*Không liên kết với Anthropic. Chi tiết bài thi phản ánh chương trình tính đến tháng 11/2026; Partner Academy là nguồn có thẩm quyền.*
