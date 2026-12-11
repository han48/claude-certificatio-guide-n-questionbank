# Ke hoach dich cau hoi sang tieng Viet

Trang thai tong the: **[~] Dang thuc hien theo thu tu task**

Task 0 va Task 1 (`ccao-f`) da hoan tat theo thu tu. Audit moi cho thay 114/114 file VI da ton tai; 16 file da dich/QA day du, 81 file co ban dich nhap can QA/hoan thien, 17 file `cca-f/questions-vi/practical-*` van con noi dung chinh bang tieng Anh. Ca 8 file tung duoc danh dau hoan tat truoc day da phat hien van de va duoc ha trang thai.

Thu tu uu tien bat buoc:

1. `ccao-f`
2. `ccdv-f`
3. `cca-f`
4. `ccdv-p`
5. `ccar-p`

Sau 5 certification dich xong moi chay QA cheo va nghiem thu.

## Nguy tac bat buoc

- Dich toan bo bang AI.
- Dung AI cua Copilot trong phien lam viec nay; moi batch dich duoc yeu cau va kiem soat truc tiep qua chat.
- Khong goi tool dich tu dong.
- Khong goi API Google Translate, DeepL, Azure Translator hay dich vu translation API khac.
- Khong dung AI local, mo hinh local, script sinh ban dich, scraper dich hang loat hoac heuristic thay the dich.
- Khong dung ky thuat thay chuoi hang loat de dich.
- Khong thay doi truc tiep tat ca file bang mot lenh auto-translation.
- Khong dua noi dung cau hoi len dich vu ben ngoai ngoai Copilot duoc phep trong phien lam viec.
- Chi tach batch nho de dich va QA; moi batch phai co cac kiem tra hoan tat truoc khi bat dau batch tiep theo.
- Thuc hien cac task theo dung thu tu 0 → 1 → 2 → 3 → 4 → 5 → QA cheo → Nghiem thu cuoi. Khong bat dau task certification tiep theo cho den khi task hien tai hoan tat va duoc danh dau `[x]`.
- Trong task certification, xu ly file theo thu tu duoc liet ke trong tracker. Chi chuyen sang file tiep theo sau khi file hien tai da dich day du va QA dat.
- Danh dau `[x]` o tracker file chi khi file da dich day du, schema/answer parity dat va reviewer da QA noi dung. Danh dau `[~]` neu da co ban dich nhung con tieng Anh, placeholder, loi schema hoac chua QA; danh dau `[ ]` neu chua co ban dich tieng Viet cho noi dung chinh.
- Danh dau task `[x]` chi khi tat ca file thuoc task deu `[x]` va cac dieu kien hoan tat cua task dat. Khong danh dau task hoan tat chi dua tren mot vai file da xong.
- Tracker file o cuoi ke hoach la nguon chinh xac ve tien do. File co ton tai khong dong nghia voi da dich; can doi chieu noi dung voi EN va schema truoc khi cap nhat trang thai.

## Nguyen tac giu nghia

- Dich theo nghia, khong dich chu ky tu.
- Giu nguy ma cau hoi, ID, keys YAML, options letter, `correct`, `source`, `tags`, code block, API/tool name va ky hieu ky thuat.
- Dich cac truong noi dung:
  - `stem`
  - `question`
  - `scenario`
  - `options`
  - `explanation`
  - `why_not`
  - `domain` neu day la ten mien trong ngon ngu nguoi dung
- Khong thay doi logic cau hoi.
- Khong thay doi dap an dung.
- Khong them hoac bo options.
- Khong dich sai loi logic, phu dinh, cau chon 2, dieu kien bat buoc va ngoa le.
- Giu ten rieng, ten san pham, ten tool va ten API neu khong co ten Viet chinh thuc.
- Giu nguyen:
  - `stop_reason`
  - `tool_use`
  - `end_turn`
  - `pause_turn`
  - `max_tokens`
  - `usage`
  - `CLAUDE.md`
  - Ten MCP tools va ten ham trong code

## Quy uoc bat dau task

Truoc moi task:

1. Xac nhan task hien tai la task dau tien chua hoan tat theo thu tu uu tien; khong nhay task.
2. Doc checklist task va tracker file cua certification do.
3. Doc file EN va VI tuong ung truoc khi dich.
4. Xu ly tung file va batch nho theo thu tu trong tracker.
5. QA tung batch ngay lap tuc; QA toan file truoc khi danh dau file `[x]`.
6. Cap nhat tracker file va nhat ky batch ngay sau khi QA dat.
7. Danh dau task `[x]` chi khi moi file trong task da `[x]` va cac dieu kien hoan tat da dat.
8. Khong quay lai sua batch da xanh neu khong phat hien loi moi.

## Task 0 - Chuẩn bị quy tắc dịch

Trang thai: `[x]`

- [x] Khoa template YAML va quy tac schema.
- [x] Xac dinh cac truong bat buoc cua tung loai cau hoi.
- [x] Lap tu dien thuat ngu chung cho Claude, Agent SDK, MCP, context, tool, subagent, coordinator, stop_reason va cac khai niem lien quan.
- [x] Tao quy tac giu nguyen/ dich cho code, command, ten san pham va ten API.
- [x] Chot quy tac viet tieng Viet:
  - Dung `agent`, `subagent`, `coordinator`, `tool`, `prompt` trong ngu canh ky thuat; dung `tác nhân`/`công cụ` khi van can dich de cau tieng Viet tu nhien va ro nghia.
  - Dung `ngữ cảnh` trong cau van; giu `context` trong ten truong, API va cum tu ky thuat.
  - Dung `workflow` khi la ten khai niem ky thuat; dung `quy trình` trong van ban thong thuong.
  - Giu nguyen ten API, tool, tham so, command, schema, ten file va ky hieu code.
- [x] Chot quy tac QA va cach ghi chu batch da hoan tat.

Cong viec hoan tat khi:

