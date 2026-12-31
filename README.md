# Tra cứu bộ dụng cụ

Trang tra cứu 3 tầng: khoa, bộ dụng cụ, món dụng cụ. `index.html` là mã nguồn của trang, chạy dưới dạng Claude artifact (dữ liệu nằm trong `db`, ảnh nằm trong `assets` của artifact, không nằm trong kho mã này).

- `departments/{id}`: name, note
- `sets/{id}`: dept, name, code, note, photo, thumb, lines `[{item, qty}]`
- `items/{id}`: name, code, spec, stock, note, photo, thumb
