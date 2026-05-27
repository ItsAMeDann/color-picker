import streamlit as st
import numpy as np
from PIL import Image, ImageDraw
from sklearn.cluster import KMeans
from collections import Counter
import io

# Set page configurations
st.set_page_config(
    page_title="AI Dominant Color Palette Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium CSS overrides for sleek glassmorphic appearance
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

    /* General text font override */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    /* Main background gradient */
    .stApp {
        background: linear-gradient(135deg, #090d16 0%, #151030 100%);
        color: #f1f5f9;
    }

    /* Gradient header styling */
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 50%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.1rem;
        padding-bottom: 0.5rem;
    }

    .sub-title {
        font-size: 1.1rem;
        color: #94a3b8;
        font-weight: 300;
        margin-bottom: 2rem;
    }

    /* Sidebar adjustments */
    section[data-testid="stSidebar"] {
        background-color: #060913 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Sidebar titles */
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2 {
        color: #ffffff !important;
        font-weight: 600;
    }

    /* Info boxes styling */
    .info-box {
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 20px;
    }

    .info-title {
        font-weight: 600;
        color: #818cf8;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .info-text {
        font-size: 0.9rem;
        color: #cbd5e1;
        line-height: 1.5;
    }

    /* Custom layout containers */
    .section-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(12px);
    }

    .section-header {
        font-size: 1.3rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 16px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        padding-bottom: 8px;
    }

    /* File uploader customizing */
    div[data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.01) !important;
        border: 2px dashed rgba(99, 102, 241, 0.25) !important;
        border-radius: 14px !important;
        padding: 15px !important;
        transition: all 0.3s ease;
    }
    div[data-testid="stFileUploader"]:hover {
        border-color: #a855f7 !important;
        background: rgba(255, 255, 255, 0.03) !important;
    }
    div[data-testid="stFileUploader"] section {
        background-color: transparent !important;
    }

    /* Button and slider styling adjustments */
    button[data-testid="stBaseButton-secondary"] {
        background-color: #6366f1 !important;
        color: #ffffff !important;
        border: none !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        padding: 10px 24px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
    }
    button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #4f46e5 !important;
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(99, 102, 241, 0.4);
    }

    /* Footer styles */
    .app-footer {
        text-align: center;
        margin-top: 4rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        color: #64748b;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# Helper functions for processing
def rgb_to_hex(rgb):
    """Converts (R, G, B) tuple to #RRGGBB Hex string."""
    return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))

def extract_dominant_colors(image, num_colors=5):
    """
    Extracts the dominant colors from a PIL Image using K-Means Clustering.
    Resizes image beforehand to ensure rapid convergence and performance.
    """
    # Create copy and downscale to max 150x150 pixels for extreme performance
    img = image.copy()
    img.thumbnail((150, 150))
    
    # Ensure image is in RGB mode
    img_rgb = img.convert('RGB')
    
    # Convert PIL Image to a flat numpy array of pixels
    pixels = np.array(img_rgb)
    pixel_list = pixels.reshape(-1, 3)
    
    # Fit KMeans clustering model
    kmeans = KMeans(n_clusters=num_colors, n_init='auto', random_state=42)
    kmeans.fit(pixel_list)
    
    # Get cluster centroids and label counts
    centroids = kmeans.cluster_centers_
    labels = kmeans.labels_
    
    # Count occurrences of each cluster label
    label_counts = Counter(labels)
    total_pixels = len(pixel_list)
    
    # Sort centroids based on label counts descending (most dominant first)
    sorted_label_indices = sorted(label_counts.keys(), key=lambda x: label_counts[x], reverse=True)
    
    dominant_colors = []
    for idx in sorted_label_indices:
        rgb_val = centroids[idx]
        rgb_tuple = (int(rgb_val[0]), int(rgb_val[1]), int(rgb_val[2]))
        hex_val = rgb_to_hex(rgb_tuple)
        percentage = (label_counts[idx] / total_pixels) * 100
        
        dominant_colors.append({
            'rgb': rgb_tuple,
            'hex': hex_val,
            'percentage': percentage
        })
        
    return dominant_colors

def generate_combined_card(original_image, colors):
    """
    Generates a single combined PIL Image containing the original image
    with a horizontal strip of color palette blocks appended at the bottom.
    """
    w, h = original_image.size
    
    # Determine the height of the color bar (15% of original image height, bound between 60px and 160px)
    bar_height = int(h * 0.16)
    bar_height = max(60, min(160, bar_height))
    
    # Create a new blank canvas
    new_h = h + bar_height
    combined = Image.new("RGB", (w, new_h))
    
    # Paste the original image on the top
    combined.paste(original_image, (0, 0))
    
    # Draw color stripes side by side
    draw = ImageDraw.Draw(combined)
    num_colors = len(colors)
    stripe_width = w / num_colors
    
    for i, color_info in enumerate(colors):
        x_start = int(i * stripe_width)
        x_end = int((i + 1) * stripe_width) if i < num_colors - 1 else w
        
        draw.rectangle(
            [(x_start, h), (x_end, new_h)],
            fill=color_info['rgb']
        )
        
    return combined

