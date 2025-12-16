"""
Vigenère Cipher - Core Logic
============================

📚 หลักการทำงานของ Vigenère Cipher:
----------------------------------
Vigenère Cipher เป็นการเข้ารหัสแบบ Polyalphabetic Substitution
คือใช้ KEY หลายตัวมาเลื่อน (shift) ตัวอักษรแต่ละตัวใน plaintext

ตาราง Alphabet:
A  B  C  D  E  F  G  H  I  J  K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25

🔒 การเข้ารหัส (Encrypt):
------------------------
สูตร: Ciphertext = (Plaintext + Key) mod 26

ตัวอย่าง: plaintext = "DOG", key = "BAT"
- D(3)  + B(1) = 3 + 1  = 4  → E
- O(14) + A(0) = 14 + 0 = 14 → O
- G(6)  + T(19) = 6 + 19 = 25 → Z
ผลลัพธ์: "EOZ"

🔓 การถอดรหัส (Decrypt):
------------------------
สูตร: Plaintext = (Ciphertext - Key) mod 26

ตัวอย่าง: ciphertext = "EOZ", key = "BAT"
- E(4)  - B(1)  = 4 - 1   = 3  → D
- O(14) - A(0)  = 14 - 0  = 14 → O
- Z(25) - T(19) = 25 - 19 = 6  → G
ผลลัพธ์: "DOG"

📝 กรณีติดลบ (ใช้ mod 26):
-------------------------
ถ้า A(0) - E(4) = -4
เอา -4 mod 26 = 22 → W

คิดง่ายๆ คือ: ถอยหลังจาก A ไป 4 ช่อง
A → Z → Y → X → W
"""

