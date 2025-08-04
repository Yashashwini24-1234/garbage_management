import streamlit as st 
from predict import predict_image
from PIL import Image
import os
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Waste Classifier", layout="centered")
st.title("🧠 AI-Based Waste Classifier")
st.markdown("Upload an image of waste material and let the model identify its category.")

uploaded = st.file_uploader("📤 Upload a waste image", type=["jpg", "jpeg", "png"])

if uploaded:
    # Save uploaded file temporarily
    temp_path = 'temp.jpg'
    with open(temp_path, 'wb') as f:
        f.write(uploaded.read())

    # Display uploaded image
    st.image(temp_path, caption='Uploaded Image', use_container_width=True)

    # Run prediction
    with st.spinner("Predicting..."):
        label, confidence = predict_image(temp_path)

    # Display results
    st.success(f"🗂 Predicted Category: *{label}*")
    st.info(f"✅ Confidence: *{confidence:.2%}*")

    # Optional: Clean up temporary file
    os.remove(temp_path)

dataset_path = r"D:\Garbage_Management_project\garbage-dataset"

# Count images in each folder
folder_counts = {}
for folder in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder)
    if os.path.isdir(folder_path):
        image_count = len([f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        folder_counts[folder] = image_count

# Convert to DataFrame
df_counts = pd.DataFrame(list(folder_counts.items()), columns=['Category', 'Image Count'])

# Streamlit UI
st.title("📊 Waste Dataset Image Analytics")

st.write("### Number of Images per Category")
st.dataframe(df_counts)

# Plot in Streamlit
fig, ax = plt.subplots()
ax.bar(df_counts['Category'], df_counts['Image Count'], color='skyblue')
ax.set_xlabel("Category")
ax.set_ylabel("Number of Images")
ax.set_title("Images per Category")
plt.xticks(rotation=45)
st.pyplot(fig)