def render_interactive_cards(colors):
    """
    Renders dynamic HTML/JS code inside st.components.v1.html to present 
    interactive, clickable dominant color details with custom copy-to-clipboard toast functionality.
    """
    cards_html = ""
    for i, color in enumerate(colors):
        hex_val = color['hex']
        rgb_val = color['rgb']
        percentage = color['percentage']
        btn_id = f"copy-btn-{i}"
        
        cards_html += f"""
        <div class="card">
            <div class="color-preview" style="background-color: {hex_val};"></div>
            <div class="color-details">
                <div class="hex-code">{hex_val}</div>
                <div class="meta-info">RGB: {rgb_val[0]}, {rgb_val[1]}, {rgb_val[2]} | {percentage:.1f}%</div>
            </div>
            <button class="copy-btn" id="{btn_id}" onclick="copyToClipboard('{hex_val}', '{btn_id}')">Copy Hex</button>
        </div>
        """
        
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600&display=swap" rel="stylesheet">
        <style>
            body {{
                font-family: 'Outfit', sans-serif;
                background-color: transparent;
                margin: 0;
                padding: 0;
                color: #ffffff;
                overflow: hidden;
            }}
            .cards-container {{
                display: flex;
                flex-direction: column;
                gap: 12px;
                padding: 4px;
            }}
            .card {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                background: rgba(255, 255, 255, 0.04);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-radius: 12px;
                padding: 12px 16px;
                transition: all 0.2s ease;
            }}
            .card:hover {{
                transform: translateY(-2px);
                background: rgba(255, 255, 255, 0.08);
                border-color: rgba(99, 102, 241, 0.3);
            }}
            .color-preview {{
                width: 46px;
                height: 46px;
                border-radius: 8px;
                border: 1px solid rgba(255, 255, 255, 0.15);
                box-shadow: 0 4px 10px rgba(0,0,0,0.2);
            }}
            .color-details {{
                flex-grow: 1;
                margin-left: 16px;
            }}
            .hex-code {{
                font-weight: 600;
                font-size: 1.15rem;
                letter-spacing: 0.5px;
                margin-bottom: 2px;
            }}
            .meta-info {{
                font-size: 0.85rem;
                color: rgba(255, 255, 255, 0.55);
            }}
            .copy-btn {{
                background: rgba(99, 102, 241, 0.15);
                border: 1px solid rgba(99, 102, 241, 0.3);
                border-radius: 8px;
                color: #a5b4fc;
                padding: 8px 14px;
                font-size: 0.85rem;
                cursor: pointer;
                font-weight: 600;
                transition: all 0.2s ease;
                outline: none;
            }}
            .copy-btn:hover {{
                background: #6366f1;
                color: #ffffff;
                border-color: #6366f1;
                box-shadow: 0 4px 10px rgba(99, 102, 241, 0.3);
            }}
        </style>
        <script>
            function copyToClipboard(text, elementId) {{
                if (navigator.clipboard && window.isSecureContext) {{
                    navigator.clipboard.writeText(text).then(() => {{
                        showSuccess(elementId, text);
                    }}).catch(err => {{
                        fallbackCopy(text, elementId);
                    }});
                }} else {{
                    fallbackCopy(text, elementId);
                }}
            }}

            function fallbackCopy(text, elementId) {{
                const textArea = document.createElement("textarea");
                textArea.value = text;
                textArea.style.position = "fixed";
                textArea.style.left = "-999999px";
                textArea.style.top = "-999999px";
                document.body.appendChild(textArea);
                textArea.focus();
                textArea.select();
                try {{
                    document.execCommand('copy');
                    showSuccess(elementId, text);
                }} catch (err) {{
                    console.error('Copy failed', err);
                }}
                document.body.removeChild(textArea);
            }}

            function showSuccess(elementId, text) {{
                const btn = document.getElementById(elementId);
                const originalText = btn.innerHTML;
                btn.innerHTML = "✓ Copied";
                btn.style.backgroundColor = "#10B981";
                btn.style.borderColor = "#10B981";
                btn.style.color = "#ffffff";
                btn.style.boxShadow = "0 4px 10px rgba(16, 185, 129, 0.3)";
                setTimeout(() => {{
                    btn.innerHTML = originalText;
                    btn.style.backgroundColor = "";
                    btn.style.borderColor = "";
                    btn.style.color = "";
                    btn.style.boxShadow = "";
                }}, 1500);
            }}
        </script>
    </head>
    <body>
        <div class="cards-container">
            {cards_html}
        </div>
    </body>
    </html>
    """
    return html_template

# Header Section
st.markdown('<div class="main-title">🎨 AI Dominant Color Identifier</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Generate a beautiful, customized color palette from your images using K-Means Clustering</div>', unsafe_allow_html=True)

# Sidebar widgets
with st.sidebar:
    st.markdown("## Configuration ⚙️")
    
    # Number of clusters slider (K-Means)
    num_colors = st.slider(
        "Select number of dominant colors (k)",
        min_value=2,
        max_value=12,
        value=5,
        step=1,
        help="The 'k' value in K-Means clustering determines how many colors will be extracted."
    )
    
    st.markdown("---")
    
    # Informative guide explaining K-Means
    st.markdown(
        """
        <div class="info-box">
            <div class="info-title">💡 How K-Means Works</div>
            <div class="info-text">
                1. <b>Downscale Image:</b> The uploaded image is resized to speed up calculation without affecting the primary colors.<br><br>
                2. <b>Pixel Representation:</b> Each pixel is treated as a 3D coordinate point in RGB space (Red, Green, Blue).<br><br>
                3. <b>Cluster Centroids:</b> K-Means finds <i>k</i> centers that minimize the distance between each pixel and its nearest center.<br><br>
                4. <b>Dominance Sorting:</b> The colors are sorted based on how many pixels belong to each cluster.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Practical details
    st.markdown(
        """
        <div class="info-box" style="background: rgba(168, 85, 247, 0.08); border-color: rgba(168, 85, 247, 0.15);">
            <div class="info-title" style="color: #c084fc;">📚 Academic Context</div>
            <div class="info-text">
                This project demonstrates <b>unsupervised machine learning</b> applied to image processing. 
                Using the Euclidean distance in RGB color space, pixels are clustered to find representative color palettes.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# File uploading layout
uploaded_file = st.file_uploader(
    "Choose an image...",
    type=["jpg", "jpeg", "png"],
    help="Upload an image (PNG or JPG) to generate its palette."
)

if uploaded_file is not None:
    try:
        # Load the uploaded image
        image = Image.open(uploaded_file)
        
        # Row layout for result display
        col_img, col_pal = st.columns([3, 2], gap="large")
        
        with col_img:
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-header">Generated Palette Card (Reference Style)</div>', unsafe_allow_html=True)
            
            # Run clustering with status animation
            with st.spinner("Analyzing image colors using K-Means..."):
                dominant_colors = extract_dominant_colors(image, num_colors)
                combined_card = generate_combined_card(image, dominant_colors)
            
            # Show the generated card image (matching reference layout)
            st.image(combined_card, use_container_width=True)
            
            # Enable downloading the generated card
            buffer = io.BytesIO()
            combined_card.save(buffer, format="PNG")
            btn_download = st.download_button(
                label="📥 Download Palette Card",
                data=buffer.getvalue(),
                file_name=f"palette_card_{uploaded_file.name}.png",
                mime="image/png"
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_pal:
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-header">Interactive Color Details</div>', unsafe_allow_html=True)
            st.caption("Click 'Copy Hex' on any color card to save the code to your clipboard.")
            st.write("") # Spacer
            
            # Calculate height dynamic enough to avoid scrollbars
            iframe_height = num_colors * 82 + 20
            
            # Render HTML-based interactive cards inside Streamlit
            st.components.v1.html(
                render_interactive_cards(dominant_colors),
                height=iframe_height,
                scrolling=False
            )
            st.markdown('</div>', unsafe_allow_html=True)
            
    except Exception as e:
        st.error(f"Error processing image: {e}")
        st.info("Please make sure you have uploaded a valid PNG or JPEG image.")

else:
    # Dashboard preview when no image is uploaded
    st.markdown('<div class="section-card" style="text-align: center; padding: 50px;">', unsafe_allow_html=True)
    st.markdown("<h3 style='color: #a5b4fc; font-weight: 600;'>No Image Uploaded</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: #64748b;'>Upload an image using the drag-and-drop area above to see K-Means clustering in action.</p>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown(
    """
    <div class="app-footer">
        AI Practical Coursework: Unsupervised Learning (K-Means Clustering) &copy; 2026. Made for Color Picker Generation.
    </div>
    """,
    unsafe_allow_html=True
)
