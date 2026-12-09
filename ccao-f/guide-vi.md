# Claude Certified Associate - Foundations (CCAO-F): Hướng dẫn ôn thi đầy đủ

Một hướng dẫn chuẩn bị trọn vẹn cho chứng chỉ phi kỹ thuật của Anthropic. Phần I dạy nội dung theo chủ đề, mỗi chương ứng với một lĩnh vực thi. Phần II sắp xếp lại nội dung theo các kỹ năng chính thức để ôn tập. Phần III đề cập các đáp án bẫy, câu hỏi mẫu có lời giải và danh sách kiểm tra cuối cùng.

Các thông tin được kiểm chứng vào tháng 11 năm 2026 dựa trên hướng dẫn thi chính thức (phiên bản 1.1, có hiệu lực từ ngày 7 tháng 12 năm 2026) và các trang chương trình của Anthropic.

> **Phiên bản mà hướng dẫn này bao quát.** CCAO-F thay đổi vào ngày 7 tháng 12 năm 2026: 70 câu hỏi thay vì 60, và sáu lĩnh vực thay vì bảy. Hướng dẫn này theo sát blueprint mới. Thi vào hoặc trước ngày 6 tháng 12? Hãy đọc [Thi CCAO-F trước ngày 7 tháng 12](#thi-ccao-f-trước-ngày-7-tháng-12) trước; hầu hết nội dung ở đây vẫn áp dụng.

---

## Mục lục

- [Giới thiệu](#giới-thiệu)
- [Định dạng kỳ thi](#định-dạng-kỳ-thi)
- [Thi CCAO-F trước ngày 7 tháng 12](#thi-ccao-f-trước-ngày-7-tháng-12)
- **Phần I: Nội dung kiến thức**
  - [Chương 1: Xác định nhiệm vụ và viết prompt](#chương-1-xác-định-nhiệm-vụ-và-viết-prompt)
  - [Chương 2: Đánh giá đầu ra và kiểm soát chất lượng](#chương-2-đánh-giá-đầu-ra-và-kiểm-soát-chất-lượng)
  - [Chương 3: Lựa chọn khả năng, mô hình và ngữ cảnh](#chương-3-lựa-chọn-khả-năng-mô-hình-và-ngữ-cảnh)
  - [Chương 4: Thiết kế quy trình làm việc](#chương-4-thiết-kế-quy-trình-làm-việc)
  - [Chương 5: Projects, kiến thức, Skills và bộ nhớ](#chương-5-projects-kiến-thức-skills-và-bộ-nhớ)
  - [Chương 6: Sử dụng có trách nhiệm, bảo vệ dữ liệu và quản trị](#chương-6-sử-dụng-có-trách-nhiệm-bảo-vệ-dữ-liệu-và-quản-trị)
- **Phần II: Ghi chú các lĩnh vực thi**
  - [Cả sáu lĩnh vực](#phần-ii-ghi-chú-các-lĩnh-vực-thi)
- **Phần III: Chuẩn bị cho kỳ thi**
  - [Bậc thang chuẩn bị](#bậc-thang-chuẩn-bị)
  - [Tám đáp án bẫy](#tám-đáp-án-bẫy)
  - [Chiến lược ngày thi](#chiến-lược-ngày-thi)
  - [Câu hỏi có lời giải](#câu-hỏi-có-lời-giải)
  - [Kế hoạch học 3 tuần](#kế-hoạch-học-3-tuần)
  - [Danh sách kiểm tra trước kỳ thi](#danh-sách-kiểm-tra-trước-kỳ-thi)
  - [Tài nguyên](#tài-nguyên)

---

## Giới thiệu

CCAO-F (Claude Certified Associate - Foundations) là chứng chỉ Claude duy nhất không yêu cầu lập trình, không yêu cầu kiến thức API và không cần nền tảng kỹ thuật. Chứng chỉ xác nhận rằng một chuyên gia có thể dùng Claude như công cụ năng suất cốt lõi trong vai trò nghiệp vụ: biến mục tiêu thành các yêu cầu được đặc tả rõ ràng, đánh giá đầu ra trước khi hành động, chọn đúng khả năng và mô hình, thiết lập Claude cho công việc lặp lại, và áp dụng phán đoán về bảo vệ dữ liệu và quản trị mỗi ngày.

Đừng nhầm "phi kỹ thuật" với "dễ". Lĩnh vực nặng nhất là **đánh giá đầu ra**, và quản trị là lĩnh vực nặng thứ hai sau thiết kế quy trình làm việc. Các câu hỏi mô tả một tình huống công việc và hỏi một chuyên gia cẩn trọng sẽ làm gì tiếp theo: phát hiện một trích dẫn bịa đặt trước khi nó đến tay khách hàng, quyết định bước nào trong quy trình con người phải giữ lại, khử định danh một tập dữ liệu trước khi phân tích, hoặc truy ra nguyên nhân chất lượng giảm là do lớp cấu hình nào đã thay đổi. Những thí sinh chỉ ôn về tính năng thường vấp đúng các câu hỏi này.

**Ai nên thi:** chuyên viên phân tích nghiệp vụ, quản lý dự án, trưởng bộ phận vận hành, tư vấn viên, và các chuyên gia trong marketing, truyền thông, nhân sự và giáo dục, những người dùng claude.ai (web, desktop hoặc mobile) thường xuyên và xây dựng Projects cho công việc của mình. Anthropic khuyến nghị thường xuyên sử dụng thực tế trong công việc; không có điều kiện tiên quyết chính thức.

Hướng dẫn chính thức xây dựng mọi lĩnh vực trên **AI Fluency Framework** của Anthropic và bốn năng lực của khung này: **Delegation** (giao gì cho Claude và giữ lại gì), **Description** (đặc tả công việc), **Discernment** (đánh giá đầu ra) và **Diligence** (chịu trách nhiệm về kết quả). Nếu một câu hỏi có vẻ mơ hồ, hãy tự hỏi nó đang kiểm tra năng lực nào trong bốn năng lực này.

## Định dạng kỳ thi

| | |
|---|---|
| Số câu hỏi | 70: 60 câu tính điểm và 10 câu thử nghiệm không tính điểm mà bạn không thể phân biệt được |
| Thời lượng | 120 phút làm bài, khoảng 135 phút có mặt tại phòng thi |
| Dạng câu hỏi | Dựa trên tình huống; mỗi câu nêu rõ cần chọn bao nhiêu đáp án, và câu chọn nhiều đáp án không có điểm từng phần |
| Điểm đạt | 720 trên thang điểm quy đổi 100-1000; báo cáo điểm bổ sung tỷ lệ phần trăm đúng theo từng lĩnh vực |
| Hình thức thi | Pearson VUE, giám sát trực tuyến (OnVUE) hoặc tại trung tâm khảo thí |
| Lệ phí | $99 mỗi lần thi, thấp nhất trong chương trình |
| Đăng ký | Anthropic Partner Academy, dành cho những người làm việc tại các tổ chức thuộc Claude Partner Network (đăng nhập bằng email công ty); bạn thanh toán tại trang thanh toán của Pearson |
| Ngôn ngữ | Tiếng Anh hoặc tiếng Nhật, chọn khi đặt lịch thi |
| Đổi lịch | Miễn phí đến 1 giờ trước buổi thi OnVUE, 48 giờ trước buổi thi tại trung tâm khảo thí |
| Thi lại | Trả đủ lệ phí cho mỗi lần thi; phải chờ 14, 30 và 90 ngày sau lần trượt thứ nhất, thứ hai và thứ ba; tối đa 4 lần thi trong bất kỳ 12 tháng nào |
| Hiệu lực | 12 tháng; gia hạn miễn phí không giám sát trước khi hết hạn, phải thi lại toàn bộ có giám sát sau khi hết hạn |
| Phạm vi | claude.ai như một công cụ nghiệp vụ. Không bao gồm lập trình và API, và không có câu nào yêu cầu bạn nhớ giá, kích thước context window hoặc giới hạn tốc độ |

### Các lĩnh vực thi

| Lĩnh vực | Tỷ trọng | Số câu tính điểm (xấp xỉ) | Trọng tâm chính |
|--------|--------|-------------------|------------|
| 1. Xác định nhiệm vụ và viết prompt | 15% | ~9 | Cấu trúc prompt, sản phẩm bàn giao theo giai đoạn, chẩn đoán prompt yếu |
| 2. Đánh giá đầu ra và kiểm soát chất lượng | 20% | ~12 | Mức độ phù hợp với mục đích, hallucination, độ sâu rà soát, định dạng đầu ra |
| 3. Lựa chọn khả năng, mô hình và ngữ cảnh | 15% | ~9 | Các khả năng, cấp mô hình và mức effort, ngữ cảnh và bộ nhớ |
| 4. Thiết kế và tích hợp quy trình làm việc | 18% | ~11 | Quy trình tạo sản phẩm bàn giao, ủy quyền, quy trình lặp lại, kỳ vọng thực tế |
| 5. Cấu hình và quản lý kiến thức | 15% | ~9 | Projects, connectors, hướng dẫn lưu trữ lâu dài, cấu hình bị suy giảm |
| 6. Sử dụng có trách nhiệm, bảo vệ dữ liệu và quản trị | 17% | ~10 | Mức độ phù hợp của trường hợp sử dụng, dữ liệu nhạy cảm, chính sách và Diligence |

Không lĩnh vực nào dưới 15%, nên không thể bỏ qua lĩnh vực nào.

## Thi CCAO-F trước ngày 7 tháng 12

Các kỳ thi đến hết ngày 6 tháng 12 năm 2026 theo hướng dẫn cũ: **60 câu hỏi, tất cả đều tính điểm**, trong 120 phút, gồm bảy lĩnh vực.

| Lĩnh vực (đến ngày 6 tháng 12) | Tỷ trọng | Nằm ở đâu trong hướng dẫn này |
|---|---|---|
| Đánh giá và xác thực đầu ra | 21% | Chương 2 |
| Tích hợp quy trình làm việc và thiết kế giải pháp | 16% | Chương 4 |
| Quản trị, rủi ro và sử dụng có trách nhiệm | 15% | Chương 6 |
| Viết prompt và thực thi nhiệm vụ | 14% | Chương 1 |
| Lựa chọn sản phẩm và mô hình | 12% | Chương 3 |
| Cấu hình và quản lý kiến thức | 12% | Chương 5 |
| Xử lý sự cố và tối ưu hóa | 10% | Bảng chẩn đoán trong Chương 1 và playbook xử lý suy giảm trong Chương 5 |

Các quy tắc phán đoán giống nhau ở cả hai phiên bản. Phiên bản mới bổ sung thêm độ rộng: Skills, bộ nhớ và chat ẩn danh (incognito), phân tích bằng cách thực thi code, các mức effort, nhãn ủy quyền cho mọi bước trong quy trình, và cấu hình suy giảm theo thời gian. Ở kỳ thi cũ, những nội dung này hiếm khi xuất hiện hoặc không có, và các câu hỏi về sản phẩm tập trung vào chat, Projects, research, Artifacts, connectors và ba cấp mô hình. Với kỳ thi cũ, hãy luyện thêm việc tinh gọn một quy trình vốn đã chạy tốt: ít prompt hơn, phần bối cảnh ổn định được chuyển vào Project, một mẫu đã lưu để cả nhóm dùng lại.

---

# Phần I: Nội dung kiến thức

## Chương 1: Xác định nhiệm vụ và viết prompt

### 1.1 Prompt nghiệp vụ

Một prompt tốt nêu rõ năm thứ, cộng với bất cứ điều gì Claude mặc định không thể biết:

1. **Vai trò hoặc ngữ cảnh:** "Bạn đang giúp một quản lý dự án chuẩn bị bản cập nhật cho các bên liên quan"
2. **Nhiệm vụ:** cần tạo ra cái gì
3. **Tài liệu nguồn:** ghi chú, báo cáo hoặc dữ liệu để làm việc
4. **Ràng buộc:** đối tượng, độ dài, giọng điệu, những gì cần bỏ qua
5. **Định dạng đầu ra:** gạch đầu dòng, bảng, một trang, email

Thành phần thứ sáu là **ngữ cảnh mà Claude không có**: lịch sử khách hàng của bạn, thuật ngữ nội bộ, quyết định mà đầu ra sẽ phục vụ. Claude biết rất nhiều về thế giới và không biết gì về tổ chức của bạn trừ khi bạn nói ra.

Trước và sau, trên cùng một nhiệm vụ:

> **Yếu:** "Tóm tắt các ghi chú cuộc họp này."

> **Mạnh:** "Bạn đang giúp một quản lý dự án chuẩn bị bản cập nhật cho các bên liên quan. Hãy tóm tắt các ghi chú cuộc họp đính kèm cho ban điều hành trong năm gạch đầu dòng. Mỗi gạch đầu dòng nêu quyết định đã đưa ra, người phụ trách và hạn chót. Giọng điệu trang trọng, không dùng biệt ngữ, không đưa vào những gì chỉ được thảo luận mà chưa có quyết định. Ban điều hành đã biết dự án; họ cần biết điều gì đã thay đổi."

Mọi cải thiện trong đầu ra đều truy ngược về một trong những bổ sung đó, và đó là cách kỳ thi mong đợi bạn chẩn đoán ngược một prompt yếu.

### 1.2 Phân rã nhiệm vụ và sắp xếp trình tự

Hãy chia một sản phẩm bàn giao quá lớn hoặc quá đa dạng cho một yêu cầu thành các **prompt theo giai đoạn**, mỗi prompt tạo ra thứ bạn kiểm tra trước khi đi tiếp. Một báo cáo quý sẽ trở thành: thống nhất dàn ý, soạn từng phần từ tài liệu nguồn của nó, rồi một lượt cuối để rà soát giọng điệu và tính nhất quán. **Các điểm kiểm tra giữa các bước** là một phần của kỹ năng: một lỗi bị bắt ở giai đoạn dàn ý tốn một phút, cùng lỗi đó được phát hiện trong báo cáo hoàn chỉnh tốn cả một buổi chiều. Phân rã là đáp án được kiểm tra mỗi khi một prompt khổng lồ cho kết quả nông hoặc không đầy đủ. Với công việc nhiều bước lặp lại, các giai đoạn có thể được đặt trong một Project (Chương 5).

Chiến lược cũng thay đổi theo loại nhiệm vụ:

| Loại nhiệm vụ | Điều chỉnh prompt để |
|-----------|---------------------|
| Phân tích | Cung cấp dữ liệu, nêu tiêu chí cần cân nhắc, yêu cầu lập luận trước khi kết luận |
| Nghiên cứu | Dùng research cho thông tin cập nhật và yêu cầu các nguồn bạn có thể kiểm tra |
| Soạn thảo | Chỉ rõ đối tượng, giọng điệu, độ dài và định dạng; chia sẻ một ví dụ về sản phẩm tốt |
| Động não (brainstorming) | Yêu cầu số lượng và sự đa dạng trước, đánh giá và thu hẹp ở bước thứ hai |

### 1.3 Chẩn đoán một prompt yếu

Hãy chẩn đoán trước khi sửa. Hướng dẫn chính thức nêu tên bốn khoảng trống đặc tả, và mỗi khoảng trống có một cách khắc phục đầu tiên:

| Triệu chứng | Khoảng trống đặc tả | Cách khắc phục đầu tiên |
|---------|------------------|-----------|
| Đầu ra chung chung, phù hợp với công ty nào cũng được | Thiếu ngữ cảnh | Thêm đối tượng, tài liệu nguồn và một ví dụ về đầu ra tốt |
| Hai lần chạy hiểu yêu cầu theo hai cách khác nhau | Chỉ dẫn mơ hồ | Nói chính xác cần tạo gì và bỏ gì |
| Quá dài, sai giọng điệu, hoặc mỗi lần một cấu trúc khác | Thiếu ràng buộc | Nêu độ dài, giọng điệu và cấu trúc, hoặc đưa một mẫu cụ thể |
| Nhận một danh sách dữ kiện trong khi bạn cần các phương án | Sai chiến lược cho loại nhiệm vụ | Đổi chiến lược: brainstorming, phân tích, soạn thảo hoặc nghiên cứu |
| Chỉ dẫn bị bỏ qua về cuối một cuộc chat dài | Lịch sử hội thoại đã trở thành nhiễu | Bắt đầu lại với một bản tóm tắt; chuyển các quy tắc cố định vào Project |
| Một nửa yêu cầu nhiều phần bị bỏ qua | Quá nhiều yêu cầu trong một prompt | Phân rã và chạy các bước theo trình tự |

Sau đó chọn cách xử lý:

- **Lặp lại (iterate)** khi đầu ra gần đạt: đưa phản hồi cụ thể ("cắt xuống còn một nửa độ dài, làm giọng điệu thẳng hơn, giữ lại ba số liệu thống kê"). Tạo lại rồi hy vọng không cho Claude điều gì để hành động.
- **Bắt đầu lại (restart)** khi cuộc hội thoại đã lệch hướng hoặc đầy các bản nháp bị bỏ dở.
- **Đổi cách tiếp cận** khi nhiệm vụ cần một khả năng khác hoặc một quy trình theo giai đoạn.

Và chỉ thay đổi **một thứ mỗi lần**. Nếu bạn đổi prompt, mô hình và kiến thức cùng lúc, bạn sẽ không biết thay đổi nào có tác dụng.

## Chương 2: Đánh giá đầu ra và kiểm soát chất lượng

Lĩnh vực nặng nhất, và một thói quen nằm bên dưới nó: **mọi đầu ra đều là bản nháp phải giành được sự tin cậy trước khi rời khỏi màn hình của bạn.** Hướng dẫn chính thức yêu cầu bạn phân loại một đầu ra là **sẵn sàng sử dụng**, **cần chỉnh sửa**, hoặc **cần con người sửa lại**, được đánh giá dựa trên yêu cầu, tài liệu nguồn hoặc chuẩn mực nghề nghiệp: độ chính xác, tính đầy đủ, mức độ liên quan và sự phù hợp với mục đích.

### 2.1 Hallucination trông như thế nào

Hallucination là một phát biểu tự tin, nghe hợp lý nhưng sai hoặc không có căn cứ. Kỳ thi mong đợi bạn nhận ra chỉ từ các triệu chứng:

- **Số liệu, ngày tháng hoặc thống kê rất cụ thể nhưng không có nguồn.** Sự chính xác thể hiện sự tự tin và không nói lên điều gì về độ đúng.
- **Trích dẫn nghiên cứu, ấn phẩm hoặc câu nói có tên mà bạn chưa kiểm tra.** Các trích dẫn bịa đặt đọc giống hệt trích dẫn thật cho đến khi bạn tra cứu.
- **Chi tiết vượt ngoài tài liệu bạn cung cấp.** Nếu bản tóm tắt một báo cáo nhắc đến các số liệu mà báo cáo không hề chứa, thì Claude đã tự lấp chỗ trống.
- **Mức độ tự tin đồng đều trên mọi phát biểu.** Những phỏng đoán yếu nhất đến với cùng giọng điệu trôi chảy như các dữ kiện đã được xác lập.
- **Mâu thuẫn và thiên kiến:** số liệu không khớp giữa các phần, phân tích một chiều, hoặc hai người được mô tả bằng ngôn ngữ khác nhau cho cùng một mức hiệu suất.

Một ví dụ có lời giải, theo dạng mà kỳ thi sử dụng. Bạn đính kèm đoạn trích này từ một báo cáo quý:

> Q2 revenue was $4.2M, up from Q1. The Enterprise segment led growth. We closed 14 new enterprise accounts during the quarter.

Bản tóm tắt của Claude:

> Revenue grew 18% quarter-over-quarter to $4.2M, driven by the Enterprise segment, which closed 14 new accounts including two Fortune 500 logos. According to a Gartner study, this growth rate places the company in the top decile of its peer group.

Ba hallucination, mỗi cái khớp với một dấu hiệu cảnh báo: **"18%"** là con số mà nguồn không hề nêu (nguồn chỉ nói "up from Q1"), **"two Fortune 500 logos"** vượt ngoài tài liệu, và **nghiên cứu của Gartner** là một trích dẫn mà bạn sẽ không tìm thấy. Con số doanh thu, phân khúc và số lượng tài khoản thì có căn cứ. Giọng điệu giống hệt nhau trên cả sáu phát biểu, đó là lý do giọng điệu không bao giờ có thể là bộ lọc.

### 2.2 Xác minh

Hãy đối chiếu mọi tên, con số, ngày tháng và câu trích với nguồn gốc hoặc một tài liệu tham chiếu có thẩm quyền, và loại bỏ hoặc đánh dấu bất cứ điều gì bạn không thể xác nhận. Hai quy tắc mà kỳ thi hay dựa vào:

- **Yêu cầu Claude xác nhận đầu ra của chính nó không phải là xác minh độc lập.** Bạn có thể yêu cầu Claude chỉ ra đoạn hỗ trợ một nhận định, nhưng sau đó hãy tự đọc đoạn đó.
- **Trích dẫn không chứng minh được gì cho đến khi được kiểm tra.** Sự hiện diện của chúng khiến đầu ra trông đáng tin mà không làm nó đáng tin.

Hãy để ý cả thiên kiến lẫn sai sót: phân tích một chiều, ví dụ rập khuôn và thiếu các phản biện cũng là những thất bại trong đánh giá.

### 2.3 Độ sâu rà soát và chuyển cấp

Mức độ rà soát kỹ đến đâu phụ thuộc vào hai điều: **hậu quả của một lỗi** và **đầu ra sẽ đi đâu**. Một buổi brainstorming nội bộ có thể dùng sau khi đọc lướt. Những loại sau cần một người có chuyên môn xác minh, sửa hoặc chuyển cấp trước khi sử dụng:

- bất cứ thứ gì hướng ra bên ngoài (email gửi khách hàng, nội dung xuất bản, tài liệu báo chí)
- bất cứ thứ gì có hậu quả pháp lý, tài chính, y tế hoặc hợp đồng
- bất cứ thứ gì đưa vào quyết định về con người (tuyển dụng, đánh giá hiệu suất, chọn nhà cung cấp)
- bất cứ thứ gì trong quy trình chịu quy định pháp lý

Bạn vẫn chịu trách nhiệm về mọi thứ bạn chuyển giao, dù trông nó tốt đến đâu.

### 2.4 Điều chỉnh đầu ra và chọn định dạng

Một đầu ra thô hiếm khi là sản phẩm bàn giao. Hãy chỉnh sửa và điều chỉnh nó cho phù hợp với đối tượng và kênh, và chọn định dạng theo việc sẽ xảy ra tiếp theo:

| Định dạng | Phù hợp với |
|--------|------|
| Phản hồi trực tiếp trong chat (inline) | Một câu trả lời nhanh hoặc bản tóm tắt ngắn bạn chỉ đọc một lần |
| Artifact | Một tài liệu, bảng hoặc trang bạn sẽ chỉnh sửa, xuất và chia sẻ |
| Dữ liệu có cấu trúc | Đầu ra mà ai đó sẽ sắp xếp, so sánh hoặc đưa vào một bước khác |
| Kết quả thực thi bằng code | Tổng, tỷ lệ phần trăm và dự báo phải chính xác |
| Tài liệu do Skill tạo ra | Một sản phẩm bàn giao phải tuân theo định dạng hoặc mẫu của nhóm |

Dòng thực thi bằng code rất quan trọng: phép tính viết ra bằng văn xuôi chỉ là ước lượng. Khi số liệu phải chính xác, hãy để Claude tính bằng code execution trên dữ liệu, và vẫn kiểm tra tính hợp lý của bất cứ thứ gì rời khỏi tổ chức.

## Chương 3: Lựa chọn khả năng, mô hình và ngữ cảnh

### 3.1 Lựa chọn khả năng

| Khả năng | Là gì | Dùng khi |
|------------|-----------|-------------------|
| Chat | Một cuộc hội thoại đơn lẻ | Một câu hỏi một lần hoặc bản nháp nhanh, không cần thiết lập đã lưu |
| Projects | Một không gian làm việc có hướng dẫn, kiến thức, Skills và bộ nhớ riêng | Cùng một ngữ cảnh, tài liệu hoặc tiêu chuẩn lặp lại qua nhiều phiên |
| Artifacts | Một bảng bên cạnh chứa sản phẩm bàn giao độc lập, có thể chỉnh sửa | Một tài liệu hoặc bảng cần tinh chỉnh qua nhiều vòng và chia sẻ |
| Research | Claude tìm kiếm nhiều nguồn và trả về một báo cáo có trích dẫn | Bạn cần thông tin hiện hành, có thể kiểm chứng |
| Phân tích bằng code execution | Claude viết và chạy code trên các tệp bạn tải lên | Bạn phải phân tích một tệp dữ liệu hoặc tính ra số liệu chính xác |
| Skills | Hướng dẫn và mẫu được đóng gói mà Claude áp dụng khi phù hợp | Một quy trình hoặc định dạng cần được áp dụng giống nhau mọi lần |
| Connectors | Liên kết đến các nguồn như Google Drive, Gmail và lịch | Tài liệu nằm trong các công cụ đó và thay đổi thường xuyên |
| Memory | Ngữ cảnh Claude mang theo từ các cuộc chat trước | Bối cảnh cần đi theo bạn mà không phải dán lại |

Nhiều tình huống cần một **sự kết hợp**: một Project với một connector và một Skill, cộng với code execution cho các số liệu. Hãy chọn những gì nhiệm vụ cần và bỏ phần còn lại; nhiều khả năng hơn không phải là câu trả lời tốt hơn.

### 3.2 Lựa chọn mô hình và mức effort

| Mô hình | Tối ưu cho | Chọn khi |
|-------|--------------|-------------|
| Haiku | Tốc độ và chi phí thấp | Các nhiệm vụ nhanh, xác định rõ với khối lượng lớn: định dạng lại, tóm tắt ngắn, phân loại sơ bộ |
| Sonnet | Cân bằng giữa chất lượng, tốc độ và chi phí | Mặc định hằng ngày: soạn thảo, phân tích báo cáo, tổng hợp ghi chú |
| Opus | Suy luận sâu nhất, chất lượng cao nhất | Công việc phức tạp, rủi ro cao: chiến lược nhiều tài liệu, kế hoạch mà một lỗi sẽ tốn kém |

**Effort** hoạt động theo cách tương tự: effort cao hơn nghĩa là suy nghĩ nhiều hơn trước khi trả lời, điều này giúp ích cho các vấn đề khó và làm chậm các vấn đề đơn giản. Hãy khớp cấp mô hình và mức effort với độ phức tạp và mức rủi ro của nhiệm vụ, và nhận ra khi nào lựa chọn nhanh hơn, rẻ hơn là đúng. Thiết lập mạnh nhất cho mọi nhiệm vụ là một đáp án sai lặp đi lặp lại, và kỳ thi yêu cầu bạn **bảo vệ** một lựa chọn trước các phương án khác, nên hãy biết vì sao các phương án còn lại thua. Nâng cấp mô hình không thể khắc phục việc thiếu ngữ cảnh hoặc kiến thức lỗi thời; nó chỉ thay đổi chất lượng suy luận.

### 3.3 Quản lý ngữ cảnh và bộ nhớ

Context window là lượng hội thoại và tài liệu đính kèm mà Claude có thể xem xét cùng lúc, và các phiên dài làm nó bị quá tải. Bốn việc cần làm:

- **Bắt đầu lại (restart)** một cuộc chat mới khi cuộc hội thoại dài bị lệch hướng hoặc bỏ qua chỉ dẫn.
- **Tóm tắt (summarize)** các quyết định đến nay và mang bản tóm tắt sang cuộc chat mới.
- **Lưu trữ lâu dài (persist)** tài liệu tham chiếu bền vững vào một Project, để không cuộc hội thoại đơn lẻ nào phải chứa nó.
- **Dựa vào bộ nhớ (memory)** cho bối cảnh cần đi theo bạn qua các cuộc chat.

Bộ nhớ cần được bảo trì. Hãy **xem lại** những gì Claude nhớ, **chỉnh sửa hoặc xóa** các ký ức sai hoặc lỗi thời, và giữ các công việc không liên quan tách biệt (mỗi Project có bộ nhớ riêng). Với công việc cần nằm hoàn toàn ngoài lịch sử và bộ nhớ của bạn, hãy dùng **chat ẩn danh (incognito)**. Hãy biết giới hạn của nó: incognito kiểm soát những gì được *lưu giữ*. Bất cứ thứ gì bạn đã gõ hoặc tải lên trong đó vẫn đã được chia sẻ.

## Chương 4: Thiết kế quy trình làm việc

### 4.1 Sản phẩm bàn giao đầu-cuối

Các câu hỏi thiết kế bắt đầu từ yêu cầu: sản phẩm bàn giao, đối tượng, tài liệu nguồn, ngưỡng chất lượng và hạn chót. Một câu trả lời nhảy thẳng vào viết prompt mà không xác định nhiệm vụ là sai ở cấp độ này. Một sản phẩm nghiên cứu hoặc lập kế hoạch hoàn chỉnh sau đó đi qua các giai đoạn mà Claude hỗ trợ: yêu cầu, nghiên cứu với các nguồn có trích dẫn, phân tích dữ liệu bằng code execution, và tổng hợp thành một kế hoạch mà ai đó có thể hành động, với các lần kiểm tra của bạn giữa các giai đoạn.

| Phù hợp tốt | Phù hợp kém |
|-----------|----------|
| Bản nháp đầu tiên của email, bản tóm lược, báo cáo, kế hoạch | Thẩm quyền cuối cùng về độ chính xác của dữ kiện |
| Tóm tắt cuộc họp, tài liệu dài, nghiên cứu | Các quyết định đòi hỏi trách nhiệm giải trình của con người (tuyển dụng, pháp lý, chi tiêu) |
| Định dạng lại và tái sử dụng nội dung qua các kênh | Số liệu chính xác được ước lượng bằng văn xuôi thay vì tính bằng code execution |
| Brainstorming các phương án, góc nhìn, phản biện | Sự kiện hiện tại và dữ liệu thời gian thực, trừ khi research hoặc một connector làm căn cứ cho chúng |

### 4.2 Ủy quyền: ai làm từng bước?

Năng lực Delegation đưa ra bốn tiêu chí cho mọi bước của một quy trình: **khả năng đảo ngược**, **mức độ rủi ro**, nhu cầu về **phán đoán hoặc sự đồng cảm của con người**, và **trách nhiệm giải trình**. Mỗi bước nhận một trong ba nhãn:

| Phân công | Dùng khi | Ví dụ |
|------------|----------|---------|
| AI thực hiện | Dễ đảo ngược, rủi ro thấp, không cần phán đoán hoặc đồng cảm | Tổng hợp các cập nhật của nhóm thành bản nháp đầu tiên |
| Con người rà soát | Claude làm tốt, nhưng lỗi sẽ gây hậu quả | Một email khách hàng do Claude soạn và một người kiểm tra trước khi gửi |
| Con người giữ lại | Không thể đảo ngược, rủi ro cao, cần sự đồng cảm hoặc một người chịu trách nhiệm có tên | Thông báo cho nhân viên về việc cắt giảm nhân sự, phê duyệt chi tiêu, quyết định tuyển dụng |

**Ủy quyền quá mức (over-delegation)** là một lỗi thường được kiểm tra: Claude gửi, quyết định hoặc phê duyệt một bước có hệ quả mà không ai kiểm tra. Một thiết kế lại quy trình giao một bước "con người giữ lại" cho Claude là sai, dù trông hiệu quả đến đâu.

### 4.3 Quy trình lặp lại

Một công việc định kỳ làm bằng cách gõ lại prompt sẽ cho kết quả khác nhau mỗi tuần và chết khi người phụ trách nghỉ phép. Hãy biến nó thành một thiết lập: một **Project** cho ngữ cảnh cố định, một **Skill** cho quy trình và định dạng, một **connector** cho các nguồn thay đổi, và **các bước thực thi bằng code** cho các con số. Các phép thử của một quy trình lặp lại tốt là tính nhất quán giữa các lần chạy và giữa những người dùng, và liệu một đồng nghiệp có thể tiếp quản nó sau khi bàn giao mà không cần hỏi bạn nó hoạt động thế nào.

### 4.4 Truyền đạt năng lực

Các bên liên quan mới làm quen với AI cần một bức tranh trung thực. Hãy kết hợp một kết quả cụ thể ("tiết kiệm khoảng ba giờ mỗi tuần cho việc tóm tắt cuộc họp") với một giới hạn trung thực ("đầu ra có thể chứa lỗi, nên một người rà soát mọi thứ hướng ra bên ngoài"), và nói rõ sự giám sát nào của con người vẫn được giữ. **Nói quá** tạo ra sự thất vọng và lạm dụng; **nói giảm** làm mất một trường hợp sử dụng đúng đắn. Cả hai đều là đáp án sai. Và hãy **thử nghiệm (pilot) trước khi triển khai**: một quy trình, được đo trước và sau, rồi mới mở rộng. Áp dụng ồ ạt đồng loạt thua một đợt pilot có đo lường.

## Chương 5: Projects, kiến thức, Skills và bộ nhớ

### 5.1 Cấu hình một Project

Một Project có bốn phần có thể cấu hình:

- **Instructions (hướng dẫn):** chỉ dẫn cố định cho mọi cuộc chat (vai trò, giọng điệu, định dạng bắt buộc)
- **Knowledge (kiến thức):** các tài liệu được tải lên hoặc kết nối mà Claude dựa vào
- **Skills:** các quy trình và mẫu đóng gói được áp dụng giống nhau mọi lần
- **Scoped memory (bộ nhớ theo phạm vi):** những gì Claude ghi nhớ trong Project đó

Câu hỏi kinh điển là biết một yêu cầu thuộc về lớp nào:

| Bạn muốn... | Đặt vào |
|----------------|-----------|
| Áp dụng một quy tắc về giọng điệu, vai trò hoặc định dạng cho mọi cuộc chat | Project instructions |
| Cung cấp tài liệu tham chiếu cho mọi cuộc chat | Project knowledge |
| Áp dụng một quy trình từng bước hoặc một mẫu tài liệu giống nhau mọi lần | Một Skill |
| Đưa các chi tiết chỉ quan trọng với nhiệm vụ hôm nay | Prompt riêng lẻ |
| Dùng các tệp hoặc email thay đổi thường xuyên | Một connector (Google Drive, Gmail) |
| Giữ ngữ cảnh của khách hàng này tách khỏi khách hàng khác | Các Project riêng biệt, mỗi Project có bộ nhớ riêng |

### 5.2 Hướng dẫn lưu trữ lâu dài

Hướng dẫn lưu trữ lâu dài chứa những gì phải luôn đồng nhất; prompt theo từng yêu cầu chứa những gì thay đổi. Project instructions tốt dự đoán trước các trường hợp sử dụng và ràng buộc mà nhóm sẽ gặp, để đầu ra luôn nhất quán mà không cần mỗi người nhắc lại các quy tắc. Một ví dụ cho không gian nội dung của một nhóm marketing:

> You are a content editor for Meridian Software's marketing team. In every chat:
> - Follow the brand voice guide in Project knowledge; flag any request that conflicts with it
> - Audience is IT decision-makers; avoid consumer-marketing tone
> - All statistics must come from the attached fact sheet; if a claim is not there, say so instead of estimating
> - Default deliverable format: headline options first, then body copy, then a three-line summary for approvals

Vai trò cố định, tiêu chuẩn, một rào chắn chống số liệu bịa đặt, và một định dạng mặc định. Các tài liệu mà những hướng dẫn đó nhắc đến (hướng dẫn giọng thương hiệu, bảng dữ kiện) nằm trong knowledge; bản brief chiến dịch của hôm nay được đưa vào chat.

### 5.3 Tải lên so với connectors

Một **bản tải lên (upload)** là một ảnh chụp cố định do bạn tuyển chọn: ổn định, được kiểm soát, và lỗi thời ngay ngày nguồn thay đổi. Một **connector** luôn cập nhật nhưng có thể kéo theo nhiễu. Dù theo cách nào, hãy giữ kiến thức **cập nhật, liên quan và gọn gàng**: hai phiên bản của một bảng giá trong cùng một Project cuối cùng sẽ cho ra một câu trả lời từ phiên bản sai.

### 5.4 Khi một thiết lập đang chạy tốt trở nên tệ hơn

Một cấu hình từng cho ra kết quả tốt trong nhiều tháng vẫn có thể suy giảm. Hãy tìm ra lớp đã thay đổi trước khi bạn thay đổi bất cứ điều gì:

| Triệu chứng | Lớp nhiều khả năng gây ra | Cách khắc phục |
|---------|-------------|-----|
| Trích dẫn một bảng giá đã ngừng sử dụng hoặc tên sản phẩm cũ | Kiến thức lỗi thời | Thay thế hoặc xóa tài liệu đã lỗi thời |
| Dùng thuật ngữ hoặc chi tiết của khách hàng khác | Bộ nhớ tích lũy qua nhiều luồng công việc | Xóa các ký ức đó và tách các luồng công việc |
| Định dạng thay đổi sau khi cập nhật mẫu | Phiên bản Skill | Kiểm tra và sửa phiên bản Skill mà Project đang dùng |
| Các quy tắc được áp dụng không nhất quán sau một lần chỉnh sửa | Instructions | Xem lại thay đổi chỉ dẫn gần đây |

Việc viết lại các chỉ dẫn mà không ai chỉnh sửa, hoặc chuyển sang một mô hình mạnh hơn, không thể giải thích sự suy giảm đột ngột của một thiết lập từng chạy tốt. Và nếu bạn đã thay đổi ba thứ cùng lúc và chất lượng giảm, hãy hoàn tác chúng rồi thay đổi từng thứ một.

## Chương 6: Sử dụng có trách nhiệm, bảo vệ dữ liệu và quản trị

Một thói quen chi phối phần lớn lĩnh vực này: **kiểm tra chính sách trước khi dán.** Khi không chắc dữ liệu có nhạy cảm hay không, hãy coi nó là nhạy cảm.

### 6.1 Trường hợp sử dụng này có phù hợp không?

Hãy phân loại một trường hợp sử dụng được đề xuất là **phù hợp**, **phù hợp với các biện pháp bảo vệ**, hoặc **không phù hợp**, và ghi lại lý do. Các tiêu chí:

- **Mức độ phù hợp của nhiệm vụ:** đây có phải là việc Claude làm đáng tin cậy không?
- **Giới hạn ủy quyền:** nó có giao cho Claude một quyết định thuộc loại "con người giữ lại" không?
- **Mức độ tin cậy đối với Skills và connectors của bên thứ ba:** ai xây dựng nó, và nó có thể truy cập những gì? Hãy thẩm định chúng như mọi phần mềm chạm vào dữ liệu công ty.
- **Anthropic Usage Policy:** một số cách sử dụng bị cấm dù chính sách nội bộ của bạn nói gì.

### 6.2 Bảo vệ dữ liệu trong thực tế

| Lĩnh vực | Nên | Không nên |
|------|----|-------|
| Độ nhạy cảm của dữ liệu | Kiểm tra chính sách AI và phân loại dữ liệu của tổ chức trước khi chia sẻ | Dán hồ sơ khách hàng, dữ liệu tài chính hoặc bí mật kinh doanh cho tiện |
| Dữ liệu cá nhân | Khử định danh trước: xóa tên và địa chỉ, thay định danh bằng mã, rà soát các trường văn bản tự do | Tải lên dữ liệu có thể nhận diện rồi yêu cầu Claude ẩn danh hóa sau đó |
| Phân tích bằng code execution | Chuẩn bị tập dữ liệu theo chính sách trước khi tải lên | Coi một bảng tính an toàn hơn một tài liệu vì nó "chỉ là con số" |
| Incognito và bộ nhớ | Dùng chat incognito và các cài đặt bộ nhớ để kiểm soát những gì được lưu giữ | Coi incognito là sự cho phép chia sẻ những gì chính sách cấm |
| Sử dụng phù hợp | Soạn thảo, tóm tắt, phân tích và brainstorming kèm rà soát | Để Claude là người ra quyết định duy nhất về các vấn đề tuyển dụng, pháp lý hoặc y tế |
| Tính minh bạch | Tuân theo quy tắc của tổ chức về việc công bố sự hỗ trợ của AI | Trình bày sản phẩm do AI tạo ra như đã được xác minh độc lập khi thực tế không phải vậy |

Các trường văn bản tự do xứng đáng có một dòng riêng: nhận xét phỏng vấn thôi việc, phiếu hỗ trợ và ghi chú cuộc họp chứa tên và chi tiết nhận dạng mà việc kiểm tra theo từng cột bỏ sót.

### 6.3 Chính sách, đạo đức và Diligence

Khi việc sử dụng đi sai, hãy gọi tên khoảng trống trước khi chọn cách khắc phục:

- **Khoảng trống chính sách:** không có quy tắc nào bao quát tình huống (một connector mới, một loại dữ liệu mới). Hãy sửa chính sách, và trong thời gian chờ hãy chuyển cấp cho người sở hữu chính sách.
- **Khoảng trống đào tạo:** quy tắc đã có nhưng mọi người bỏ sót. Hãy sửa đào tạo, không phải chính sách.

Các rủi ro đạo đức bao gồm **thiên kiến** (đối xử khác biệt trong các đầu ra về con người) và **thất bại về minh bạch** (công việc có AI hỗ trợ được trình bày như độc lập). **Diligence** nghĩa là bạn chịu trách nhiệm về công việc có AI hỗ trợ: bỏ qua các bước kiểm tra mà mức độ rủi ro đòi hỏi là một sai sót về Diligence, bất kể công cụ đã tạo ra gì.

Hai quy tắc quyết định bao quát hầu hết các tình huống: nếu một đầu ra ảnh hưởng đến **quyền lợi, tiền bạc, sức khỏe hoặc vị thế pháp lý** của con người, một người có chuyên môn nắm quyết định cuối cùng. Nếu dữ liệu sẽ gây hại khi bị **rò rỉ**, việc kiểm tra chính sách phải đi trước mọi lợi ích về năng suất.

---

# Phần II: Ghi chú các lĩnh vực thi

## Lĩnh vực 1: Xác định nhiệm vụ và viết prompt (15%)

**Kỹ năng được kiểm tra:** Xây dựng prompt; Phân rã nhiệm vụ và sắp xếp trình tự; Chẩn đoán và lặp lại prompt.

**Cần biết:** prompt năm phần cộng với ngữ cảnh mà Claude không có; các điều kiện kích hoạt việc phân rã và các điểm kiểm tra; chiến lược theo loại nhiệm vụ; bốn khoảng trống đặc tả (thiếu ngữ cảnh, chỉ dẫn mơ hồ, thiếu ràng buộc, sai chiến lược).

**Cần làm được:** viết lại "tóm tắt cái này" thành một prompt hoàn chỉnh; chia một sản phẩm bàn giao lớn thành các giai đoạn với kiểm tra giữa các bước; quy một đầu ra yếu về khoảng trống của nó và chọn lặp lại, bắt đầu lại hoặc đổi cách tiếp cận.

**Anti-pattern:** một prompt khổng lồ; tạo lại rồi hy vọng; thay đổi nhiều biến cùng lúc.

## Lĩnh vực 2: Đánh giá đầu ra và kiểm soát chất lượng (20%)

**Kỹ năng được kiểm tra:** Đánh giá đầu ra và sự phù hợp với mục đích; Phát hiện và xác minh hallucination; Độ sâu rà soát và chuyển cấp; Điều chỉnh đầu ra và chọn định dạng.

**Cần biết:** năm dấu hiệu cảnh báo; cách phân loại sẵn sàng / cần chỉnh sửa / cần con người sửa; danh sách bắt buộc rà soát; năm định dạng đầu ra, gồm kết quả thực thi bằng code cho số liệu chính xác và tài liệu do Skill tạo ra.

**Cần làm được:** nhận ra một trích dẫn bịa đặt hoặc con số không có căn cứ từ các triệu chứng; xác minh dựa trên nguồn chứ không dựa vào Claude; đặt độ sâu rà soát từ hậu quả của một lỗi và nơi đến của đầu ra.

**Anti-pattern:** tin vào sự trôi chảy hoặc sự hiện diện của trích dẫn; yêu cầu Claude tự xác nhận; xóa mọi chi tiết cụ thể thay vì xác minh chúng.

## Lĩnh vực 3: Lựa chọn khả năng, mô hình và ngữ cảnh (15%)

**Kỹ năng được kiểm tra:** Lựa chọn khả năng; Lựa chọn mô hình và mức effort; Quản lý ngữ cảnh và bộ nhớ.

**Cần biết:** tám điều kiện kích hoạt khả năng; ba cấp mô hình và điều effort thay đổi; bốn thao tác với ngữ cảnh (bắt đầu lại, tóm tắt, lưu trữ lâu dài, dựa vào bộ nhớ); incognito làm gì và không làm gì.

**Cần làm được:** chọn tổ hợp khả năng mà một tình huống cần; bảo vệ lựa chọn cấp mô hình và effort trước các phương án khác; giữ bộ nhớ sạch bằng cách xem lại, chỉnh sửa và xóa.

**Anti-pattern:** thiết lập mạnh nhất ở mọi nơi; dựng lại ngữ cảnh bằng tay mỗi phiên; để các ký ức lỗi thời dẫn dắt công việc mới.

## Lĩnh vực 4: Thiết kế và tích hợp quy trình làm việc (18%)

**Kỹ năng được kiểm tra:** Quy trình tạo sản phẩm bàn giao đầu-cuối; Ủy quyền và thiết kế lại quy trình; Thiết kế quy trình lặp lại; Truyền đạt năng lực.

**Cần biết:** bảng phù hợp tốt / phù hợp kém; bốn tiêu chí ủy quyền và ba nhãn; điều làm một quy trình lặp lại được và sẵn sàng bàn giao; cách trình bày với các bên liên quan gồm giá trị cộng giới hạn; pilot rồi mới mở rộng.

**Cần làm được:** xác định yêu cầu trước khi viết prompt; gán nhãn cho từng bước là AI thực hiện, con người rà soát hoặc con người giữ lại; nhận ra ủy quyền quá mức; biến một công việc định kỳ làm thủ công thành một thiết lập gồm Project, Skill, connector và thực thi bằng code.

**Anti-pattern:** Claude là thẩm quyền cuối cùng về dữ kiện; Claude phê duyệt hoặc gửi đầu ra có hệ quả mà không kiểm tra; triển khai ồ ạt đồng loạt; nói quá hoặc nói giảm năng lực.

## Lĩnh vực 5: Cấu hình và quản lý kiến thức (15%)

**Kỹ năng được kiểm tra:** Cấu hình Project; Quản lý connector và kiến thức; Thiết kế hướng dẫn lưu trữ lâu dài; Vòng đời cấu hình và sự suy giảm.

**Cần biết:** instructions so với knowledge so với Skill so với prompt so với connector; sự đánh đổi giữa tải lên và connector; các Project riêng cho các luồng công việc riêng; playbook xử lý suy giảm.

**Cần làm được:** đặt bất kỳ yêu cầu nào vào đúng lớp của nó; giữ kiến thức cập nhật và gọn gàng; truy một sự giảm chất lượng về kiến thức lỗi thời, bộ nhớ tích lũy, phiên bản Skill hoặc một lần chỉnh sửa chỉ dẫn.

**Anti-pattern:** các quy tắc cố định bị gõ lại ở mỗi cuộc chat; tải lên tĩnh các nguồn thay đổi nhanh; viết lại các chỉ dẫn không đổi hoặc nâng cấp mô hình để sửa một tài liệu lỗi thời.

## Lĩnh vực 6: Sử dụng có trách nhiệm, bảo vệ dữ liệu và quản trị (17%)

**Kỹ năng được kiểm tra:** Mức độ phù hợp của trường hợp sử dụng; Bảo vệ dữ liệu trong thực tế; Chính sách, đạo đức và Diligence.

**Cần biết:** cách phân loại ba mức cho trường hợp sử dụng và bốn tiêu chí của nó; ma trận nên / không nên; các bước khử định danh, bao gồm các trường văn bản tự do; khoảng trống chính sách so với khoảng trống đào tạo; hai quy tắc quyết định.

**Cần làm được:** khử định danh một tập dữ liệu trước khi tải lên; thẩm định một Skill hoặc connector của bên thứ ba; chuyển cấp một trường hợp mà chính sách không bao quát; chọn hành động khắc phục đóng được khoảng trống bạn đã xác định.

**Anti-pattern:** dán trước, hỏi sau; ẩn danh hóa sau khi tải lên; incognito làm cho nó an toàn; Claude là người ra quyết định duy nhất; trình bày sản phẩm AI như đã được xác minh độc lập.

---

# Phần III: Chuẩn bị cho kỳ thi

## Bậc thang chuẩn bị

Hai lớp, theo thứ tự. Mỗi lớp xây trên lớp trước, và các lớp miễn phí đưa bạn đi xa đáng ngạc nhiên. Anthropic đã ngừng đề thi thử chính thức khi các kỳ thi chuyển sang Pearson VUE; ba câu hỏi mẫu trong hướng dẫn thi chính thức là những gì còn lại.

| Bước | Tài nguyên | Chi phí |
|------|----------|------|
| 1. Học từ vựng | Hướng dẫn thi chính thức và các khóa học chuẩn bị của Partner Academy, cùng các [khóa học Anthropic Academy](https://anthropic.skilljar.com/) được liệt kê trong phần Tài nguyên | Miễn phí |
| 2. Tìm đến nguồn gốc | Trung tâm trợ giúp claude.ai (Projects, Skills, research, phân tích bằng code execution, connectors, bộ nhớ và incognito) và Anthropic Usage Policy | Miễn phí |


## Tám đáp án bẫy

| Bẫy | Vì sao thất bại |
|------|-------------|
| Tin-vào-đầu-ra | Sự trôi chảy và trích dẫn không phải là xác minh; đầu ra có hệ quả phải được kiểm tra |
| Tự-xác-minh | Claude xác nhận số liệu của chính nó không phải là một lần kiểm tra độc lập |
| Thiết-lập-mạnh-nhất-ở-mọi-nơi | Dùng mô hình hàng đầu hoặc effort cao nhất cho mọi nhiệm vụ bỏ qua tốc độ và chi phí |
| Một-prompt-khổng-lồ | Các sản phẩm bàn giao nhiều phần cần được chia thành các bước có thể kiểm tra |
| Incognito-làm-cho-nó-an-toàn | Incognito kiểm soát những gì được lưu giữ; những gì bạn đã chia sẻ vẫn là đã chia sẻ |
| Sửa-cái-không-thay-đổi | Chất lượng giảm đến từ lớp đã thay đổi, thường là kiến thức hoặc bộ nhớ |
| Dán-trước | Kiểm tra chính sách đi trước lợi ích về năng suất |
| Ủy-quyền-quá-mức | Một bước có hệ quả cần một người rà soát hoặc quyết định |

Với các câu hỏi yêu cầu nhiều hơn một đáp án, hãy kiểm tra riêng từng lựa chọn: chỉ một lựa chọn bẫy trong số bạn chọn sẽ khiến mất cả câu, vì không có điểm từng phần.

## Chiến lược ngày thi

70 câu trong 120 phút là khoảng 1,7 phút mỗi câu. Mười câu là câu thử nghiệm không tính điểm mà bạn không thể nhận ra, vì vậy hãy dành sự chú ý đầy đủ cho mọi câu. Phần dẫn là các tình huống ngắn, và rủi ro là khớp mẫu theo một tính năng trong khi câu hỏi nói về phán đoán. Trước khi trả lời, hãy hỏi đây là lĩnh vực nào; nếu tình huống liên quan đến dữ kiện, con người hoặc dữ liệu nhạy cảm, hãy kỳ vọng đáp án đúng bao gồm một biện pháp bảo vệ. Hãy đọc xem câu hỏi yêu cầu bao nhiêu đáp án trước khi đọc các lựa chọn. Đánh dấu những câu phải cân nhắc lâu, quay lại vào cuối giờ, và chỉ đổi đáp án khi bạn tìm thấy một lỗi chắc chắn.

## Câu hỏi có lời giải

Mười hai câu hỏi mới theo phong cách của kỳ thi. (Được viết riêng cho hướng dẫn này.)

**Q1.** Claude tóm tắt báo cáo quý bạn đính kèm và đưa vào một tỷ lệ phần trăm tăng trưởng doanh thu. Báo cáo không chứa tỷ lệ phần trăm nào như vậy. Điều gì đã xảy ra, và phản ứng đúng là gì?

- A) Một hallucination đã lấp chỗ trống trong nguồn; hãy xóa con số đó hoặc đối chiếu với bản gốc
- B) Claude đã tính nó từ các số liệu của báo cáo, nên có thể giữ nguyên trong bản tóm tắt
- C) Mô hình đã dùng dữ liệu mới hơn dữ liệu trong báo cáo, nên con số mới đáng được giữ lại
- D) Một lỗi định dạng đã làm dịch chuyển con số; hãy tạo lại bản tóm tắt và xem nó có xuất hiện lại không

**Đáp án: A.** Chi tiết vượt ngoài tài liệu được cung cấp là một dấu hiệu cảnh báo có tên. Lựa chọn B giả định một phép tính mà không ai xác minh, C bịa ra một nguồn dữ liệu mà Claude không có trong cuộc chat này, và D chỉ tạo lại mà không giải quyết vấn đề về độ chính xác.

**Q2.** Một quản lý muốn Claude xếp hạng năm nhân viên kinh doanh trong nhóm để phục vụ quyết định thăng chức, dựa trên các ghi chú hiệu suất. Hướng dẫn đúng là gì?

- A) Được, miễn là các ghi chú hiệu suất được ẩn danh trước khi đưa vào chat
- B) Được, miễn là dùng Opus, vì quyết định cần khả năng suy luận sâu nhất hiện có
- C) Từ chối dùng Claude ở bất cứ đâu gần dữ liệu hiệu suất, cho quyết định này hay bất kỳ quyết định nào khác
- D) Claude có thể sắp xếp các ghi chú, nhưng quyết định về con người vẫn thuộc về người quản lý

**Đáp án: D.** Các quyết định về con người nằm trong danh sách "con người giữ lại": Claude có thể tóm tắt và sắp xếp, còn người quản lý nắm phán đoán và quyết định cuối cùng. Lựa chọn A giải quyết một phần về quyền riêng tư của vấn đề mà bỏ sót cốt lõi là trách nhiệm giải trình, B nâng cấp mô hình mà không thay đổi ai là người quyết định, và C chữa quá tay, vượt qua cả những cách dùng vẫn ổn.

**Q3.** Một đồng nghiệp dán danh sách khách hàng gồm email và giá trị hợp đồng vào chat "để tiết kiệm thời gian định dạng". Điều gì lẽ ra phải xảy ra trước tiên?

- A) Chuyển sang một mô hình mạnh hơn, để việc định dạng các giá trị hợp đồng chính xác
- B) Bật research, để Claude có thể xác minh từng hồ sơ khách hàng với web
- C) Kiểm tra chính sách dữ liệu AI, và khử định danh các trường nhạy cảm nếu nhiệm vụ cho phép
- D) Không cần gì đặc biệt, vì định dạng một danh sách là nhiệm vụ rủi ro thấp và không có quyết định nào trong đó

**Đáp án: C.** Dán-trước là cái bẫy: dữ liệu mà rò rỉ sẽ gây hại (hồ sơ khách hàng, dữ liệu tài chính) kích hoạt việc kiểm tra chính sách trước mọi sự tiện lợi. Việc nhiệm vụ "chỉ là định dạng" (D) không thay đổi điều gì về những gì đã được chia sẻ, còn lựa chọn A và B đổi công cụ mà không hỏi liệu dữ liệu có nên ở đó hay không.

**Q4.** Prompt "write a blog post about our new product" của bạn trả về thứ chung chung đến mức có thể mô tả sản phẩm của bất kỳ công ty nào. Cách khắc phục hiệu quả nhất là gì?

- A) Tạo lại phản hồi vài lần cho đến khi xuất hiện một phiên bản bài viết cụ thể hơn
- B) Thêm vai trò, đối tượng, giọng điệu, độ dài, tờ thông tin sản phẩm và một bài viết mẫu mà bạn thích
- C) Chuyển sang mô hình mạnh nhất ở mức effort cao nhất, để bài viết có chiều sâu hơn
- D) Chia yêu cầu ra ba cuộc chat: một cho phần mở đầu, một cho thân bài, một cho phần kết

**Đáp án: B.** Đầu ra chung chung nghĩa là thiếu ngữ cảnh và ràng buộc; prompt năm phần là cách khắc phục. Lựa chọn A là tạo-lại-rồi-hy-vọng, C là thiết-lập-mạnh-nhất-ở-mọi-nơi, và D phân rã mà không bổ sung ngữ cảnh còn thiếu.

**Q5.** Mỗi tuần bạn soạn cùng một bản cập nhật tình trạng cho khách hàng: cùng quy tắc giọng điệu, cùng định dạng, dựa trên cùng các tài liệu nền. Hôm nay bạn lại gõ lại chỉ dẫn và tải lên lại các tệp. Thiết lập nào tốt hơn?

- A) Một tệp văn bản lưu các prompt và tên tệp, dán vào mỗi cuộc chat mới mỗi tuần
- B) Một cuộc chat rất dài, dùng lại mỗi tuần, để Claude nhớ các bản cập nhật trước đó
- C) Chế độ research, vốn ghi nhớ các nguồn đã dùng và đưa chúng trở lại mỗi tuần
- D) Một Project, với giọng điệu và định dạng trong instructions và các tài liệu trong knowledge