class VigenereCipher:
    """
    Class สำหรับเข้ารหัส/ถอดรหัสแบบ Vigenère Cipher
    
    Attributes:
        _key (str): รหัสลับที่ใช้เข้ารหัส/ถอดรหัส (เก็บเป็น uppercase)
    
    Example:
        >>> cipher = VigenereCipher("SECRET")
        >>> cipher.encrypt("HELLO")
        'ZINCS'
        >>> cipher.decrypt("ZINCS")
        'HELLO'
    """
    
    def __init__(self, key: str = ""):
        """
        สร้าง instance ของ VigenereCipher
        
        Args:
            key: รหัสลับ (ตัวอักษร A-Z เท่านั้น)
                 ตัวอักษรอื่นจะถูกกรองออก
                 
        Example:
            >>> cipher = VigenereCipher("SECRET")
            >>> cipher = VigenereCipher("sec123ret")  # กรองเหลือ "SECRE"
        """
        # เรียก _sanitize_key เพื่อกรอง key ให้เหลือแค่ A-Z (uppercase)
        self._key = self._sanitize_key(key)
    
    @property
    def key(self) -> str:
        """
        Getter สำหรับ key
        
        Returns:
            str: รหัสลับปัจจุบัน (uppercase)
        """
        return self._key
    
    @key.setter
    def key(self, value: str) -> None:
        """
        Setter สำหรับ key - กรองให้เหลือแค่ A-Z
        
        Args:
            value: รหัสลับใหม่
        """
        self._key = self._sanitize_key(value)
    
    @staticmethod
    def _sanitize_key(key: str) -> str:
        """
        กรอง key ให้เหลือแค่ตัวอักษร A-Z (uppercase)
        
        Args:
            key: รหัสลับดิบ
            
        Returns:
            str: รหัสลับที่กรองแล้ว (uppercase เท่านั้น)
            
        Example:
            >>> VigenereCipher._sanitize_key("Sec123ret!")
            'SECRE'
            >>> VigenereCipher._sanitize_key("ABC")
            'ABC'
            
        การทำงาน:
            1. วน loop ทุกตัวอักษรใน key
            2. เช็คว่าเป็นตัวอักษร (a-z, A-Z) หรือไม่ ด้วย c.isalpha()
            3. ถ้าใช่ แปลงเป็น uppercase ด้วย c.upper()
            4. รวมกันเป็น string
        """
        # ''.join() = รวม list เป็น string
        # c.upper() = แปลงเป็นตัวพิมพ์ใหญ่
        # for c in key = วนทุกตัวอักษร
        # if c.isalpha() = เอาเฉพาะ a-z, A-Z
        return ''.join(c.upper() for c in key if c.isalpha())
    
    def _process_char(self, char: str, key_char: str, encrypt: bool) -> str:
        """
        ประมวลผลตัวอักษรเดี่ยว (เข้ารหัสหรือถอดรหัส)
        
        นี่คือหัวใจหลักของ Vigenère Cipher!
        
        Args:
            char: ตัวอักษรที่จะประมวลผล (เช่น 'D', 'o')
            key_char: ตัวอักษร key สำหรับ shift (เช่น 'B')
            encrypt: True = เข้ารหัส (+), False = ถอดรหัส (-)
            
        Returns:
            str: ตัวอักษรที่ประมวลผลแล้ว
            
        Example (Encrypt):
            >>> cipher._process_char('D', 'B', encrypt=True)
            'E'
            
            การคำนวณ:
            - D = ตำแหน่ง 3 (ord('D') - ord('A') = 68 - 65 = 3)
            - B = shift 1  (ord('B') - ord('A') = 66 - 65 = 1)
            - 3 + 1 = 4
            - 4 mod 26 = 4
            - ตำแหน่ง 4 = E
            
        Example (Decrypt):
            >>> cipher._process_char('A', 'E', encrypt=False)
            'W'
            
            การคำนวณ:
            - A = ตำแหน่ง 0
            - E = shift 4
            - 0 - 4 = -4
            - -4 mod 26 = 22 (Python จัดการให้อัตโนมัติ!)
            - ตำแหน่ง 22 = W
        """
        
        # ===== ขั้นตอนที่ 1: คำนวณค่า shift จาก key_char =====
        # ord() แปลงตัวอักษรเป็นตัวเลข ASCII
        # ord('A') = 65, ord('B') = 66, ord('Z') = 90
        # เราลบด้วย ord('A') เพื่อให้ A=0, B=1, C=2, ..., Z=25
        #
        # ตัวอย่าง: key_char = 'B'
        # ord('B') - ord('A') = 66 - 65 = 1
        # ดังนั้น shift = 1 (เลื่อนไป 1 ช่อง)
        shift = ord(key_char) - ord('A')
        
        # ===== ขั้นตอนที่ 2: กำหนดทิศทาง (บวกหรือลบ) =====
        # ถ้า encrypt=True  → shift เป็นบวก (เลื่อนไปข้างหน้า)
        # ถ้า encrypt=False → shift เป็นลบ (เลื่อนถอยหลัง)
        #
        # ตัวอย่าง: shift = 1, encrypt = False
        # shift = -1 (ถอยหลัง 1 ช่อง)
        if not encrypt:
            shift = -shift
        
        # ===== ขั้นตอนที่ 3: หา base (จุดเริ่มต้น) =====
        # ต้องแยก uppercase กับ lowercase เพราะมีค่า ASCII ต่างกัน
        # ord('A') = 65 (ตัวพิมพ์ใหญ่)
        # ord('a') = 97 (ตัวพิมพ์เล็ก)
        #
        # ตัวอย่าง: char = 'D' (ตัวพิมพ์ใหญ่)
        # base = ord('A') = 65
        if char.isupper():
            base = ord('A')  # 65
        else:
            base = ord('a')  # 97
        
        # ===== ขั้นตอนที่ 4: คำนวณผลลัพธ์ =====
        # สูตร: result = (ตำแหน่งเดิม + shift) mod 26
        #
        # ทำไมต้อง mod 26?
        # - เพราะมีตัวอักษร 26 ตัว (A-Z)
        # - ถ้าเกิน 25 ให้วนกลับมาเริ่มที่ A
        # - ถ้าติดลบ Python จะจัดการให้ (เช่น -4 mod 26 = 22)
        #
        # ตัวอย่าง Encrypt: char='D', shift=1
        # - ord('D') = 68
        # - ord('D') - base = 68 - 65 = 3 (ตำแหน่งของ D)
        # - 3 + 1 = 4
        # - 4 % 26 = 4
        # - 4 + base = 4 + 65 = 69
        # - chr(69) = 'E'
        #
        # ตัวอย่าง Decrypt (ติดลบ): char='A', shift=-4
        # - ord('A') - base = 65 - 65 = 0 (ตำแหน่งของ A)
        # - 0 + (-4) = -4
        # - -4 % 26 = 22 ← Python จัดการติดลบให้!
        # - 22 + base = 22 + 65 = 87
        # - chr(87) = 'W'
        
        position = ord(char) - base             # หาตำแหน่งปัจจุบัน (0-25)
        new_position = (position + shift) % 26  # เลื่อนตำแหน่ง + วน mod 26
        result = chr(new_position + base)       # แปลงกลับเป็นตัวอักษร
        
        return result
    
    def encrypt(self, plaintext: str) -> str:
        """
        เข้ารหัสข้อความ (Plaintext → Ciphertext)
        
        Args:
            plaintext: ข้อความธรรมดาที่ต้องการเข้ารหัส
            
        Returns:
            str: ข้อความที่เข้ารหัสแล้ว (ciphertext)
            
        Raises:
            ValueError: ถ้าไม่มี key
            
        Example:
            >>> cipher = VigenereCipher("BAT")
            >>> cipher.encrypt("DOG")
            'EOZ'
            
            การทำงานทีละตัว:
            plaintext: D   O   G
            key:       B   A   T   (วนซ้ำถ้า plaintext ยาวกว่า)
            shift:     1   0   19
            -----------------------------------------------
            D(3)  + 1  = 4  → E
            O(14) + 0  = 14 → O
            G(6)  + 19 = 25 → Z
            -----------------------------------------------
            ciphertext: E   O   Z
            
        Note:
            - ตัวอักษรที่ไม่ใช่ A-Z (เช่น ตัวเลข, เว้นวรรค) จะไม่ถูกเข้ารหัส
            - key จะถูกวนซ้ำถ้าข้อความยาวกว่า key
        """
        # ตรวจสอบว่ามี key หรือไม่
        if not self._key:
            raise ValueError("Key is required")
        
        result = []      # เก็บผลลัพธ์ทีละตัว
        key_index = 0    # ตำแหน่งปัจจุบันใน key (สำหรับวนซ้ำ)
        
        # วน loop ทุกตัวอักษรใน plaintext
        for char in plaintext:
            
            # เช็คว่าเป็นตัวอักษร (a-z, A-Z) หรือไม่
            if char.isalpha():
                # ===== เป็นตัวอักษร → เข้ารหัส =====
                
                # หา key_char โดยใช้ mod (%) เพื่อวนซ้ำ key
                # ตัวอย่าง: key = "BAT" (ความยาว 3)
                # key_index=0 → 0 % 3 = 0 → 'B'
                # key_index=1 → 1 % 3 = 1 → 'A'
                # key_index=2 → 2 % 3 = 2 → 'T'
                # key_index=3 → 3 % 3 = 0 → 'B' (วนกลับ!)
                key_char = self._key[key_index % len(self._key)]
                
                # เข้ารหัสตัวอักษร
                encrypted_char = self._process_char(char, key_char, encrypt=True)
                result.append(encrypted_char)
                
                # เลื่อน key_index ไปตัวถัดไป
                # (เลื่อนเฉพาะเมื่อเจอตัวอักษร ไม่นับ space/ตัวเลข)
                key_index += 1
                
            else:
                # ===== ไม่ใช่ตัวอักษร → เก็บไว้เหมือนเดิม =====
                # เช่น space, ตัวเลข, เครื่องหมาย
                result.append(char)
        
        # รวม list เป็น string
        return ''.join(result)
    
    def decrypt(self, ciphertext: str) -> str:
        """
        ถอดรหัสข้อความ (Ciphertext → Plaintext)
        
        Args:
            ciphertext: ข้อความที่เข้ารหัสแล้ว
            
        Returns:
            str: ข้อความธรรมดา (plaintext)
            
        Raises:
            ValueError: ถ้าไม่มี key
            
        Example:
            >>> cipher = VigenereCipher("BAT")
            >>> cipher.decrypt("EOZ")
            'DOG'
            
            การทำงานทีละตัว:
            ciphertext: E   O   Z
            key:        B   A   T
            shift:      1   0   19  (แต่จะเอาไปลบ)
            -----------------------------------------------
            E(4)  - 1  = 3  → D
            O(14) - 0  = 14 → O
            Z(25) - 19 = 6  → G
            -----------------------------------------------
            plaintext: D   O   G
            
        Note:
            - ใช้หลักการเดียวกับ encrypt แต่ใช้ลบแทนบวก
            - ถ้าติดลบ Python mod จะจัดการให้ (เช่น -4 mod 26 = 22)
        """
        # ตรวจสอบว่ามี key หรือไม่
        if not self._key:
            raise ValueError("Key is required")
        
        result = []      # เก็บผลลัพธ์ทีละตัว
        key_index = 0    # ตำแหน่งปัจจุบันใน key
        
        # วน loop ทุกตัวอักษรใน ciphertext
        for char in ciphertext:
            
            if char.isalpha():
                # ===== เป็นตัวอักษร → ถอดรหัส =====
                
                # หา key_char (วนซ้ำด้วย mod)
                key_char = self._key[key_index % len(self._key)]
                
                # ถอดรหัสตัวอักษร (encrypt=False จะใช้ลบแทนบวก)
                decrypted_char = self._process_char(char, key_char, encrypt=False)
                result.append(decrypted_char)
                
                # เลื่อน key_index
                key_index += 1
                
            else:
                # ===== ไม่ใช่ตัวอักษร → เก็บไว้เหมือนเดิม =====
                result.append(char)
        
        # รวม list เป็น string
        return ''.join(result)


