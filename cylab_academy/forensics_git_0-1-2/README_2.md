# Writeup: Forensics Git 2 (picoCTF 2026)

* **Mảng:** Forensics (Disk Forensics & Git Internals)
* **Mục tiêu:** Khôi phục dữ liệu từ một Git repository bị phá hoại nửa chừng bên trong disk image.
* **Gợi ý của đề:** *"We think the deletion was interrupted before any git objects were touched."*

## 1. Bóc tách Disk Image và tìm hiện trường

Kiểm tra cấu trúc phân vùng của file `disk.img` bằng The Sleuth Kit (`mmls`) hoặc `fdisk -l`:

```bash
mmls disk.img
```

Kết quả cho thấy `disk.img` sử dụng bảng phân vùng DOS (sector size 512 bytes) với phân vùng Linux chính (`0x83`) bắt đầu từ sector **`1140736`**.

Trích xuất toàn bộ dữ liệu từ phân vùng này ra thư mục làm việc để phân tích an toàn mà không làm thay đổi file gốc:

```bash
mkdir extracted_files
tsk_recover -e -o 1140736 disk.img extracted_files/
```

*(Ngoài ra có thể mount read-only với byte offset `1140736 * 512 = 584056832`: `sudo mount -o loop,ro,offset=584056832 disk.img /mnt/p3`)*

Di chuyển tới thư mục chứa repository của người dùng `ctf-player`:

```bash
cd extracted_files/home/ctf-player/Code/killer-chat-app/
ls -la
```

Tại đây có thư mục ẩn `.git/`, các file thực thi `client`, `server` và thư mục `logs/` chứa `1.txt`, `2.txt`, `4.txt` (**khuyết mất `3.txt`**).

## 2. Chẩn đoán vấn đề: Vì sao lệnh Git thông thường thất bại?

Khi thử kiểm tra trạng thái repo bằng lệnh quen thuộc:

```bash
git status
# fatal: not a git repository (or any of the parent directories): .git
```

Nguyên nhân là kẻ tấn công đang xóa dở thư mục `.git/`, làm mất các thư mục tham chiếu (`.git/refs/heads` và `.git/refs/tags`), khiến Git không còn nhận diện đây là một repo hợp lệ. Tuy nhiên, theo gợi ý của đề, kho lưu trữ cốt lõi `.git/objects/` vẫn còn nguyên vẹn.

Để Git CLI hoạt động trở lại, ta tạo lại cấu trúc thư mục `refs` bị thiếu:

```bash
mkdir -p .git/refs/heads .git/refs/tags
git status
# On branch master
# No commits yet
```

Lúc này `git status` chạy được nhưng `git log` vẫn trống rỗng vì `refs` không trỏ tới bất kỳ commit nào. Để tìm `logs/3.txt`, ta phải bỏ qua các lệnh bề mặt (*Porcelain*) và dùng lệnh cấp thấp (*Plumbing*) đọc thẳng vào cơ sở dữ liệu CAS trong `.git/objects/`.

## 3. Khai thác Git Object Database

### Cách 1: Lần theo đồ thị Commit -> Tree -> Blob (Hiểu rõ ngữ cảnh)

Liệt kê toàn bộ các object đang nằm rời trong `.git/objects/` và lọc ra những object có kiểu là `commit`:

```bash
find .git/objects/ -type f | grep -v "pack" | awk -F '/' '{print $(NF-1)$NF}' | xargs -I {} sh -c 'if [ "$(git cat-file -t {})" = "commit" ]; then echo "--- Commit: {} ---"; git cat-file -p {}; fi'
```

*(Hoặc dùng `git cat-file --batch-all-objects --batch-check | grep commit` để liệt kê nhanh mã hash của mọi commit)*

Trong danh sách commit in ra, nổi bật hai commit đáng ngờ:

* `e80b38b3322a5ba32ac07076ef5eeb4a59449875` — message: `Add secret hideout chat log`
* `2151ef0ccc15aed1ab88e1afdc7484aaeff211c4` — message: `Remove secret hideout log`

Kiểm tra danh sách file (cây thư mục `tree`) tại thời điểm commit `e80b38b...`:

```bash
git ls-tree -r e80b38b3322a5ba32ac07076ef5eeb4a59449875
```

Output cho thấy sự xuất hiện của `logs/3.txt` cùng mã hash `blob` của nó:

```text
100755 blob d7b4a371ebd23e682ffebc7ec355690fdc94fbd1    client
100644 blob aa1cc01687b4ec94faf9916c3fc6efd83f23b816    logs/1.txt
100644 blob f150f0b963ab3ee95ba5656212abd76d7f2fed2e    logs/2.txt
100644 blob 7178644433e7cb6da3adf028f1c80d382a18e7b6    logs/3.txt
100755 blob 71fd2fafcd5ebd62fbf857769c92a91225ab3954    server
```

Đọc nội dung của `logs/3.txt` thông qua mã hash blob (hoặc qua đường dẫn từ commit):

```bash
git cat-file -p 7178644433e7cb6da3adf028f1c80d382a18e7b6
```

Kết quả thu được đoạn log chứa flag:

```text
Rex: Meet at the old arcade basement for the secret hideout.
Jay: Ask Rusty at the door and use password picoCTF{...}.
Rex: Bring the decoder map so we can plan the route.
```

### Cách 2: Quét trực tiếp toàn bộ Object (Nhanh khi làm bài thi)

Khi đã dựng lại `.git/refs/heads` và `.git/refs/tags`, ta có thể xả toàn bộ nội dung mọi object trong `.git/objects/` và lọc chuỗi trực tiếp bằng một dòng lệnh:

```bash
git cat-file --batch-all-objects --batch | strings | grep -i "picoCTF"
```

## 4. Điểm cốt lõi cần nhớ

1. **Git là hệ thống CAS (Content-Addressable Storage):** Mọi `blob`, `tree`, `commit` đều là các object bất biến được lưu trong `.git/objects/` dưới dạng nén zlib.
2. **Xóa `refs` không làm mất dữ liệu:** Khi branch hoặc lịch sử bị xóa/reset, các object cũ chỉ trở thành *unreachable* (không có con trỏ trỏ tới) chứ chưa biến mất khỏi ổ đĩa cho tới khi lệnh `git gc` chạy.
3. **Dấu hiệu khuyết chuỗi:** Khi thấy các file đánh số `1.txt`, `2.txt`, `4.txt` bị thiếu số ở giữa, đó gần như chắc chắn là manh mối trực tiếp dẫn tới dữ liệu bị giấu.