**Đáp án: D.** Ngữ cảnh lặp lại là điều kiện kích hoạt Projects, và cách tách instructions/knowledge khớp với quy tắc cố định so với tài liệu tham chiếu. Lựa chọn A vẫn dựng lại bằng tay, B rơi vào hiện tượng trôi ngữ cảnh, và C mô tả sai về research.

**Q6. (Chọn HAI)** Hai tình huống nào khiến việc rà soát của con người là bắt buộc thay vì tùy chọn?

- A) Một phản hồi cho khiếu nại của khách hàng về hóa đơn, gửi dưới danh nghĩa công ty
- B) Một bản nháp chương trình họp nhóm nội bộ vào tuần tới
- C) Một buổi brainstorming khẩu hiệu cho một buổi hội thảo nội bộ về làm việc nhóm
- D) Một phiên bản được định dạng lại từ ghi chú của chính bạn về cuộc gọi hôm qua
- E) Một bản tóm tắt phục vụ quyết định chấm dứt hợp đồng với nhà cung cấp nào

**Đáp án: A và E.** Giao tiếp hướng ra bên ngoài có bối cảnh tài chính (A) và đầu vào cho một quyết định có hệ quả về tiền bạc và nhà cung cấp (E) đều cần rà soát. Các lựa chọn B, C và D là các bản nháp nội bộ có rủi ro thấp.