- [x] Khong con thac mac ve cac thuoc ngu hoi nghi.
- [x] Co ban duoc ban trang ky thuat va checklist QA.
- [x] Thuat ngu dung nhat quan giua cac certification.

## Task 1 - Dịch ccao-f

Trang thai: `[x] Hoan tat; ca 16/16 file da dich day du va QA`

- [x] Liet ke tat ca file:
  - `questions-vi/practical/*.yaml`
  - `questions-vi/all/*.yaml`
  - `questions-vi/generated/*.yaml`
- [x] Da lap danh sach tung file trong `Tracker file theo certification`.
- [x] Doi chieu inventory: 16/16 file VI ton tai; YAML parse, question count/ID va correct khop EN.
- [x] QA ban dich theo batch 1-2 file; sua neu phat hien sai nghia/English con sot.
- [x] So sanh schema va cac truong options voi `questions/*`.
- [x] QA tung batch truoc khi dich batch tiep.
- [x] Xac nhan khong con placeholder hoac truong noi dung trong.
- [x] Xac nhan cac answer letter khong thay doi.
- [x] Xac nhan `correct`, `source`, `tags` va metadata khong thay doi.
- [x] Dan dau file da QA hoan tat.

Tien do: 16/16 file da dich/QA day du (`practical-01`–`practical-04`, `all/d1`–`d6`, `generated/d1`–`d6`). Task 1 hoan tat; tiep theo la Task 2 (`ccdv-f`).

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 2 - Dịch ccdv-f

Trang thai: `[x] Hoan tat; 22/22 file da QA`

Uu tien cao:

- [x] Doi chieu 336/336 cau practical va 22/22 file VI; tat ca file hien co.
- [x] Kiem tra placeholder `BAR`, `TECHn`, `TKn`, `ECH1`, `TK<n>` trong ccdv-f; khong phat hien.
- [x] Re-QA options va truong domain trong cac practical; tat ca option va domain da phu hop voi EN.

Sau do:

- [x] Liet ke tat ca file `practical`, `all`, `generated` trong tracker.
- [x] Xac nhan du 22/22 file VI; khong con file dich thieu.
- [x] Re-QA va sua ban dich theo batch nho.
- [x] So sanh ky thuat va nghia cau voi EN.
- [x] QA tung batch.
- [x] Kiem tra code block, endpoint, MCP, permission va configuration khong bi dich sai.

Tien do: 22/22 file da QA va dat; tat ca file trong Task 2 da hoan tat.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 3 - Dịch cca-f

Trang thai: `[~] Dang thuc hien theo thu tu; 33/38 file da QA`

Uu tien cao:

- [x] Audit noi dung English/placeholder va schema tren cac practical/all.
- [x] Dich lai `practical-02.yaml`: da loai bo placeholder va QA du 60 cau.
- [x] Dich cac file practical con nguyen van noi dung chinh bang English: `practical-21`–`practical-25` da dich va QA.
- [x] Hoan thien `practical-03`–`practical-05`: da dich prose con English va sua option/schema sai kieu.
- [x] Hoan thien `practical-06`: da dich va QA du 58 cau.
- [ ] Xu ly placeholder trong `all/d1.yaml`, `all/d4.yaml`, `all/d5.yaml`; dich lai cac stem/explanation con English trong ca 5 file `all`.

Sau do:

- [x] Liet ke tat ca file `practical`, `all`, `generated` trong tracker.
- [ ] Dich/hoan thien cac batch nho va QA ngay sau moi batch.
- [ ] QA tung batch.
- [ ] Kiem tra id va dap an dung.
- [ ] Kiem tra cac cau da truoc day dich lai khong bi lap lai.

Tien do: 21/28 practical file da QA; 3 practical file chua co ban dich va 4 practical file co ban dich mot phan can hoan thien/QA. 10 file `all`/`generated` co ban dich mot phan can hoan thien va QA; cac placeholder da xu ly trong practical-02.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 4 - Dịch ccdv-p

Trang thai: `[ ] Chua den luot theo thu tu; 20/20 file co ban dich, can QA`

- [x] Liet ke tat ca file `practical`, `all`, `generated` trong tracker.
- [ ] QA va sua ban dich theo batch nho neu can.
- [ ] QA tung batch.
- [ ] Bao dam ten metric, SLO, timeout, token, provider va mode khong bi thay doi sai nghia.
- [ ] Kiem tra so lieu, nguong va so luong dap an khong thay doi.
- [ ] Danh dau file da hoan tat.

Tien do: 20/20 file co ban dich va parity question count/ID/correct/options dat; chua co QA ngon ngu toan file duoc ghi nhan.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 5 - Dịch ccar-p

Trang thai: `[ ] Chua den luot theo thu tu; 18/18 file co ban dich, can QA`

- [x] Liet ke va doi chieu tat ca file `practical`, `all`, `generated` trong tracker.
- [x] Xac nhan du 290/290 cau practical; `practical-03.yaml` va `practical-04.yaml` hien da co.
- [ ] QA va sua ban dich theo batch nho neu can.
- [ ] QA tung batch.
- [ ] Kiem tra domain, stakeholder, lifecycle va compliance terms.
- [ ] Kiem tra cac cau kieu scenario va multiple-select.
- [ ] Bao dam cau tra loi dung va why-not khong bi thay doi nghia.
- [ ] Danh dau file da hoan tat.

Tien do: 18/18 file co ban dich va parity cau truc dat; chua co QA ngon ngu toan file duoc ghi nhan.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Tracker file theo certification

Danh sach nay doi chieu 114 file VI voi file EN cung ten. `[x]` chi danh dau file da dich day du, schema/answer parity dat va reviewer QA; `[~]` danh dau file co ban dich nhung con English, placeholder, loi schema hoac chua QA; `[ ]` danh dau file chua co ban dich tieng Viet cho noi dung chinh.

Thuc hien tu tren xuong theo thu tu Task 1 → Task 5. Khong bat dau certification tiep theo khi task truoc chua duoc danh dau `[x]`.

