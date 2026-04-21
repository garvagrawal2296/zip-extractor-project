import zipfile
import os

def extract_zip(zip_path):
    # Check if file exists
    if not os.path.isfile(zip_path):
        print(" File does not exist!")
        return
    
    # Check if it's a zip file
    if not zip_path.endswith('.zip'):
        print(" Please provide a valid .zip file!")
        return

    # Get zip file name without extension
    folder_name = os.path.splitext(os.path.basename(zip_path))[0]

    # Create output directory path
    output_dir = os.path.join(os.getcwd(), folder_name)

    # Create directory if not exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Extract zip file
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(output_dir)
        print(f"✅ Extraction completed!")
        print(f"📁 Files extracted to: {output_dir}")
    except zipfile.BadZipFile:
        print(" Error: Bad or corrupted zip file!")

# ---- Main Program ----
if __name__ == "__main__":
   zip_file = input("Enter path of ZIP file: ").strip('"')
   extract_zip(zip_file)