**Q7.** Sau hai mươi lượt trao đổi trong một cuộc chat dài, Claude bắt đầu bỏ qua các quy tắc định dạng bạn đặt ra từ đầu. Phản ứng tốt nhất là gì?

- A) Lặp lại các quy tắc mạnh mẽ hơn trong tin nhắn tiếp theo, viết hoa, để chúng nổi bật
- B) Chuyển sang mô hình nhanh hơn, vì sự chậm đi trong một cuộc chat dài là nguyên nhân gây ra các sai sót
- C) Bắt đầu lại với bản tóm tắt các quyết định, và chuyển các quy tắc cố định vào Project instructions
- D) Hỏi Claude vì sao nó bỏ qua các quy tắc, và tiếp tục khi nó đã giải thích lý do cho bạn

**Đáp án: C.** Mất chỉ dẫn về cuối cuộc chat là hiện tượng trôi ngữ cảnh; bắt đầu lại, tóm tắt và lưu trữ lâu dài là cách khắc phục, và các quy tắc cố định thuộc về lớp tồn tại qua các cuộc chat. Lựa chọn A coi một vấn đề cấu trúc như vấn đề nhấn mạnh, B thay đổi tốc độ chứ không phải ngữ cảnh, và D yêu cầu Claude giải thích điều nó không thể quan sát.

