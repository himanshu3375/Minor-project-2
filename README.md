# 📸 Image to ASCII Art Generator

This project converts any image into ASCII art using Python. It processes the image, converts it to grayscale, maps pixel intensity to characters, and outputs a text-based visual representation.

## 🚀 Features

- Convert images to ASCII art  
- Automatic resizing for better proportions  
- Grayscale conversion  
- Save ASCII output to a `.txt` file  
- Simple and beginner-friendly Python code  

## 🛠️ Technologies Used

- Python  
- Pillow (PIL) library  

## 📂 Project Structure

.
├── ascii_art.py
├── varun.jpg.jpg
├── varun_dhawan_ascii.txt
└── README.md

## ⚙️ Installation

1. Install Python  
2. Install required library:
   pip install pillow

## ▶️ Usage

1. Place your image in the project folder  
2. Update the image path in the script:
   image_to_ascii("your_image.jpg")

3. Run the script:
   python ascii_art.py

## 📄 Output

- ASCII art will be displayed in the terminal  
- A `.txt` file will be created automatically:
  varun_dhawan_ascii.txt

## 🧠 How It Works

1. Resize Image → Maintains aspect ratio  
2. Convert to Grayscale → Simplifies pixel data  
3. Map Pixels to Characters → Based on brightness  
4. Generate ASCII String → Structured into lines  

## 🔡 ASCII Characters Used

@ # S % ? * + ; : , .

(Dark → Light intensity)

## ✨ Future Improvements

- Add colored ASCII output  
- Support video-to-ASCII conversion  
- Web interface  
- Adjustable character sets  

## 📜 License

Free to use and modify.
