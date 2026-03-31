import streamlit as st
from PIL import Image
from io import BytesIO

# ✅ Online icon (no local file needed)
icon_url = "https://cdn-icons-png.flaticon.com/512/685/685655.png"

st.set_page_config(
    page_title="Image Converter",
    page_icon=icon_url,
    layout="wide"
)

# ✅ Logo inside page
st.image(icon_url, width=100)

st.title("🖼️ Image Format Converter")
st.write("Upload an image, choose output format and resize options, then convert!")

# --- Resize function ---
def resize_image(img, max_size):
    width, height = img.size
    if max(width, height) <= max_size:
        return img
    ratio = max_size / max(width, height)
    new_size = (int(width * ratio), int(height * ratio))
    return img.resize(new_size, Image.LANCZOS)

# --- Columns ---
left_col, right_col = st.columns([2,1])

# --- Right column: controls ---
with right_col:
    st.header("Conversion Options")
    uploaded_file = st.file_uploader(
        "Browse image", 
        type=["jpg","jpeg","png","gif","bmp","tiff"]
    )

    if uploaded_file:
        file_ext = uploaded_file.name.rsplit(".",1)[1].upper()
        all_formats = ["PNG","JPG","GIF","BMP","TIFF"]
        output_formats = [f for f in all_formats if f != file_ext]
        target_format = st.selectbox("Select output format", output_formats)

        resize_option = st.selectbox(
            "Resize image",
            ["No resizing","100x100","200x200","400x400","800x800"]
        )

# --- Left column: preview ---
with left_col:
    if uploaded_file:
        img = Image.open(uploaded_file)

        if resize_option != "No resizing":
            max_size = int(resize_option.split("x")[0])
            img = resize_image(img, max_size)

        st.subheader("Preview")
        st.image(img, use_column_width=True)

# --- Convert & download ---
with right_col:
    if uploaded_file and st.button("Convert Image"):
        img_to_save = img.convert("RGB")
        original_name = uploaded_file.name.rsplit(".",1)[0]
        output_filename = f"{original_name}.{target_format.lower()}"

        # ✅ Use in-memory buffer
        buffer = BytesIO()

        if target_format == "JPG":
            img_to_save.save(buffer, format=target_format, quality=95, optimize=True)
        else:
            img_to_save.save(buffer, format=target_format)

        buffer.seek(0)

        st.download_button(
            label=f"Download {output_filename}",
            data=buffer,
            file_name=output_filename,
            mime=f"image/{target_format.lower()}"
        )

        st.success(f"✅ Conversion complete: {output_filename}")