# ==================== ทดสอบ ====================
if __name__ == "__main__":
    # ทดสอบการทำงาน
    cipher = VigenereCipher("BAT")
    
    print("=" * 50)
    print("🔐 Vigenère Cipher Test")
    print("=" * 50)
    print(f"Key: {cipher.key}")
    print()
    
    # Test 1: DOG → EOZ
    plaintext = "DOG"
    encrypted = cipher.encrypt(plaintext)
    decrypted = cipher.decrypt(encrypted)
    
    print(f"Plaintext:  {plaintext}")
    print(f"Encrypted:  {encrypted}")
    print(f"Decrypted:  {decrypted}")
    print(f"Match: {'✅' if plaintext == decrypted else '❌'}")
    print()
    
    # Test 2: กรณีติดลบ
    cipher2 = VigenereCipher("E")
    test = "A"
    enc = cipher2.encrypt(test)  # A + E(4) = E
    dec = cipher2.decrypt(enc)   # E - E(4) = A
    
    print(f"Test negative mod:")
    print(f"A encrypted with key 'E': {enc}")  # E
    print(f"Decrypted back: {dec}")            # A
    print()
    
    # Test 3: ข้อความยาว
    cipher3 = VigenereCipher("SECRET")
    message = "HELLO WORLD"
    enc3 = cipher3.encrypt(message)
    dec3 = cipher3.decrypt(enc3)
    
    print(f"Long message test:")
    print(f"Original:  {message}")
    print(f"Encrypted: {enc3}")
    print(f"Decrypted: {dec3}")