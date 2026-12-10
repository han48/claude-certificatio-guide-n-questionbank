# Ke hoach dich cau hoi sang tieng Nhat

Trang thai tong the: **[~] Dang thuc hien theo thu tu task**

Task 0 da hoan tat. Task 1 (`ccao-f`) la task tiep theo theo thu tu bat buoc. Audit da tim thay 66/114 file JP co noi dung va qua kiem tra cau truc; cac file nay duoc ghi trong tracker nhung chua duoc danh dau hoan tat neu chua co QA ngon ngu. Hai file `cca-f/questions-ja/all/d1.yaml` va `d2.yaml` con 529 cau giu nguyen stem tieng Anh.

Thu tu uu tien bat buoc:

1. `ccao-f`
2. `ccdv-f`
3. `cca-f`
4. `ccdv-p`
5. `ccar-p`

Sau 5 certification hoan tat moi chay QA cheo va nghiem thu.

## Nguy tac bat buoc

- Dich toan bo bang AI.
- Dung AI cua Copilot trong phien lam viec nay; moi batch dich duoc yeu cau va kiem soat truc tiep qua chat.
- Khong goi tool dich tu dong.
- Khong goi API Google Translate, DeepL, Azure Translator hay dich vu translation API khac.
- Khong dung AI local, mo hinh local, script sinh ban dich, scraper dich hang loat hoac heuristic thay the dich.
- Khong dung ky thuat thay chuoi hang loat de dich.
- Khong thay doi truc tiep tat ca file bang mot lenh auto-translation.
- Khong dua noi dung cau hoi len dich vu ben ngoai ngoai Copilot duoc phep trong phien lam viec.
- Chi tach batch nho de dich va QA; moi batch phai co kiem tra hoan tat truoc khi bat dau batch tiep theo.
- Thuc hien cac task theo dung thu tu 0 → 1 → 2 → 3 → 4 → 5 → QA cheo → Nghiem thu cuoi. Khong bat dau task certification tiep theo cho den khi task hien tai hoan tat va duoc danh dau `[x]`.
- Trong task certification, xu ly file theo thu tu trong tracker. Chi chuyen sang file tiep theo sau khi file hien tai da dich day du va QA dat.
- Danh dau `[x]` o tracker file ngay khi file da dich day du va pass ca QA cau truc lan QA ngon ngu; file dang xu ly hoac con cho reviewer danh dau `[~]`; file chua co ban dich de `[ ]`.
- Danh dau task `[x]` chi khi tat ca file trong task da `[x]` va cac dieu kien hoan tat cua task dat. Khong danh dau task hoan tat chi dua tren mot vai file da xong.
- File da duoc dich tu truoc co the duoc ghi nhan trong tracker, nhung khong lam thay doi thu tu task. Khong bat dau task certification sau truoc khi task hien tai hoan tat.
- Tracker o cuoi ke hoach la nguon chinh xac ve tien do. `[~]` phan biet file da co noi dung/QA cau truc nhung chua QA ngon ngu, file dich mot phan, hoac file dang xu ly.

## Nguyen tac giu nghia

- Dich theo nghia, khong dich chu ky tu.
- Giu nguyen ma cau hoi, ID, keys YAML, options letter, `correct`, `source`, `tags`, code block, API/tool name va ky hieu ky thuat.
- Dich cac truong noi dung:
  - `stem`
  - `question`
  - `scenario`
  - `options`
  - `explanation`
  - `why_not`
  - `domain`
- Khong thay doi logic cau hoi.
- Khong thay doi dap an dung.
- Khong them hoac bo options.
- Khong dich sai loi logic, phu dinh, cau chon 2, dieu kien bat buoc va ngoai le.
- Giu ten rieng, ten san pham, ten tool va ten API neu khong co ten Nhat chinh thuc.
- Giu nguyen:
  - `stop_reason`
  - `tool_use`
  - `end_turn`
  - `pause_turn`
  - `max_tokens`
  - `usage`
  - `CLAUDE.md`
  - Ten MCP tools va ten ham trong code