**Q8.** Bạn cần giá hiện tại của ba đối thủ cạnh tranh, được công bố trong vòng một tháng qua, cho một bảng so sánh mà bạn sẽ trình bày. Cách tiếp cận nào phù hợp?

- A) Dùng research để lấy các nguồn hiện hành có trích dẫn, rồi kiểm tra các trang được trích dẫn
- B) Hỏi trực tiếp Claude và tin vào kiến thức huấn luyện của nó cho cả ba mức giá
- C) Dùng Opus, mô hình có kiến thức huấn luyện mới nhất trong các mô hình
- D) Hỏi cùng một câu ba lần và giữ lại các câu trả lời trùng nhau

**Đáp án: A.** Thông tin gần đây, có thể kiểm chứng là điều kiện kích hoạt research, và các trích dẫn vẫn được kiểm tra trước khi thành sản phẩm bàn giao hướng ra bên ngoài. Lựa chọn B và C dựa vào dữ liệu huấn luyện cho các dữ kiện gần đây (một mô hình mạnh hơn không thay đổi những gì nó đã được huấn luyện), và D nhầm tính nhất quán với tính chính xác.

**Q9.** Năm nhà phân tích trong nhóm bạn tạo báo cáo khách hàng hằng tuần với Claude, và chất lượng chênh lệch lớn: giọng điệu khác nhau, cấu trúc khác nhau, số liệu thống kê không rõ nguồn gốc. Một thay đổi nào giải quyết được cả ba triệu chứng?

