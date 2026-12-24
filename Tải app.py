import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")


# Dữ liệu minh họa của 10 sinh viên (thay bằng dữ liệu thực tế nếu có)
df = pd.DataFrame({
    "Ho_ten": ['Nguyễn Văn An', 'Trần Thị Bình', 'Lê Minh Châu', 'Phạm Quốc Dũng', 'Hoàng Thu Hà', 'Võ Gia Huy', 'Đặng Ngọc Lan', 'Bùi Anh Minh', 'Đỗ Thảo My', 'Phan Đức Nam'],
    "Chuyen_can": [9, 8, 10, 7, 6, 9, 8, 5, 10, 4],
    "Giua_ky": [8, 7, 9, 6, 5, 8, 7, 4, 9, 3],
    "Cuoi_ky": [9, 8, 9, 7, 4, 8, 6, 5, 10, 4],
})

df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5: return "Giỏi"
    if diem >= 7.0: return "Khá"
    if diem >= 5.0: return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df.rename(columns={"Ho_ten":"Họ tên", "Chuyen_can":"Chuyên cần", "Giua_ky":"Giữa kỳ", "Cuoi_ky":"Cuối kỳ", "Tong_ket":"Tổng kết", "Xep_loai":"Xếp loại"}), use_container_width=True, hide_index=True)

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình", f"{df['Tong_ket'].mean():.2f}")
max_row = df.loc[df['Tong_ket'].idxmax()]
min_row = df.loc[df['Tong_ket'].idxmin()]
c2.metric("Cao nhất", f"{max_row['Tong_ket']:.2f}", help=max_row['Ho_ten'])
c2.caption(max_row['Ho_ten'])
c3.metric("Thấp nhất", f"{min_row['Tong_ket']:.2f}", help=min_row['Ho_ten'])
c3.caption(min_row['Ho_ten'])
c4.metric("Số sinh viên đạt", f"{(df['Tong_ket'] >= 5).sum()}/{len(df)}")

st.subheader("Tra cứu sinh viên")
selected = st.selectbox("Chọn sinh viên", df['Ho_ten'].tolist())
sv = df.loc[df['Ho_ten'] == selected].iloc[0]
st.write(f"**Chuyên cần:** {sv['Chuyen_can']} | **Giữa kỳ:** {sv['Giua_ky']} | **Cuối kỳ:** {sv['Cuoi_ky']} | **Tổng kết:** {sv['Tong_ket']:.2f} | **Xếp loại:** {sv['Xep_loai']}")

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(11, 5))
ax.bar(df['Ho_ten'], df['Tong_ket'], color='steelblue')
ax.set(title='Điểm tổng kết của 10 sinh viên', xlabel='Sinh viên', ylabel='Điểm tổng kết', ylim=(0, 10))
plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
fig.tight_layout()
st.pyplot(fig)

st.markdown("<small>Người thực hiện: [ĐIỀN HỌ TÊN] | MSSV: [ĐIỀN MSSV]</small>", unsafe_allow_html=True)