- Quy uoc thuat ngu Nhat mac dinh: `agent` → エージェント, `subagent` → サブエージェント, `coordinator` → コーディネーター, `tool` → ツール, `prompt` → プロンプト, `context window` → コンテキストウィンドウ, `workflow` → ワークフロー. Giu ten rieng, ten API va identifier trong code.

## Quy uoc tieng Nhat

- Dung kanji, hiragana va katakana cho vay muon, co nhat quan.
- Giu dong nhat ten ky thuat giua cac certificate.
- Dung mot cach viet tieng Nhat nhat quan cho cung thuat ngu.
- Giu cau hoi ro rang; tranh:
  - them bot y nghia so it/so nhieu khi chuyen sang tieng Nhat.
  - cau qua dai, co the tach dong neu can.
  - thay doi nghia giua "duoc", "nen", "bat buoc" va "co the".
  - lam mat quy tac phu dinh trong `why_not`.
- Giu code block va chuoi trong quote/double quote gan nhu nguyen, chi dich nhan xet ngoai code.

## Quy tac bat dau task

Truoc moi task:

1. Xac nhan task hien tai la task dau tien chua hoan tat theo thu tu uu tien; khong nhay task.
2. Doc checklist task va tracker file cua certification do.
3. Doc file EN va JP tuong ung truoc khi dich.
4. Xu ly tung file va batch nho theo thu tu trong tracker.
5. QA tung batch ngay lap tuc; QA toan file truoc khi danh dau file `[x]`.
6. Cap nhat tracker file va nhat ky batch ngay sau khi QA dat.
7. Danh dau task `[x]` chi khi moi file trong task da `[x]` va cac dieu kien hoan tat da dat.
8. Khong quay lai sua batch da xanh neu khong phat hien loi moi.

## Trang thai coverage hien tai

So lieu audit hien tai:

- Tong cong: 66/114 file co ban JP, 48 file chua co; 64 file co du cau truc va stem khac EN, 2 file partial.
- `ccao-f`: 12/16 file co; practical 24/124 cau, all 149/213, generated 145/145.
- `ccdv-f`: 11/22 file co; practical 0/336 cau, all 57/401, generated 148/148.
- `cca-f`: 7/38 file co; practical 0/1336 cau, all 648/1577 ban ghi, generated 150/150. Trong all/d1 va all/d2, 529/648 ban ghi co stem va explanation trung nguyen van ban EN; chi 119/648 stem khac EN.
- `ccdv-p`: 20/20 file co; practical 70/70 cau, all 30/30, generated 152/152.
- `ccar-p`: 16/18 file co; practical 150/290 cau, all 110/110, generated 150/150.

So luong cau o tren la so ban ghi co mat trong file JP, khong dong nghia voi so cau da duoc QA ngon ngu. Audit cau truc da parse YAML va doi chieu ID/order, correct, so option, metadata va truong noi dung; audit nay khong thay the reviewer doc ban dich.

Can khoi phuc cac file JP thieu thay vi tao file moi voi cau truc khac.

## Task 0 - Chuẩn bị quy tắc dịch

Trang thai: `[x]`

- [x] Khoa template YAML va quy tac schema.
- [x] Xac dinh cac truong bat buoc cua tung loai cau hoi.
- [x] Ghi quy uoc thuat ngu chung cho Claude, Agent SDK, MCP, context, tool, subagent, coordinator, stop_reason va cac khai niem lien quan.
- [x] Xac dinh cach viet nhat quan:
  - agent, subagent, coordinator
  - tool va API
  - prompt va system prompt
  - context window
  - workflow
- [x] Chot quy tac giu nguyen/dich cho code, command, ten san pham va ten API.
- [x] Chot quy tac QA va cach ghi chu batch da hoan tat.

Cong viec hoan tat khi:

- [x] Quy uoc thuat ngu va checklist QA da duoc ghi trong ke hoach.
- [x] Quy tac giu nguyen/dich cho cac identifier ky thuat da ro.
- [x] Cach viet thuat ngu nhat quan giua cac certification da duoc xac dinh.

## Task 1 - Dịch ccao-f

Trang thai: `[~] Task tiep theo; 12/16 file da co noi dung, 4 file con thieu`