- A) Nhờ nhà phân tích giỏi nhất rà soát báo cáo của mọi người trước khi gửi cho khách hàng
- B) Chuẩn hóa cả năm nhà phân tích dùng mô hình mạnh nhất, ở mức effort cao nhất
- C) Một tài liệu chung chứa các ví dụ prompt tốt để mỗi nhà phân tích sao chép mỗi tuần
- D) Một Project dùng chung: giọng điệu và cấu trúc trong instructions hoặc một Skill, các nguồn trong knowledge

**Đáp án: D.** Sự chênh lệch giữa các đồng đội trên cùng một nhiệm vụ nghĩa là không có thiết lập chung, và một Project dùng chung khắc phục giọng điệu và cấu trúc (instructions, hoặc một Skill cho định dạng báo cáo) cùng nguồn gốc dữ liệu (knowledge) chỉ trong một động thái. Lựa chọn A thêm một nút thắt cổ chai mà không sửa nguồn gốc, B thay đổi chất lượng chứ không phải tính nhất quán, và C phụ thuộc vào việc năm người sao chép đúng mãi mãi.

**Q10.** Một đồng nghiệp hỏi Claude về thị phần Q3 của công ty bạn, nhận được "23.4%, per IDC's industry tracker", và dán nó vào một slide cho hội đồng quản trị. Không có nguồn nào được đính kèm. Điều gì lẽ ra phải xảy ra?

