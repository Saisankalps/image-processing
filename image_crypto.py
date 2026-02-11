from PIL import Image
import numpy as np

# ---------- CONFIG ----------
KEY = 123   # Encryption key (0–255)
# ----------------------------


def encrypt_image(input_image_path, output_image_path):
    img = Image.open(input_image_path)
    img = img.convert("RGB")   # ensure RGB format

    data = np.array(img)

    # XOR encryption on each pixel
    encrypted_data = data ^ KEY

    # Swap pixels (row-wise swapping)
    for i in range(0, encrypted_data.shape[0] - 1, 2):
        encrypted_data[i], encrypted_data[i + 1] = (
            encrypted_data[i + 1].copy(),
            encrypted_data[i].copy()
        )

    encrypted_img = Image.fromarray(encrypted_data)
    encrypted_img.save(output_image_path)
    print("✅ Image Encrypted Successfully!")


def decrypt_image(input_image_path, output_image_path):
    img = Image.open(input_image_path)
    img = img.convert("RGB")

    data = np.array(img)

    # Reverse pixel swapping
    for i in range(0, data.shape[0] - 1, 2):
        data[i], data[i + 1] = (
            data[i + 1].copy(),
            data[i].copy()
        )

    # XOR decryption
    decrypted_data = data ^ KEY

    decrypted_img = Image.fromarray(decrypted_data)
    decrypted_img.save(output_image_path)
    print("✅ Image Decrypted Successfully!")


# ---------- MAIN ----------
if __name__ == "__main__":
    print("1. Encrypt Image")
    print("2. Decrypt Image")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        encrypt_image("input.jpeg", "encrypted.png")
    elif choice == 2:
        decrypt_image("encrypted.png", "decrypted.png")
    else:
        print("❌ Invalid choice")