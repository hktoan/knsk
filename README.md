# Tra cứu bộ dụng cụ

Trang tra cứu 3 tầng: khoa, bộ dụng cụ, món dụng cụ. `index.html` là mã nguồn của trang, chạy dưới dạng Claude artifact (dữ liệu nằm trong `db`, ảnh nằm trong `assets` của artifact, không nằm trong kho mã này).

- `base/{id}`: col, rows `[...]` là danh sách nạp sẵn; tài liệu riêng bên dưới cùng id sẽ đè lên, `deleted: true` là đã xóa
- `base/{id}` với col `pics`: pics `{khóa: {photo, thumb}}`, map `{id món: khóa}` là ảnh minh họa dùng chung theo loại; món có ảnh riêng thì dùng ảnh riêng
- `departments/{id}`: name, note
- `sets/{id}`: dept, group, name, code, note, photo, thumb, lines `[{item, qty, note}]`
- `items/{id}`: name, code, brand, spec, stock, note, photo, thumb