- A) Không cần làm gì thêm, vì nguồn có tên và con số chính xác cùng nhau khiến con số đáng tin
- B) Coi nó là chưa được xác minh và đối chiếu với dữ liệu IDC thực tế trước khi nó đến hội đồng quản trị
- C) Yêu cầu Claude kiểm tra lại con số của chính nó trong cùng cuộc chat, và giữ lại nếu nó đồng ý
- D) Diễn đạt lại câu hỏi trong một cuộc chat mới và so sánh hai câu trả lời trước khi dùng bất kỳ câu nào

**Đáp án: B.** Con số cụ thể, nguồn có tên, không có căn cứ: hai dấu hiệu cảnh báo cùng lúc, đi đến một đối tượng có rủi ro cao (research với các trích dẫn có thể kiểm tra là con đường còn lại). Lựa chọn A tin vào chính dấu hiệu cần kiểm tra nhất, C là tự-xác-minh, và D nhầm tính nhất quán với tính chính xác.

**Q11.** Ba tháng sau khi chính sách AI của công ty cấm tải lên các hợp đồng khách hàng, một cuộc rà soát phát hiện vài quản lý tài khoản vẫn tải chúng lên để tóm tắt các điều khoản gia hạn. Câu chữ của chính sách rõ ràng và đã được gửi qua email. Điều gì đóng được khoảng trống?