- [x] Liet ke tat ca file JP va so sanh voi file EN.
- [ ] Tao cac file JP con thieu cho practical/all/generated.
- [ ] Dich batch nho 1-2 file.
- [ ] So sanh ID va cau truc voi `questions/*`.
- [ ] QA tung batch truoc khi dich batch tiep.
- [ ] Xac nhan khong con placeholder hoac truong noi dung trong.
- [ ] Xac nhan cac answer letter khong thay doi.
- [ ] Xac nhan `correct`, `source`, `tags` va metadata khong thay doi.
- [ ] Dan dau file da QA hoan tat.

Danh sach file theo doi chi tiet: xem tracker cuoi ke hoach.

Tien do: practical 2/4 file, all 4/6 file, generated 6/6 file co noi dung; cac file co noi dung dang cho QA ngon ngu.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 2 - Dịch ccdv-f

Trang thai: `[ ] Chua den luot theo thu tu`

Uu tien cao:

- [ ] Phuc hoi day du 336 practical cau trong JP.
- [ ] Kiem tra cac all/generated co placeholder BAR, TECHn, TKn, ECH1 hoac text khong hoan chinh.
- [ ] Khong dich placeholder; lay lai cau EN va yeu cau AI dich lai ca cau lien quan.

Sau do:

- [ ] Liet ke tat ca file `practical`, `all`, `generated`.
- [ ] Tao cac file JP con thieu.
- [ ] Dich batch nho.
- [ ] So sanh ky thuat va nghia cau voi EN.
- [ ] QA tung batch.
- [ ] Kiem tra code block, endpoint, MCP, permission va configuration khong bi dich sai.

Danh sach file theo doi chi tiet: xem tracker cuoi ke hoach.

Tien do hien tai: 11/22 file co noi dung (3 all, 8 generated); 11 file con thieu.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 3 - Dịch cca-f

Trang thai: `[ ] Chua den luot theo thu tu`

Uu tien cao:

- [ ] Tao day du 28 practical JP con thieu.
- [ ] Dich lai 529 ban ghi con trung nguyen van ban EN trong `all/d1.yaml` va `all/d2.yaml`; QA phan con lai.
- [ ] Kiem tra generated da co day du.
- [ ] Tao lai file JP neu cau truc khong khop EN; khong ghep tay.

Sau do:

- [ ] Liet ke tat ca file `practical`, `all`, `generated`.
- [ ] Dich batch nho.
- [ ] QA tung batch.
- [ ] Kiem tra id va dap an dung.
- [ ] Kiem tra cac cau da dich lai khong bi lap lai.

Danh sach file theo doi chi tiet: xem tracker cuoi ke hoach.

Tien do hien tai: 7/38 file co noi dung (2 all partial, 5 generated); 31 file con thieu.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 4 - Dịch ccdv-p

Trang thai: `[ ] Chua den luot theo thu tu`

- [ ] Liet ke tat ca file JP va EN.
- [ ] Kiem tra va bo sung cac cau con English neu co.
- [ ] Dich batch nho neu can sua.
- [ ] QA tung batch.
- [ ] Bao dam ten metric, SLO, timeout, token, provider va mode khong bi thay doi sai nghia.
- [ ] Kiem tra so lieu, nguong va so luong dap an khong thay doi.
- [ ] Danh dau file da hoan tat.

Danh sach file theo doi chi tiet: xem tracker cuoi ke hoach.

Tien do hien tai: 20/20 file co noi dung va qua QA cau truc; QA ngon ngu chua duoc ghi nhan.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## Task 5 - Dịch ccar-p

Trang thai: `[ ] Chua den luot theo thu tu`

- [ ] Liet ke tat ca file JP va EN.
- [ ] Bo sung 140 practical con thieu neu can.
- [ ] Dich batch nho.
- [ ] QA tung batch.
- [ ] Kiem tra domain, stakeholder, lifecycle va compliance terms.
- [ ] Kiem tra cac cau kieu scenario va multiple-select.
- [ ] Bao dam cau tra loi dung va why-not khong bi thay doi nghia.
- [ ] Danh dau file da hoan tat.

Danh sach file theo doi chi tiet: xem tracker cuoi ke hoach.

Tien do hien tai: 16/18 file co noi dung va qua QA cau truc; practical-03/04 con thieu.

Cong viec hoan tat khi tat ca checkbox tren da xanh.

