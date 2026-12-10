# Ke hoach dich cau hoi sang tieng Viet

Trang thai tong the: **[~] Dang thuc hien theo thu tu task**

Task 0 da hoan tat. Task 1 (`ccao-f`) dang duoc thuc hien theo thu tu. Audit moi cho thay 114/114 file VI da ton tai; 6 file da dich/QA day du, 91 file co ban dich nhap can QA/hoan thien, 17 file `cca-f/questions-vi/practical-*` van con noi dung chinh bang tieng Anh. Ca 8 file tung duoc danh dau hoan tat truoc day da phat hien van de va duoc ha trang thai.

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

Trang thai: `[~] Dang thuc hien; practical-01 den practical-04 va all/d1–d2 da QA, 10/16 file con lai chua QA`

- [x] Liet ke tat ca file:
  - `questions-vi/practical/*.yaml`
  - `questions-vi/all/*.yaml`
  - `questions-vi/generated/*.yaml`
- [x] Da lap danh sach tung file trong `Tracker file theo certification`.
- [x] Doi chieu inventory: 16/16 file VI ton tai; YAML parse, question count/ID va correct khop EN.
- [ ] QA ban dich theo batch 1-2 file; sua neu phat hien sai nghia/English con sot.
- [ ] So sanh schema va cac truong options voi `questions/*`.
- [ ] QA tung batch truoc khi dich batch tiep.
- [ ] Xac nhan khong con placeholder hoac truong noi dung trong.
- [ ] Xac nhan cac answer letter khong thay doi.
- [ ] Xac nhan `correct`, `source`, `tags` va metadata khong thay doi.
- [ ] Dan dau file da QA hoan tat.

Tien do: 6/16 file da dich/QA day du (`practical-01`–`practical-04`, `all/d1`–`d2`); tiep theo la `all/d3`.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 2 - Dịch ccdv-f

Trang thai: `[ ] Chua den luot theo thu tu; 22/22 file co ban dich, can re-QA`

Uu tien cao:

- [x] Doi chieu 336/336 cau practical va 22/22 file VI; tat ca file hien co.
- [x] Kiem tra placeholder `BAR`, `TECHn`, `TKn`, `ECH1`, `TK<n>` trong ccdv-f; khong phat hien.
- [ ] Re-QA options va truong domain trong cac practical; mot so option dang sai kieu du lieu so voi EN va mot so domain con English.

Sau do:

- [x] Liet ke tat ca file `practical`, `all`, `generated` trong tracker.
- [x] Xac nhan du 22/22 file VI; khong con file dich thieu.
- [ ] Re-QA va sua ban dich theo batch nho.
- [ ] So sanh ky thuat va nghia cau voi EN.
- [ ] QA tung batch.
- [ ] Kiem tra code block, endpoint, MCP, permission va configuration khong bi dich sai.

Tien do: 5 practical-02..06 tung QA truoc day nhung bi ha xuong `[~]` do phat hien sai lech kieu du lieu options; 17 file con lai co ban dich nhung chua QA.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 3 - Dịch cca-f

Trang thai: `[ ] Chua den luot theo thu tu; 38/38 file co, nhieu file can dich lai`

Uu tien cao:

- [x] Audit noi dung English/placeholder va schema tren cac practical/all.
- [ ] Dich lai `practical-02.yaml`: con nhieu placeholder `TK...` trong 33 cau.
- [ ] Dich cac file practical con nguyen van noi dung chinh bang English: `practical-07`–`practical-11`, `practical-12`–`practical-17`, `practical-19`–`practical-23` va `practical-25`.
- [ ] Hoan thien `practical-03`–`practical-05`: explanation con English va option co sai kieu schema.
- [ ] Hoan thien `practical-06`: q001–q010 da dich theo ghi nhan cu; q011–q058 van con nguyen van ban EN.
- [ ] Xu ly placeholder trong `all/d1.yaml`, `all/d4.yaml`, `all/d5.yaml`; dich lai cac stem/explanation con English trong ca 5 file `all`.

Sau do:

- [x] Liet ke tat ca file `practical`, `all`, `generated` trong tracker.
- [ ] Dich/hoan thien cac batch nho va QA ngay sau moi batch.
- [ ] QA tung batch.
- [ ] Kiem tra id va dap an dung.
- [ ] Kiem tra cac cau da truoc day dich lai khong bi lap lai.

Tien do: 17 practical file chua co ban dich tieng Viet cho noi dung chinh; 21 file co ban dich mot phan/ban nhap. `practical-02` co nhieu placeholder `TK...` trong 33 cau; `all/d1`, `all/d4`, `all/d5` cung con placeholder. QA schema phat hien options khong dung kieu EN trong practical-03..05.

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

Tien do tracker hien tai: 6 file du QA de danh dau hoan tat; 91 file co ban dich nhap/partial can QA hoac sua; 17 file CCA-F practical con noi dung chinh nguyen van English. Ca 114/114 file ton tai va parse duoc YAML.

Ket qua audit schema/noi dung:

- 114/114 file parse duoc YAML; parity question count, identity (`id` hoac `number`), correct/answer va so option dat.
- 8 file co option schema khong khop EN: `ccdv-f/questions-vi/practical-02.yaml` den `practical-06.yaml` va `cca-f/questions-vi/practical-03.yaml` den `practical-05.yaml`.
- Placeholder `TK...` con trong `cca-f/questions-vi/practical-02.yaml` (67 lan trong 33 cau), `all/d1.yaml` (1), `all/d4.yaml` (2) va `all/d5.yaml` (2).
- Audit cau truc khong thay the QA ngon ngu. Ca 8 file tung `[x]` truoc day da ha xuong `[~]` do loi schema/noi dung chua dich day du; `ccao-f/questions-vi/practical-01.yaml` den `practical-04.yaml` va `all/d1.yaml`–`d2.yaml` da duoc QA rieng va dat.