- A) Viết lại chính sách bằng ngôn ngữ mạnh hơn, và gửi lại kèm xác nhận đã đọc
- B) Chặn Claude với toàn bộ nhóm bán hàng cho đến khi việc tải hợp đồng lên chấm dứt trên mọi tài khoản
- C) Đào tạo họ về phạm vi và lý do của quy tắc, và cung cấp một cách tuân thủ để làm nhiệm vụ đó
- D) Cho phép tải lên từ nay về sau, vì thói quen này đã trở nên phổ biến trong nhóm

**Đáp án: C.** Quy tắc đã tồn tại và rõ ràng, nên đây là khoảng trống đào tạo, và cách khắc phục là đào tạo cộng với một con đường tuân thủ, chẳng hạn làm việc từ một bản trích xuất đã khử định danh. Lựa chọn A viết lại một chính sách vốn không phải vấn đề, B loại bỏ các cách dùng hợp lệ để sửa một hành vi, và D biến một thất bại tuân thủ thành chính sách.

**Q12.** Một trưởng bộ phận vận hành thiết kế lại quy trình thanh toán nhà cung cấp hằng tuần để Claude đọc các hóa đơn đến, đối chiếu với đơn đặt hàng và phê duyệt thanh toán với bất kỳ khoản nào khớp, sau đó gửi email bản tóm tắt cho nhóm tài chính. Thiết kế này sai ở đâu?