Tien do tracker hien tai: Task 1 da QA 16/16 file; Task 2 da QA 22/22 file; Task 3 da QA 33/38 file. Ca 114/114 file ton tai va parse duoc YAML.

Ket qua audit schema/noi dung:

- 114/114 file parse duoc YAML; parity question count, identity (`id` hoac `number`), correct/answer va so option dat.
- 8 file co option schema khong khop EN: `ccdv-f/questions-vi/practical-02.yaml` den `practical-06.yaml` va `cca-f/questions-vi/practical-03.yaml` den `practical-05.yaml`.
- Placeholder `TK...` con trong `cca-f/questions-vi/practical-02.yaml` (67 lan trong 33 cau), `all/d1.yaml` (1), `all/d4.yaml` (2) va `all/d5.yaml` (2).
- Audit cau truc khong thay the QA ngon ngu. Ca 8 file tung `[x]` truoc day da ha xuong `[~]` do loi schema/noi dung chua dich day du; `ccao-f/questions-vi/practical-01.yaml` den `practical-04.yaml`, `all/d1.yaml`–`d6.yaml` va `generated/d1.yaml`–`d6.yaml` da duoc QA rieng va dat.

### Task 1 — ccao-f (16 files)

- [x] `ccao-f/questions-vi/practical-01.yaml`
- [x] `ccao-f/questions-vi/practical-02.yaml`
- [x] `ccao-f/questions-vi/practical-03.yaml`
- [x] `ccao-f/questions-vi/practical-04.yaml`
- [x] `ccao-f/questions-vi/all/d1.yaml`
- [x] `ccao-f/questions-vi/all/d2.yaml`
- [x] `ccao-f/questions-vi/all/d3.yaml`
- [x] `ccao-f/questions-vi/all/d4.yaml`
- [x] `ccao-f/questions-vi/all/d5.yaml`
- [x] `ccao-f/questions-vi/all/d6.yaml`
- [x] `ccao-f/questions-vi/generated/d1.yaml`
- [x] `ccao-f/questions-vi/generated/d2.yaml`
- [x] `ccao-f/questions-vi/generated/d3.yaml`
- [x] `ccao-f/questions-vi/generated/d4.yaml`
- [x] `ccao-f/questions-vi/generated/d5.yaml`
- [x] `ccao-f/questions-vi/generated/d6.yaml`

### Task 2 — ccdv-f (22 files)

- [x] `ccdv-f/questions-vi/practical-01.yaml`
- [x] `ccdv-f/questions-vi/practical-02.yaml`
- [x] `ccdv-f/questions-vi/practical-03.yaml`
- [x] `ccdv-f/questions-vi/practical-04.yaml`
- [x] `ccdv-f/questions-vi/practical-05.yaml`
- [x] `ccdv-f/questions-vi/practical-06.yaml`
- [x] `ccdv-f/questions-vi/all/d1.yaml`
- [x] `ccdv-f/questions-vi/all/d2.yaml`
- [x] `ccdv-f/questions-vi/all/d3.yaml`
- [x] `ccdv-f/questions-vi/all/d4.yaml`
- [x] `ccdv-f/questions-vi/all/d5.yaml`
- [x] `ccdv-f/questions-vi/all/d6.yaml`
- [x] `ccdv-f/questions-vi/all/d7.yaml`
- [x] `ccdv-f/questions-vi/all/d8.yaml`
- [x] `ccdv-f/questions-vi/generated/d1.yaml`
- [x] `ccdv-f/questions-vi/generated/d2.yaml`
- [x] `ccdv-f/questions-vi/generated/d3.yaml`
- [x] `ccdv-f/questions-vi/generated/d4.yaml`
- [x] `ccdv-f/questions-vi/generated/d5.yaml`
- [x] `ccdv-f/questions-vi/generated/d6.yaml`
- [x] `ccdv-f/questions-vi/generated/d7.yaml`
- [x] `ccdv-f/questions-vi/generated/d8.yaml`

### Task 3 — cca-f (38 files)

- [x] `cca-f/questions-vi/practical-01.yaml`
- [x] `cca-f/questions-vi/practical-02.yaml`
- [x] `cca-f/questions-vi/practical-03.yaml`
- [x] `cca-f/questions-vi/practical-04.yaml`
- [x] `cca-f/questions-vi/practical-05.yaml`
- [x] `cca-f/questions-vi/practical-06.yaml`
- [x] `cca-f/questions-vi/practical-07.yaml`
- [x] `cca-f/questions-vi/practical-08.yaml`
- [x] `cca-f/questions-vi/practical-09.yaml`
- [x] `cca-f/questions-vi/practical-10.yaml`
- [x] `cca-f/questions-vi/practical-11.yaml`
- [x] `cca-f/questions-vi/practical-12.yaml`
- [x] `cca-f/questions-vi/practical-13.yaml`
- [x] `cca-f/questions-vi/practical-14.yaml`
- [x] `cca-f/questions-vi/practical-15.yaml`
- [x] `cca-f/questions-vi/practical-16.yaml`
- [x] `cca-f/questions-vi/practical-17.yaml`
- [x] `cca-f/questions-vi/practical-18.yaml`
- [x] `cca-f/questions-vi/practical-19.yaml`
- [x] `cca-f/questions-vi/practical-20.yaml`
- [x] `cca-f/questions-vi/practical-21.yaml`
- [x] `cca-f/questions-vi/practical-22.yaml`
- [x] `cca-f/questions-vi/practical-23.yaml`
- [x] `cca-f/questions-vi/practical-24.yaml`
- [x] `cca-f/questions-vi/practical-25.yaml`
- [x] `cca-f/questions-vi/practical-26.yaml`
- [x] `cca-f/questions-vi/practical-27.yaml`
- [x] `cca-f/questions-vi/practical-28.yaml`
- [~] `cca-f/questions-vi/all/d1.yaml`
- [~] `cca-f/questions-vi/all/d2.yaml`
- [~] `cca-f/questions-vi/all/d3.yaml`
- [~] `cca-f/questions-vi/all/d4.yaml`
- [~] `cca-f/questions-vi/all/d5.yaml`
- [x] `cca-f/questions-vi/generated/d1.yaml`
- [x] `cca-f/questions-vi/generated/d2.yaml`
- [x] `cca-f/questions-vi/generated/d3.yaml`
- [x] `cca-f/questions-vi/generated/d4.yaml`
- [x] `cca-f/questions-vi/generated/d5.yaml`

