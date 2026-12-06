import subprocess

DATA    = [224,238,221,129,104,191,204,25,40,102,174,151,220,206,224,159]
REAL_IV = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

def fmt(lst):
    return ",".join(str(b) for b in lst)

def oracle(iv):
    inp = f"IV: {fmt(iv)}\nDATA: {fmt(DATA)}\n"
    out = subprocess.run(["./oracle.o"], input=inp,
                         capture_output=True, text=True).stdout
    return "INVALID" not in out

inter = [0]*16

for i in range(15, -1, -1):
    pad = 16 - i
    forged = [0]*16
    for j in range(i+1, 16):
        forged[j] = inter[j] ^ pad
    for g in range(256):
        forged[i] = g
        if oracle(forged):
            if i == 15:
                test = forged[:]
                test[14] ^= 0xFF
                if not oracle(test):
                    continue
            inter[i] = g ^ pad
            break
    print(f"byte {i:2d} recovered -> inter={inter[i]}")

plaintext = [inter[j] ^ REAL_IV[j] for j in range(16)]
pad_len   = plaintext[-1]
message   = bytes(plaintext[:-pad_len]).decode("latin-1")

print("plaintext bytes:", plaintext)
print("Message:", message)