- A) Ủy quyền quá mức: Claude có thể đối chiếu và đánh dấu, nhưng một người phải phê duyệt các khoản thanh toán
- B) Không sai gì, vì đối chiếu hóa đơn với đơn đặt hàng là nhiệm vụ được xác định rõ
- C) Claude nên gửi email tóm tắt cho tài chính trước khi phê duyệt từng khoản thanh toán thay vì sau đó
- D) Bước đối chiếu nên chạy trên Opus, vì thanh toán là công việc rủi ro cao

**Đáp án: A.** Đối chiếu là một bước tốt cho AI thực hiện; phê duyệt tiền là rủi ro cao, khó đảo ngược và thuộc loại con người giữ lại. Lựa chọn B bỏ qua mức độ rủi ro và khả năng đảo ngược, C đổi thứ tự thông báo mà không đưa một người vào quyết định, và D nâng cấp mô hình mà không sửa việc ai là người quyết định.

## Kế hoạch học 3 tuần

- **Tuần 1: nền tảng chính thức.** Kiểm tra xem nơi bạn làm việc có thuộc [Claude Partner Network](https://claude.com/partners) không (đăng ký cần email công ty của bạn). Đọc hướng dẫn thi khớp với ngày thi của bạn, hoàn thành khóa chuẩn bị của Partner Academy và học khóa AI Fluency. Đối chiếu bản thân với sáu lĩnh vực và các kỹ năng của chúng.
- **Tuần 2: thực hành sản phẩm có chủ đích.** Dùng mọi khả năng mà blueprint nêu tên trên công việc của chính bạn: cấu hình một Project với instructions, knowledge và một Skill cho một công việc lặp lại; kết nối một nguồn ở nơi làm việc; chạy research và xác minh các trích dẫn của nó; phân tích một bảng tính đã khử định danh bằng code execution; xem lại, chỉnh sửa và xóa các ký ức; thử một cuộc chat incognito. Hãy luyện phần phán đoán có chủ đích: phân loại ba đầu ra thật là sẵn sàng, cần chỉnh sửa hoặc cần con người sửa, và gán nhãn cho mọi bước của một quy trình trong nhóm bạn là AI thực hiện, con người rà soát hoặc con người giữ lại.
- **Tuần 3: hiệu chỉnh.** Làm các bài thi thử kèm rà soát theo từng lĩnh vực, và một lượt cuối cho hai lĩnh vực nặng về phán đoán (đánh giá đầu ra và quản trị). Đêm trước kỳ thi: Phần III ở đây.


## Danh sách kiểm tra trước kỳ thi

- [ ] Tôi có thể viết một prompt nghiệp vụ với vai trò, nhiệm vụ, nguồn, ràng buộc, định dạng và ngữ cảnh mà Claude không có
- [ ] Tôi có thể chia một sản phẩm bàn giao lớn thành các giai đoạn với điểm kiểm tra giữa các bước
- [ ] Tôi có thể ghép một đầu ra yếu với khoảng trống đặc tả của nó và chọn lặp lại, bắt đầu lại hoặc đổi cách tiếp cận
- [ ] Tôi có thể nêu tên năm dấu hiệu cảnh báo hallucination và xác minh nhận định dựa trên nguồn, không phải dựa vào Claude
- [ ] Tôi có thể phân loại một đầu ra là sẵn sàng, cần chỉnh sửa hoặc cần con người sửa
- [ ] Tôi có thể đặt độ sâu rà soát từ hậu quả của một lỗi và việc sử dụng nội bộ so với bên ngoài
- [ ] Tôi có thể chọn giữa inline, Artifact, dữ liệu có cấu trúc, kết quả thực thi bằng code hoặc tài liệu từ Skill
- [ ] Tôi có thể chọn tổ hợp khả năng mà một tình huống cần, và bỏ đi những gì không cần
- [ ] Tôi có thể chọn một cấp mô hình và mức effort và bảo vệ lựa chọn trước các phương án khác
- [ ] Tôi có thể bắt đầu lại, tóm tắt, lưu trữ lâu dài hoặc dựa vào bộ nhớ, và giữ bộ nhớ sạch
- [ ] Tôi có thể giải thích một cuộc chat incognito làm gì và không làm gì
- [ ] Tôi có thể gán nhãn các bước quy trình là AI thực hiện, con người rà soát hoặc con người giữ lại, và nhận ra ủy quyền quá mức
- [ ] Tôi có thể biến một công việc định kỳ làm thủ công thành một thiết lập lặp lại được, sẵn sàng bàn giao
- [ ] Tôi có thể giới thiệu Claude với các bên liên quan bằng một lợi ích cụ thể và một giới hạn trung thực
- [ ] Tôi có thể đặt bất kỳ yêu cầu nào vào instructions, knowledge, một Skill, một prompt hoặc một connector
- [ ] Tôi có thể truy một sự giảm chất lượng về kiến thức lỗi thời, bộ nhớ, phiên bản Skill hoặc một lần chỉnh sửa chỉ dẫn
- [ ] Tôi có thể phân loại một trường hợp sử dụng là phù hợp, phù hợp với các biện pháp bảo vệ, hoặc không phù hợp
- [ ] Tôi có thể khử định danh một tập dữ liệu trước khi tải lên, gồm cả các trường văn bản tự do
- [ ] Tôi có thể phân biệt khoảng trống chính sách với khoảng trống đào tạo
- [ ] Tôi nắm thật chắc tám cái bẫy và áp dụng chúng theo từng lựa chọn ở các câu chọn nhiều đáp án
- [ ] Tôi đã làm ít nhất hai bài thi thử có bấm giờ đủ độ dài và xem lại mọi câu sai

## Tài nguyên

**Chính thức (miễn phí):**
- [Claude Certified Associate - Foundations](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification) trên Anthropic Partner Academy: cả hai hướng dẫn thi (thi đến hết ngày 6 tháng 12, và từ ngày 7 tháng 12), khóa chuẩn bị và đăng ký
- [Certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications): đăng ký, thanh toán Pearson, đổi lịch, thi lại và gia hạn
- Trung tâm trợ giúp claude.ai: nguồn chính cho kỳ thi này, và Anthropic Usage Policy
- Các khóa học Anthropic Academy, được ánh xạ với các lĩnh vực của kỳ thi này:
  - [Claude 101](https://anthropic.skilljar.com/claude-101): chuyến tham quan sản phẩm mà kỳ thi này giả định bạn đã có
  - [AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/ai-fluency-framework-foundations): Delegation, Description, Discernment và Diligence, nền tảng của mọi lĩnh vực
  - [AI Capabilities and Limitations](https://anthropic.skilljar.com/ai-capabilities-and-limitations): lớp phán đoán đằng sau việc phát hiện hallucination và sử dụng phù hợp
  - Cũng có các biến thể theo đối tượng ([doanh nghiệp nhỏ](https://anthropic.skilljar.com/ai-fluency-for-small-businesses), [nhà giáo dục](https://anthropic.skilljar.com/ai-fluency-for-educators), [sinh viên](https://anthropic.skilljar.com/ai-fluency-for-students)) nếu một trong số đó khớp với vai trò của bạn



---

*Không liên kết với Anthropic. Chi tiết kỳ thi phản ánh chương trình tính đến tháng 11 năm 2026; Partner Academy là nguồn có thẩm quyền.*