## QA sau moi batch

Moi batch bat buoc pass:

- [ ] File JP co ton tai.
- [ ] YAML parse duoc.
- [ ] So ID EN - JP bang nhau.
- [ ] Khong co ID EN thieu.
- [ ] Khong co ID JP thua.
- [ ] Khong co duplicate ID.
- [ ] Stem khong trong.
- [ ] Option khong trong.
- [ ] Explanation khong trong neu EN co.
- [ ] Correct khong thay doi.
- [ ] Correct letters hop le voi so option.
- [ ] So option JP bang EN.
- [ ] Why-not ton tai va kha dung neu EN co.
- [ ] Khong con placeholder `BAR`, `TECHn`, `TKn`, `ECH1`.
- [ ] Khong con English hoac text khong chu y ngoai ten thuat ngu duoc phep.
- [ ] Ten thuat ngu ky thuat dung nhat quan.
- [ ] Code block va command khong bi thay doi nghia.
- [ ] Nghia multiple-choice khong thay doi.
- [ ] Reviewer da doc lai loi dao ngu, phu dinh va ngu canh.

## QA cheo toan bo

Trang thai: `[ ]`

Chi bat dau khi 5 task dich da xong.

- [ ] Chay YAML parser cho tat ca file JP.
- [ ] Kiem tra parity file EN - JP.
- [ ] Kiem tra parity ID EN - JP.
- [ ] Kiem tra schema cua moi cau.
- [ ] Tim placeholder va token ro ri.
- [ ] Tim stem/options/explanation con trong.
- [ ] Tim text EN con lai ngoai ten thuat ngu duoc phep.
- [ ] So sanh tat ca `correct`.
- [ ] So sanh so option va vi tri option dung.
- [ ] Chay `build-questions-js.py`.
- [ ] Kiem tra `QUESTION_DATA_JA` duoc build.
- [ ] Thu nghiem tieng Nhat tren giao dien.

QA cheo hoan tat khi tat ca checkbox tren da xanh.

## Nghiem thu cuoi

Trang thai: `[ ]`

- [ ] 0 file JP thieu.
- [ ] 0 ID JP thieu hoac thua.
- [ ] 0 duplicate ID.
- [ ] 0 placeholder khong duoc phep.
- [ ] 0 truong bat buoc trong.
- [ ] 0 thay doi `correct` so voi EN.
- [ ] 0 loi YAML parse.
- [ ] 0 English khong chu y ngoai thuat ngu ky thuat.
- [ ] Giao dien tieng Nhat hien thi dung.
- [ ] `cca-f`, `ccao-f`, `ccar-p`, `ccdv-f`, `ccdv-p` da duoc QA.
- [ ] Moi van de cham da duoc ghi ro va xu ly.

## Quy tac dung lai

Dung lai va mo lai task khi:

- Tim thay placeholder duoc thay bang ky tu ky thuat.
- Tim thay cau hoi co logic khac EN.
- Dap an dung thay doi vi khong nhat quan nghia.
- Khong the xac dinh thuat ngu ky thuat tu EN.
- Mot cau co code, command, schema hoac cong thuc ma dich co the lam thay doi nghia.
- Mot batch qua lon va khong the QA day du.

Moi loi duoc ghi vao cung batch va danh dau:

- `[ ]` neu con can sua
- `[x]` sau khi da QA lai va xac nhan khong lap lai

## Mau ghi batch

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

## Tracker file theo certification

Tracker bao gom day du 114 file JP tuong ung voi cac file EN. `[x]` chi danh dau khi da dich day du, QA cau truc dat va reviewer da doc xac nhan chat luong/nghia. `[~]` la file da co noi dung nhung con cho QA ngon ngu, file partial, hoac file dang xu ly. `[ ]` la file chua co ban dich.

Audit hien tai cho thay 64 file da co noi dung, YAML/schema va parity co ban dat, khong co stem trung nguyen van ban EN; tuy nhien chua co log QA ngon ngu nen de `[~]`, khong danh dau `[x]`. Hai file `cca-f/questions-ja/all/d1.yaml` va `d2.yaml` la partial: lan luot 272/350 va 257/298 stem van trung nguyen van ban EN. Cac file con lai chua co tren dia duoc danh dau `[ ]`.