### Task 1 — ccao-f (16 files)

- [x] `ccao-f/questions-vi/practical-01.yaml`
- [x] `ccao-f/questions-vi/practical-02.yaml`
- [x] `ccao-f/questions-vi/practical-03.yaml`
- [x] `ccao-f/questions-vi/practical-04.yaml`
- [x] `ccao-f/questions-vi/all/d1.yaml`
- [x] `ccao-f/questions-vi/all/d2.yaml`
- [~] `ccao-f/questions-vi/all/d3.yaml`
- [~] `ccao-f/questions-vi/all/d4.yaml`
- [~] `ccao-f/questions-vi/all/d5.yaml`
- [~] `ccao-f/questions-vi/all/d6.yaml`
- [~] `ccao-f/questions-vi/generated/d1.yaml`
- [~] `ccao-f/questions-vi/generated/d2.yaml`
- [~] `ccao-f/questions-vi/generated/d3.yaml`
- [~] `ccao-f/questions-vi/generated/d4.yaml`
- [~] `ccao-f/questions-vi/generated/d5.yaml`
- [~] `ccao-f/questions-vi/generated/d6.yaml`

### Task 2 — ccdv-f (22 files)

- [~] `ccdv-f/questions-vi/practical-01.yaml`
- [~] `ccdv-f/questions-vi/practical-02.yaml`
- [~] `ccdv-f/questions-vi/practical-03.yaml`
- [~] `ccdv-f/questions-vi/practical-04.yaml`
- [~] `ccdv-f/questions-vi/practical-05.yaml`
- [~] `ccdv-f/questions-vi/practical-06.yaml`
- [~] `ccdv-f/questions-vi/all/d1.yaml`
- [~] `ccdv-f/questions-vi/all/d2.yaml`
- [~] `ccdv-f/questions-vi/all/d3.yaml`
- [~] `ccdv-f/questions-vi/all/d4.yaml`
- [~] `ccdv-f/questions-vi/all/d5.yaml`
- [~] `ccdv-f/questions-vi/all/d6.yaml`
- [~] `ccdv-f/questions-vi/all/d7.yaml`
- [~] `ccdv-f/questions-vi/all/d8.yaml`
- [~] `ccdv-f/questions-vi/generated/d1.yaml`
- [~] `ccdv-f/questions-vi/generated/d2.yaml`
- [~] `ccdv-f/questions-vi/generated/d3.yaml`
- [~] `ccdv-f/questions-vi/generated/d4.yaml`
- [~] `ccdv-f/questions-vi/generated/d5.yaml`
- [~] `ccdv-f/questions-vi/generated/d6.yaml`
- [~] `ccdv-f/questions-vi/generated/d7.yaml`
- [~] `ccdv-f/questions-vi/generated/d8.yaml`

### Task 3 — cca-f (38 files)

- [~] `cca-f/questions-vi/practical-01.yaml`
- [~] `cca-f/questions-vi/practical-02.yaml`
- [~] `cca-f/questions-vi/practical-03.yaml`
- [~] `cca-f/questions-vi/practical-04.yaml`
- [~] `cca-f/questions-vi/practical-05.yaml`
- [~] `cca-f/questions-vi/practical-06.yaml` — q001–q010 da dich theo ghi nhan cu; q011–q058 con nguyen van ban EN.
- [ ] `cca-f/questions-vi/practical-07.yaml`
- [ ] `cca-f/questions-vi/practical-08.yaml`
- [ ] `cca-f/questions-vi/practical-09.yaml`
- [ ] `cca-f/questions-vi/practical-10.yaml`
- [ ] `cca-f/questions-vi/practical-11.yaml`
- [ ] `cca-f/questions-vi/practical-12.yaml`
- [ ] `cca-f/questions-vi/practical-13.yaml`
- [ ] `cca-f/questions-vi/practical-14.yaml`
- [ ] `cca-f/questions-vi/practical-15.yaml`
- [ ] `cca-f/questions-vi/practical-16.yaml`
- [ ] `cca-f/questions-vi/practical-17.yaml`
- [~] `cca-f/questions-vi/practical-18.yaml`
- [ ] `cca-f/questions-vi/practical-19.yaml`
- [ ] `cca-f/questions-vi/practical-20.yaml`
- [ ] `cca-f/questions-vi/practical-21.yaml`
- [ ] `cca-f/questions-vi/practical-22.yaml`
- [ ] `cca-f/questions-vi/practical-23.yaml`
- [~] `cca-f/questions-vi/practical-24.yaml`
- [ ] `cca-f/questions-vi/practical-25.yaml`
- [~] `cca-f/questions-vi/practical-26.yaml`
- [~] `cca-f/questions-vi/practical-27.yaml`
- [~] `cca-f/questions-vi/practical-28.yaml`
- [~] `cca-f/questions-vi/all/d1.yaml`
- [~] `cca-f/questions-vi/all/d2.yaml`
- [~] `cca-f/questions-vi/all/d3.yaml`
- [~] `cca-f/questions-vi/all/d4.yaml`
- [~] `cca-f/questions-vi/all/d5.yaml`
- [~] `cca-f/questions-vi/generated/d1.yaml`
- [~] `cca-f/questions-vi/generated/d2.yaml`
- [~] `cca-f/questions-vi/generated/d3.yaml`
- [~] `cca-f/questions-vi/generated/d4.yaml`
- [~] `cca-f/questions-vi/generated/d5.yaml`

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
