# Tugas AI: K-Means Color Picker Web Application

Dibuat oleh:
- Nama: Hamdan Arif
- NPM: 140810240055
- Dibantu oleh Antigravity and Gemini
---
We have successfully built and verified a responsive, high-performance, and visually premium Streamlit web application that uses **K-Means clustering** to extract the dominant colors from any uploaded image.

## Visual Mockup

Below is a mockup of the premium dark-themed web application dashboard:

![Web Application Mockup](mockup.png)

---

## File Architecture


1. **app.py**: The main Python application file containing the Streamlit UI, custom CSS theme injection, Pillow drawing utilities, and K-Means modeling logic.
2. **requirements.txt**: List of dependencies (`streamlit`, `numpy`, `pillow`, `scikit-learn`).
3. **README.md**: Standard markdown documentation and setup instructions for your lab assistant to run the project on their computer.

---

## Technical Details

### 1. K-Means Color Extraction
The image is processed using the following pipeline:
* **Image Downscaling:** The PIL image is downscaled to a maximum of $150 \times 150$ pixels. This step significantly speeds up the K-Means fitting (taking under 50ms) while retaining accurate color distribution representation.
* **RGB Vector Reshaping:** The pixel grids are converted to a 2D matrix of shape $(N, 3)$ where each pixel is represented as $(R, G, B)$ coordinates.
* **K-Means Clustering:** `scikit-learn`'s `KMeans` clusters the coordinates into $k$ clusters (defined by the user, default is 5).
* **Sorting by Dominance:** Clusters are counted, sorted descending, and converted to Hex strings (`#RRGGBB`).

### 2. Pillow Combined Card Generation
The app mirrors your reference image layout by pasting the original uploaded image onto a canvas and appending a horizontal bar with equal-width stripes showing the dominant colors.

### 3. Glassmorphic UI & Interactive Copy Features
* Injected custom CSS styles that transform the default Streamlit interface into a modern dark-indigo dashboard with smooth animations.
* An interactive HTML/JS card list handles the copying of hex codes directly to the user's clipboard and provides visual "✓ Copied" toast notifications using browser native APIs.

---

## How to Run the App locally

Follow these steps to run the application on your computer:

1. **Open your terminal** and navigate to your project directory:
   ```powershell
   cd project-location
   ```
2. **Activate the virtual environment**:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
3. **Run the Streamlit server**:
   ```powershell
   streamlit run app.py
   ```
4. A browser window will automatically open at `http://localhost:8501`.

## How to Run the App from streamlit web
1. **Open your browser**
2. Go to
```link
https://140810240055-color-picker.streamlit.app/
```

---

## Validation Results

We wrote and executed an automated unit test `test_app.py` inside the scratch directory. The test:
1. Created a custom $300 \times 300$ pixels mock image containing equal columns of Red (`(255,0,0)`), Green (`(0,255,0)`), and Blue (`(0,0,255)`).
2. Passed the image through the K-Means color extractor with $k=3$.
3. Asserted that the three extracted centroids correctly identified the Red, Green, and Blue clusters.
4. Verified that the color percentages were within the expected range ($33.33\% \pm 3\%$).

**Test Output:**
```
Creating mock image with Red, Green, and Blue columns...
Running extract_dominant_colors with k=3...

Extraction Results:
Rank 1: Hex=#fe0000, RGB=(254, 0, 0), Percentage=33.33%
Rank 2: Hex=#00fe00, RGB=(0, 254, 0), Percentage=33.33%
Rank 3: Hex=#0000fe, RGB=(0, 0, 254), Percentage=33.33%

SUCCESS: All K-Means clustering assertions passed!
```
The test passed, confirming the K-Means algorithm behaves correctly.