### `ccao-f`

- [ ] `ccao-f/questions-ja/practical-01.yaml`
- [~] `ccao-f/questions-ja/practical-02.yaml` — co ban dich; QA cau truc dat, cho reviewer.
- [ ] `ccao-f/questions-ja/practical-03.yaml`
- [~] `ccao-f/questions-ja/practical-04.yaml` — co ban dich; QA cau truc dat, cho reviewer.
- [~] `ccao-f/questions-ja/all/d1.yaml`
- [~] `ccao-f/questions-ja/all/d2.yaml`
- [~] `ccao-f/questions-ja/all/d3.yaml`
- [~] `ccao-f/questions-ja/all/d4.yaml`
- [ ] `ccao-f/questions-ja/all/d5.yaml`
- [ ] `ccao-f/questions-ja/all/d6.yaml`
- [~] `ccao-f/questions-ja/generated/d1.yaml`
- [~] `ccao-f/questions-ja/generated/d2.yaml`
- [~] `ccao-f/questions-ja/generated/d3.yaml`
- [~] `ccao-f/questions-ja/generated/d4.yaml`
- [~] `ccao-f/questions-ja/generated/d5.yaml`
- [~] `ccao-f/questions-ja/generated/d6.yaml`

### `ccdv-f`

- [ ] `ccdv-f/questions-ja/practical-01.yaml`
- [ ] `ccdv-f/questions-ja/practical-02.yaml`
- [ ] `ccdv-f/questions-ja/practical-03.yaml`
- [ ] `ccdv-f/questions-ja/practical-04.yaml`
- [ ] `ccdv-f/questions-ja/practical-05.yaml`
- [ ] `ccdv-f/questions-ja/practical-06.yaml`
- [ ] `ccdv-f/questions-ja/all/d1.yaml`
- [ ] `ccdv-f/questions-ja/all/d2.yaml`
- [~] `ccdv-f/questions-ja/all/d3.yaml`
- [~] `ccdv-f/questions-ja/all/d4.yaml`
- [ ] `ccdv-f/questions-ja/all/d5.yaml`
- [ ] `ccdv-f/questions-ja/all/d6.yaml`
- [~] `ccdv-f/questions-ja/all/d7.yaml`
- [ ] `ccdv-f/questions-ja/all/d8.yaml`
- [~] `ccdv-f/questions-ja/generated/d1.yaml`
- [~] `ccdv-f/questions-ja/generated/d2.yaml`
- [~] `ccdv-f/questions-ja/generated/d3.yaml`
- [~] `ccdv-f/questions-ja/generated/d4.yaml`
- [~] `ccdv-f/questions-ja/generated/d5.yaml`
- [~] `ccdv-f/questions-ja/generated/d6.yaml`
- [~] `ccdv-f/questions-ja/generated/d7.yaml`
- [~] `ccdv-f/questions-ja/generated/d8.yaml`

### `cca-f`