### Task 4 — ccdv-p (20 files)

- [~] `ccdv-p/questions-vi/practical-01.yaml`
- [~] `ccdv-p/questions-vi/practical-02.yaml`
- [~] `ccdv-p/questions-vi/practical-03.yaml`
- [~] `ccdv-p/questions-vi/practical-04.yaml`
- [~] `ccdv-p/questions-vi/all/d1.yaml`
- [~] `ccdv-p/questions-vi/all/d2.yaml`
- [~] `ccdv-p/questions-vi/all/d3.yaml`
- [~] `ccdv-p/questions-vi/all/d4.yaml`
- [~] `ccdv-p/questions-vi/all/d5.yaml`
- [~] `ccdv-p/questions-vi/all/d6.yaml`
- [~] `ccdv-p/questions-vi/all/d7.yaml`
- [~] `ccdv-p/questions-vi/all/d8.yaml`
- [~] `ccdv-p/questions-vi/generated/d1.yaml`
- [~] `ccdv-p/questions-vi/generated/d2.yaml`
- [~] `ccdv-p/questions-vi/generated/d3.yaml`
- [~] `ccdv-p/questions-vi/generated/d4.yaml`
- [~] `ccdv-p/questions-vi/generated/d5.yaml`
- [~] `ccdv-p/questions-vi/generated/d6.yaml`
- [~] `ccdv-p/questions-vi/generated/d7.yaml`
- [~] `ccdv-p/questions-vi/generated/d8.yaml`

### Task 5 — ccar-p (18 files)

- [~] `ccar-p/questions-vi/practical-01.yaml`
- [~] `ccar-p/questions-vi/practical-02.yaml`
- [~] `ccar-p/questions-vi/practical-03.yaml`
- [~] `ccar-p/questions-vi/practical-04.yaml`
- [~] `ccar-p/questions-vi/all/d1.yaml`
- [~] `ccar-p/questions-vi/all/d2.yaml`
- [~] `ccar-p/questions-vi/all/d3.yaml`
- [~] `ccar-p/questions-vi/all/d4.yaml`
- [~] `ccar-p/questions-vi/all/d5.yaml`
- [~] `ccar-p/questions-vi/all/d6.yaml`
- [~] `ccar-p/questions-vi/all/d7.yaml`
- [~] `ccar-p/questions-vi/generated/d1.yaml`
- [~] `ccar-p/questions-vi/generated/d2.yaml`
- [~] `ccar-p/questions-vi/generated/d3.yaml`
- [~] `ccar-p/questions-vi/generated/d4.yaml`
- [~] `ccar-p/questions-vi/generated/d5.yaml`
- [~] `ccar-p/questions-vi/generated/d6.yaml`
- [~] `ccar-p/questions-vi/generated/d7.yaml`

## QA sau moi batch

Moi batch bat buoc pass:

- [ ] File VI co ton tai.
- [ ] YAML parse duoc.
- [ ] So ID EN - VI bang nhau.
- [ ] Khong co ID EN thieu.
- [ ] Khong co ID VI thua.
- [ ] Khong co duplicate ID.
- [ ] Stem khong trong.
- [ ] Option khong trong.
- [ ] Explanation khong trong neu EN co.
- [ ] Correct khong thay doi.
- [ ] Correct letters hop le voi so option.
- [ ] So option VI bang EN.
- [ ] Why-not ton tai va kha dung neu EN co.
- [ ] Không con placeholder `BAR`, `TECHn`, `TKn`, `ECH1`.
- [ ] Khong con English khong chu y.
- [ ] Ten thuat ngu ky thuat duoc giu mot quan.
- [ ] Code block va command khong bi boi can.
- [ ] Nghia multiple-choice khong thay doi.
- [ ] Reviewer da doc lai cac loi dao ngu va phu dinh.

## QA cheo toan bo

Trang thai: `[ ]`

Chi bat dau khi 5 task dich da xong.

- [ ] Chay YAML parser cho tat ca file VI.
- [ ] Kiem tra parity file EN - VI.
- [ ] Kiem tra parity ID EN - VI.
- [ ] Kiem tra schema cua moi cau.
- [ ] Tim placeholder va token ro ri.
- [ ] Tim stem/options/explanation con trong.
- [ ] Tim text EN con lai ngoai ten thuat ngu duoc phep.
- [ ] So sanh tat ca `correct`.
- [ ] So sanh so option va vi tri option dung.
- [ ] Chay `build-questions-js.py`.
- [ ] Kiem tra output du lieu VI duoc build.
- [ ] Thu nghiem tieng Viet tren giao dien.

QA cheo hoan tat khi tat ca checkbox tren da xanh.

## Nghiem thu cuoi

Trang thai: `[ ]`

- [ ] 0 file VI thieu.
- [ ] 0 ID VI thieu hoac thua.
- [ ] 0 duplicate ID.
- [ ] 0 placeholder ko duoc phep.
- [ ] 0 truong bat buoc trong.
- [ ] 0 thay doi `correct` so voi EN.
- [ ] 0 loi YAML parse.
- [ ] 0 English khong chu y ngoai thuật ngu ky thuat.
- [ ] Giao dien tieng Viet hien thi dung.
- [~] `cca-f`, `ccao-f`, `ccar-p`, `ccdv-f`, `ccdv-p` da duoc QA.- [ ] Moi van de cham da duoc ghi ro va xu ly.

## Quy tac dung lai

Dung lai va mo lai task khi:

- Tim thay placeholder duoc thay bang ky tu ky thuat.
- Tim thay cau hoi co logic khac EN.
- Dap an dung thay doi vi khong nhat quan nghia.
- Khong the xac dinh thuat ngu ky thuat tu EN.
- Mot cau co code, command, schema hoac cong thuc ma dich co the lam thay doi nghia.
- Mot batch qua lon va khong the QA day du.

Moi loi duoc ghi vao cung batch va dong dau:

- `[ ]` neu con can sua
- `[x]` sau khi da QA lai va xac nhan khong lap lai

## Mau ghi batch

Moi batch dich phai co muc nay:

- Certification:
- Batch:
- File:
- So cau dich:
- So cau QA:
- Placeholder da xu ly:
- Loi phat hien:
- Loi da sua:
- Ngay hoan tat:
- Trang thai: `[ ] Chua QA` / `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-01.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 1/22
- File: `ccdv-f/questions-vi/practical-01.yaml`
- So cau dich: 80 (QA va hoan thien ban dich co san)
- So cau QA: 80
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum loi, ten mien va ten vai tro bang tieng Anh, cac ten API/tool bi tach sai, va mot so cau van khong ro nghia.
- Loi da sua: Dich lai toan bo 80 cau theo nghia; Viet hoa ten mien, chuan hoa cac thuat ngu ky thuat va sua loi YAML do dau hai cham trong scalar. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-02.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 2/22
- File: `ccdv-f/questions-vi/practical-02.yaml`
- So cau dich: 53 (QA va hoan thien ban dich co san)
- So cau QA: 53
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Nhieu cau dich sai nghia, ten mien va ten vai tro bang tieng Anh, option sai kieu du lieu, va mot so scalar YAML khong duoc bao ngoac.
- Loi da sua: Dich lai cac cau chua ro nghia, Viet hoa ten mien, chuan hoa thuat ngu agent/subagent/tool, sua option sai kieu va bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-03.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 3/22
- File: `ccdv-f/questions-vi/practical-03.yaml`
- So cau dich: 40 (QA va hoan thien ban dich co san)
- So cau QA: 40
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Mot so option sai kieu du lieu do dau hai cham trong scalar YAML; ban dich da co sach can QA.
- Loi da sua: Bao ngoac cac scalar option co dau hai cham va xac nhan toan bo noi dung, schema, why-not, dap an va metadata. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-04.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 4/22
- File: `ccdv-f/questions-vi/practical-04.yaml`
- So cau dich: 55 (QA va hoan thien ban dich co san)
- So cau QA: 55
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ten mien con bang tieng Anh, mot so cau dich chua tu nhien va co option sai kieu du lieu.
- Loi da sua: Viet hoa toan bo ten mien, chinh lai cac cau va cum tu chua ro nghia, dong thoi bao ngoac cac option co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-05.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 5/22
- File: `ccdv-f/questions-vi/practical-05.yaml`
- So cau dich: 55 (QA va hoan thien ban dich co san)
- So cau QA: 55
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Tat ca ten mien con bang tieng Anh; co option sai kieu du lieu do dau hai cham trong scalar YAML.
- Loi da sua: Viet hoa toan bo ten mien va bao ngoac cac scalar option co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/practical-06.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 6/22
- File: `ccdv-f/questions-vi/practical-06.yaml`
- So cau dich: 53 (QA va hoan thien ban dich co san)
- So cau QA: 53
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ten mien con bang tieng Anh va mot so option sai kieu du lieu do dau hai cham trong scalar YAML.
- Loi da sua: Viet hoa ten mien va bao ngoac cac scalar option co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d1.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 7/22
- File: `ccdv-f/questions-vi/all/d1.yaml`
- So cau dich: 61 (QA va hoan thien ban dich co san)
- So cau QA: 61
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten API/tool va ten vai tro bi tach sai, va mot so scalar YAML sai cu phap.
- Loi da sua: Dich lai toan bo 61 cau theo nghia, chuan hoa ten vai tro, API/tool va cac thuat ngu ky thuat, dong thoi bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d2.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 8/22
- File: `ccdv-f/questions-vi/all/d2.yaml`
- So cau dich: 125 (QA va hoan thien ban dich co san)
- So cau QA: 125
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten API/tool bi tach sai, option sai kieu du lieu va cac scalar YAML khong duoc bao ngoac.
- Loi da sua: Dich lai toan bo 125 cau theo nghia, chuan hoa thuat ngu ky thuat va bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d3.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 9/22
- File: `ccdv-f/questions-vi/all/d3.yaml`
- So cau dich: 16 (QA va hoan thien ban dich co san)
- So cau QA: 16
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co mot so cau/option chua tu nhien va ten vai tro bang tieng Anh.
- Loi da sua: Viet lai toan bo 16 cau theo nghia, chuan hoa ten vai tro va thuat ngu Claude Code. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d4.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 10/22
- File: `ccdv-f/questions-vi/all/d4.yaml`
- So cau dich: 10 (QA va hoan thien ban dich co san)
- So cau QA: 10
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum may dich, ten API/tool va ten vai tro bi tach sai.
- Loi da sua: Viet lai toan bo 10 cau theo nghia, chuan hoa thuat ngu ky thuat va bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d5.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 11/22
- File: `ccdv-f/questions-vi/all/d5.yaml`
- So cau dich: 67 (QA va hoan thien ban dich co san)
- So cau QA: 67
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten model/tool va cac option sai kieu du lieu.
- Loi da sua: Viet lai toan bo 67 cau theo nghia, chuan hoa thuat ngu model, effort, cache, streaming va bao ngoac cac option co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d6.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 12/22
- File: `ccdv-f/questions-vi/all/d6.yaml`
- So cau dich: 46 (QA va hoan thien ban dich co san)
- So cau QA: 46
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten API/tool va mot so cau logic chua ro.
- Loi da sua: Viet lai toan bo 46 cau theo nghia, chuan hoa thuat ngu prompt, context, tool, structured output va bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d7.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 13/22
- File: `ccdv-f/questions-vi/all/d7.yaml`
- So cau dich: 31 (QA va hoan thien ban dich co san)
- So cau QA: 31
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten vai tro va thuat ngu an toan chua ro.
- Loi da sua: Viet lai toan bo 31 cau theo nghia, chuan hoa thuat ngu security, permission, credential va cac luong tool. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/all/d8.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 14/22
- File: `ccdv-f/questions-vi/all/d8.yaml`
- So cau dich: 45 (QA va hoan thien ban dich co san)
- So cau QA: 45
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co nhieu cum may dich, ten tool/API va cac quy trinh MCP chua ro.
- Loi da sua: Viet lai toan bo 45 cau theo nghia, chuan hoa thuat ngu tool, MCP, Skill, resource, prompt va bao ngoac cac scalar co dau hai cham. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d1.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 15/22
- File: `ccdv-f/questions-vi/generated/d1.yaml`
- So cau dich: 25 (QA va hoan thien ban dich co san)
- So cau QA: 25
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 25 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d2.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 16/22
- File: `ccdv-f/questions-vi/generated/d2.yaml`
- So cau dich: 30 (QA va hoan thien ban dich co san)
- So cau QA: 30
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 30 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d3.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 17/22
- File: `ccdv-f/questions-vi/generated/d3.yaml`
- So cau dich: 12 (QA va hoan thien ban dich co san)
- So cau QA: 12
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 12 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d4.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 18/22
- File: `ccdv-f/questions-vi/generated/d4.yaml`
- So cau dich: 14 (QA va hoan thien ban dich co san)
- So cau QA: 14
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 14 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d5.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 19/22
- File: `ccdv-f/questions-vi/generated/d5.yaml`
- So cau dich: 18 (QA va hoan thien ban dich co san)
- So cau QA: 18
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 18 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d6.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 20/22
- File: `ccdv-f/questions-vi/generated/d6.yaml`
- So cau dich: 22 (QA va hoan thien ban dich co san)
- So cau QA: 22
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 22 cau theo nghia, chuan hoa thuat ngu agent, subagent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d7.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 21/22
- File: `ccdv-f/questions-vi/generated/d7.yaml`
- So cau dich: 12 (QA va hoan thien ban dich co san)
- So cau QA: 12
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 12 cau theo nghia, chuan hoa thuat ngu agent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 2 — ccdv-f/questions-vi/generated/d8.yaml

- Certification: `ccdv-f`
- Batch: Task 2, file 22/22
- File: `ccdv-f/questions-vi/generated/d8.yaml`
- So cau dich: 15 (QA va hoan thien ban dich co san)
- So cau QA: 15
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con nhieu cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai toan bo 15 cau theo nghia, chuan hoa thuat ngu agent, subagent, tool, prompt, workflow va giu nguyen cac ky hieu ky thuat. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-01.yaml

- Certification: `cca-f`
- Batch: Task 3, file 1/38
- File: `cca-f/questions-vi/practical-01.yaml`
- So cau dich: 60 (QA va hoan thien ban dich co san)
- So cau QA: 60
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich con mot so cum tieng Anh va cac cau dien dat chua ro nghia.
- Loi da sua: Viet lai va hoan thien cac cau, option, explanation va why-not theo nghia EN; giu nguyen ID, dap an, schema, metadata va cac ky hieu ky thuat.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-02.yaml

- Certification: `cca-f`
- Batch: Task 3, file 2/38
- File: `cca-f/questions-vi/practical-02.yaml`
- So cau dich: 60 (QA va hoan thien ban dich co san)
- So cau QA: 60
- Placeholder da xu ly: Da loai bo 174 placeholder.
- Loi phat hien: Ban dich co nhieu placeholder, cau van sai nghia va noi dung English.
- Loi da sua: Viet lai toan bo 60 cau, option, explanation va why-not; chuan hoa ky hieu ky thuat va schema. Khong thay doi ID, dap an, metadata hoac thu tu dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-03.yaml

- Certification: `cca-f`
- Batch: Task 3, file 3/38
- File: `cca-f/questions-vi/practical-03.yaml`
- So cau dich: 56 (QA va hoan thien ban dich co san)
- So cau QA: 56
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con cum tieng Anh va option sai kieu YAML.
- Loi da sua: Viet lai cac truong con English, sua option de khop kieu EN va xac minh schema, dap an, metadata, ky hieu ky thuat. Khong thay doi thu tu dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-04.yaml

- Certification: `cca-f`
- Batch: Task 3, file 4/38
- File: `cca-f/questions-vi/practical-04.yaml`
- So cau dich: 56 (QA va hoan thien ban dich co san)
- So cau QA: 56
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con cum tieng Anh va option sai kieu YAML.
- Loi da sua: Viet lai cac truong con English, sua option de khop kieu EN va xac minh schema, dap an, metadata, ky hieu ky thuat. Khong thay doi thu tu dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-05.yaml

- Certification: `cca-f`
- Batch: Task 3, file 5/38
- File: `cca-f/questions-vi/practical-05.yaml`
- So cau dich: 56 (QA va hoan thien ban dich co san)
- So cau QA: 56
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con explanation tieng Anh va cac truong option can doi chieu schema.
- Loi da sua: Dich explanation con English; xac minh option, ID, dap an, schema va cac truong khong rong. Khong thay doi dap an hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-06.yaml

- Certification: `cca-f`
- Batch: Task 3, file 6/38
- File: `cca-f/questions-vi/practical-06.yaml`
- So cau dich: 58 (QA va hoan thien ban dich co san)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: 48 cau (q011–q025, q050–q060, q077–q094, q107–q110) con nguyen van English.
- Loi da sua: Dich cac stem, options va explanations con English; sua scalar YAML co dau hai cham. Khong thay doi ID, dap an, schema, thu tu options hoac ky hieu ky thuat.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-07.yaml

- Certification: `cca-f`
- Batch: Task 3, file 7/38
- File: `cca-f/questions-vi/practical-07.yaml`
- So cau dich: 58 (QA va hoan thien ban dich co san)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Scalar YAML co dau hai cham va dau nhay don lam file khong parse duoc.
- Loi da sua: Chuyen cac truong co dau hai cham/dau nhay sang block scalar. Xac minh YAML, ID, dap an, schema, so luong/kieu option, su hien dien explanation, inline code token va placeholder; khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-08.yaml

- Certification: `cca-f`
- Batch: Task 3, file 8/38
- File: `cca-f/questions-vi/practical-08.yaml`
- So cau dich: 58 (dich toan bo va QA)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-09.yaml

- Certification: `cca-f`
- Batch: Task 3, file 9/38
- File: `cca-f/questions-vi/practical-09.yaml`
- So cau dich: 58 (dich toan bo va QA)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-10.yaml

- Certification: `cca-f`
- Batch: Task 3, file 10/38
- File: `cca-f/questions-vi/practical-10.yaml`
- So cau dich: 58 (dich toan bo va QA)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-11.yaml

- Certification: `cca-f`
- Batch: Task 3, file 11/38
- File: `cca-f/questions-vi/practical-11.yaml`
- So cau dich: 57 (dich toan bo va QA)
- So cau QA: 57
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-12.yaml

- Certification: `cca-f`
- Batch: Task 3, file 12/38
- File: `cca-f/questions-vi/practical-12.yaml`
- So cau dich: 44 (dich toan bo va QA)
- So cau QA: 44
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-13.yaml

- Certification: `cca-f`
- Batch: Task 3, file 13/38
- File: `cca-f/questions-vi/practical-13.yaml`
- So cau dich: 43 (dich toan bo va QA)
- So cau QA: 43
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Cau barbaraosa-180 co options/correct khong phu hop voi stem trong nguon English; mot so option va explanation con nguyen van English.
- Loi da sua: Dich cac truong prose con English; bao toan ID, dap an va schema. Ghi nhan bat thuong cua nguon, khong tu y sua logic/dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-14.yaml

- Certification: `cca-f`
- Batch: Task 3, file 14/38
- File: `cca-f/questions-vi/practical-14.yaml`
- So cau dich: 32 (dich toan bo va QA)
- So cau QA: 32
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Mot so chuoi CLI inline co ky tu ellipsis va gia tri enum chua duoc giu dung nguyen dang.
- Loi da sua: Khoi phuc chinh xac cac chuoi command/identifier; xac minh YAML, ID, dap an, schema, prose va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-15.yaml

- Certification: `cca-f`
- Batch: Task 3, file 15/38
- File: `cca-f/questions-vi/practical-15.yaml`
- So cau dich: 32 (dich toan bo va QA)
- So cau QA: 32
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con nguyen van English.
- Loi da sua: Dich stem, options va explanation; xac minh YAML, ID, dap an, schema, so luong/kieu option, truong prose khong rong va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-16.yaml

- Certification: `cca-f`
- Batch: Task 3, file 16/38
- File: `cca-f/questions-vi/practical-16.yaml`
- So cau dich: 20 (dich toan bo va QA)
- So cau QA: 20
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Inline annotation va identifier trong mot so truong chua duoc giu dung nguyen dang.
- Loi da sua: Khoi phuc chinh xac annotation va identifier; xac minh YAML, ID, dap an, schema, prose va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-17.yaml

- Certification: `cca-f`
- Batch: Task 3, file 17/38
- File: `cca-f/questions-vi/practical-17.yaml`
- So cau dich: 20 (dich toan bo va QA)
- So cau QA: 20
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Prompt compliance mau trong code inline bi dich, lam thay doi chuoi nguon can giu nguyen.
- Loi da sua: Khoi phuc prompt mau goc; xac minh YAML, ID, dap an, schema, prose va inline code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-18.yaml

- Certification: `cca-f`
- Batch: Task 3, file 18/38
- File: `cca-f/questions-vi/practical-18.yaml`
- So cau dich: 8 (hoan thien ban dich co san va QA)
- So cau QA: 8
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Explanation cua hai cau trong nguon English tham chieu nham nhan dap an; ban VI con cum English.
- Loi da sua: Hoan thien prose VI va giu nguyen dap an/schema. Ghi nhan loi tham chieu dap an trong nguon, khong tu y sua logic noi dung.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-19.yaml

- Certification: `cca-f`
- Batch: Task 3, file 19/38
- File: `cca-f/questions-vi/practical-19.yaml`
- So cau dich: 60 (hoan thien ban dich con thieu va chuan hoa scenario)
- So cau QA: 60
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con nhieu prose bang tieng Anh; scenario chua dong nhat theo tung nhom cau.
- Loi da sua: Dich prose con lai va chuan hoa scenario; xac minh YAML, ID, schema, dap an va inline-code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-20.yaml

- Certification: `cca-f`
- Batch: Task 3, file 20/38
- File: `cca-f/questions-vi/practical-20.yaml`
- So cau dich: 60 (dich toan bo va QA)
- So cau QA: 60
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con bang tieng Anh.
- Loi da sua: Dich scenario, domain, stem, options va explanation; xac minh YAML, ID, schema, dap an, inline code va code block. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-21.yaml

- Certification: `cca-f`
- Batch: Task 3, file 21/38
- File: `cca-f/questions-vi/practical-21.yaml`
- So cau dich: 58 (dich toan bo va QA)
- So cau QA: 58
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con bang tieng Anh; co hai ID bi lap trong qua trinh chinh sua.
- Loi da sua: Dich scenario, domain, stem, options va explanation; loai bo hai ID trung lap; xac minh YAML, thu tu/ID, schema, dap an, so options va inline-code token. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-22.yaml

- Certification: `cca-f`
- Batch: Task 3, file 22/38
- File: `cca-f/questions-vi/practical-22.yaml`
- So cau dich: 57 (dich toan bo va QA)
- So cau QA: 57
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con bang tieng Anh.
- Loi da sua: Dich scenario, domain, stem, options va explanation; xac minh YAML, ID, schema, dap an, so option, metadata va code block. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-23.yaml

- Certification: `cca-f`
- Batch: Task 3, file 23/38
- File: `cca-f/questions-vi/practical-23.yaml`
- So cau dich: 33 (dich toan bo va QA)
- So cau QA: 33
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Toan bo noi dung chinh con bang tieng Anh.
- Loi da sua: Dich scenario, domain, stem, options va explanation; xac minh YAML, ID, schema, dap an, so option, metadata va code block. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-24.yaml

- Certification: `cca-f`
- Batch: Task 3, file 24/38
- File: `cca-f/questions-vi/practical-24.yaml`
- So cau dich: 32 (QA va sua ban dich co san)
- So cau QA: 32
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Ban dich co san nhung con nhieu cau dich sai nghia, dich may va thuat ngu thieu chinh xac.
- Loi da sua: Viet lai prose trong scenario, domain, stem, options va explanation; xac minh YAML, ID, schema, dap an, so option, metadata va code block. Khong thay doi dap an.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-25.yaml

- Certification: `cca-f`
- Batch: Task 3, file 25/38
- File: `cca-f/questions-vi/practical-25.yaml`
- So cau dich: 60 (dich va QA toan bo)
- So cau QA: 60
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi da sua: Chuan hoa prose tieng Viet cho cac truong scenario, domain, stem, options, explanation va why_not; xac minh YAML, thu tu ID, dap an, so luong option, metadata va code block.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-26.yaml

- Certification: `cca-f`
- Batch: Task 3, file 26/38
- File: `cca-f/questions-vi/practical-26.yaml`
- So cau dich: 32 (hoan thien ban dich co san va QA)
- So cau QA: 32
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi da sua: Chuan hoa prose tieng Viet va thuat ngu; xac minh YAML, thu tu ID, dap an, so luong option, metadata va code identifier.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-27.yaml

- Certification: `cca-f`
- Batch: Task 3, file 27/38
- File: `cca-f/questions-vi/practical-27.yaml`
- So cau dich: 50 (hoan thien ban dich co san va QA)
- So cau QA: 50
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi da sua: Chuan hoa prose tieng Viet, thuat ngu va ten cong cu; xac minh YAML, thu tu ID, dap an, so luong option, metadata va code identifier.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 3 — cca-f/questions-vi/practical-28.yaml

- Certification: `cca-f`
- Batch: Task 3, file 28/38
- File: `cca-f/questions-vi/practical-28.yaml`
- So cau dich: 60 (hoan thien ban dich co san va QA)
- So cau QA: 60
- Placeholder da xu ly: Da thay va dich cac explanation bi thieu.
- Loi da sua: Hoan thien prose tieng Viet con lai, sua mot so loi cu phap YAML va option bi doc sai kieu; xac minh thu tu ID, dap an, so luong option, metadata va code identifier.
- Ngay hoan tat: 2026-12-11
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d5.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 15/16
- File: `ccao-f/questions-vi/generated/d5.yaml`
- So cau dich: 22 (QA va hoan thien ban dich co san)
- So cau QA: 22
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con mot so thuat ngu thong thuong va cum tieng Anh chua duoc dich; mot so cau dien dat chua tu nhien.
- Loi da sua: Viet hoa cac thuat ngu va cum tu thong thuong, chinh sua cau van cho tu nhien. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d6.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 16/16
- File: `ccao-f/questions-vi/generated/d6.yaml`
- So cau dich: 23 (QA va hoan thien ban dich co san)
- So cau QA: 23
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con mot so thuat ngu thong thuong va cum tieng Anh chua duoc dich; mot so cach dien dat chua tu nhien.
- Loi da sua: Viet hoa thuat ngu va cum tu thong thuong, chuan hoa cach dich "de-identify" va chinh sua cau van. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d1.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 11/16
- File: `ccao-f/questions-vi/generated/d1.yaml`
- So cau dich: 23 (QA va hoan thien ban dich co san)
- So cau QA: 23
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con ten vai tro va mot so thuat ngu thong thuong bang tieng Anh; mot so cau dich chua tu nhien.
- Loi da sua: Viet hoa ten vai tro va thuat ngu trong cau van; chinh lai cac cau chua tu nhien. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d4.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 14/16
- File: `ccao-f/questions-vi/generated/d4.yaml`
- So cau dich: 26 (QA va hoan thien ban dich co san)
- So cau QA: 26
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con mot so thuat ngu thong thuong va ten model bang tieng Anh; co cum dich chua chinh xac hoac chua tu nhien.
- Loi da sua: Viet hoa thuat ngu, chinh sua cac cum dich chua tu nhien va sua mot cum "counterparty" bi dich sai. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d3.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 13/16
- File: `ccao-f/questions-vi/generated/d3.yaml`
- So cau dich: 22 (QA va hoan thien ban dich co san)
- So cau QA: 22
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con ten vai tro va thuat ngu thong thuong bang tieng Anh; mot so tu va cau dich chua tu nhien.
- Loi da sua: Viet hoa vai tro va cac thuat ngu trong cau van; chinh lai cac cau chua tu nhien. Giu ten cac tinh nang Claude va ten cac trap concept trong ngoac khi can. Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`

### Batch Task 1 — ccao-f/questions-vi/generated/d2.yaml

- Certification: `ccao-f`
- Batch: Task 1, file 12/16
- File: `ccao-f/questions-vi/generated/d2.yaml`
- So cau dich: 29 (QA va hoan thien ban dich co san)
- So cau QA: 29
- Placeholder da xu ly: Khong phat hien placeholder.
- Loi phat hien: Con mot so thuat ngu thong thuong va ten model bang tieng Anh; mot so cau dich chua tu nhien.
- Loi da sua: Viet hoa cac thuat ngu va cach dien dat chua tu nhien; chuan hoa cach dich "qualified person" thanh "nguoi co chuyen mon phu hop". Khong thay doi ID, dap an, schema hoac metadata.
- Ngay hoan tat: 2026-12-10
- Trang thai: `[x] Da QA`