- [ ] `cca-f/questions-ja/practical-01.yaml`
- [ ] `cca-f/questions-ja/practical-02.yaml`
- [ ] `cca-f/questions-ja/practical-03.yaml`
- [ ] `cca-f/questions-ja/practical-04.yaml`
- [ ] `cca-f/questions-ja/practical-05.yaml`
- [ ] `cca-f/questions-ja/practical-06.yaml`
- [ ] `cca-f/questions-ja/practical-07.yaml`
- [ ] `cca-f/questions-ja/practical-08.yaml`
- [ ] `cca-f/questions-ja/practical-09.yaml`
- [ ] `cca-f/questions-ja/practical-10.yaml`
- [ ] `cca-f/questions-ja/practical-11.yaml`
- [ ] `cca-f/questions-ja/practical-12.yaml`
- [ ] `cca-f/questions-ja/practical-13.yaml`
- [ ] `cca-f/questions-ja/practical-14.yaml`
- [ ] `cca-f/questions-ja/practical-15.yaml`
- [ ] `cca-f/questions-ja/practical-16.yaml`
- [ ] `cca-f/questions-ja/practical-17.yaml`
- [ ] `cca-f/questions-ja/practical-18.yaml`
- [ ] `cca-f/questions-ja/practical-19.yaml`
- [ ] `cca-f/questions-ja/practical-20.yaml`
- [ ] `cca-f/questions-ja/practical-21.yaml`
- [ ] `cca-f/questions-ja/practical-22.yaml`
- [ ] `cca-f/questions-ja/practical-23.yaml`
- [ ] `cca-f/questions-ja/practical-24.yaml`
- [ ] `cca-f/questions-ja/practical-25.yaml`
- [ ] `cca-f/questions-ja/practical-26.yaml`
- [ ] `cca-f/questions-ja/practical-27.yaml`
- [ ] `cca-f/questions-ja/practical-28.yaml`
- [~] `cca-f/questions-ja/all/d1.yaml` — partial: 272/350 stem van trung nguyen van ban EN.
- [~] `cca-f/questions-ja/all/d2.yaml` — partial: 257/298 stem van trung nguyen van ban EN.
- [ ] `cca-f/questions-ja/all/d3.yaml`
- [ ] `cca-f/questions-ja/all/d4.yaml`
- [ ] `cca-f/questions-ja/all/d5.yaml`
- [~] `cca-f/questions-ja/generated/d1.yaml`
- [~] `cca-f/questions-ja/generated/d2.yaml`
- [~] `cca-f/questions-ja/generated/d3.yaml`
- [~] `cca-f/questions-ja/generated/d4.yaml`
- [~] `cca-f/questions-ja/generated/d5.yaml`

### `ccdv-p`

- [~] `ccdv-p/questions-ja/practical-01.yaml`
- [~] `ccdv-p/questions-ja/practical-02.yaml`
- [~] `ccdv-p/questions-ja/practical-03.yaml`
- [~] `ccdv-p/questions-ja/practical-04.yaml`
- [~] `ccdv-p/questions-ja/all/d1.yaml`
- [~] `ccdv-p/questions-ja/all/d2.yaml`
- [~] `ccdv-p/questions-ja/all/d3.yaml`
- [~] `ccdv-p/questions-ja/all/d4.yaml`
- [~] `ccdv-p/questions-ja/all/d5.yaml`
- [~] `ccdv-p/questions-ja/all/d6.yaml`
- [~] `ccdv-p/questions-ja/all/d7.yaml`
- [~] `ccdv-p/questions-ja/all/d8.yaml`
- [~] `ccdv-p/questions-ja/generated/d1.yaml`
- [~] `ccdv-p/questions-ja/generated/d2.yaml`
- [~] `ccdv-p/questions-ja/generated/d3.yaml`
- [~] `ccdv-p/questions-ja/generated/d4.yaml`
- [~] `ccdv-p/questions-ja/generated/d5.yaml`
- [~] `ccdv-p/questions-ja/generated/d6.yaml`
- [~] `ccdv-p/questions-ja/generated/d7.yaml`
- [~] `ccdv-p/questions-ja/generated/d8.yaml`

### `ccar-p`

- [~] `ccar-p/questions-ja/practical-01.yaml`
- [~] `ccar-p/questions-ja/practical-02.yaml`
- [ ] `ccar-p/questions-ja/practical-03.yaml`
- [ ] `ccar-p/questions-ja/practical-04.yaml`
- [~] `ccar-p/questions-ja/all/d1.yaml`
- [~] `ccar-p/questions-ja/all/d2.yaml`
- [~] `ccar-p/questions-ja/all/d3.yaml`
- [~] `ccar-p/questions-ja/all/d4.yaml`
- [~] `ccar-p/questions-ja/all/d5.yaml`
- [~] `ccar-p/questions-ja/all/d6.yaml`
- [~] `ccar-p/questions-ja/all/d7.yaml`
- [~] `ccar-p/questions-ja/generated/d1.yaml`
- [~] `ccar-p/questions-ja/generated/d2.yaml`
- [~] `ccar-p/questions-ja/generated/d3.yaml`
- [~] `ccar-p/questions-ja/generated/d4.yaml`
- [~] `ccar-p/questions-ja/generated/d5.yaml`
- [~] `ccar-p/questions-ja/generated/d6.yaml`
- [~] `ccar-p/questions-ja/generated/d7.yaml`
