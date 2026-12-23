import subprocess

def Docker1(a1):
    temp = subprocess.run(
        a1,
        capture_output=True,
        text=True
    )
    print(type(temp))

    arr= temp.stdout.strip()         
    arr = arr.split("\n")
    return arr

a = ["docker", "ps", "--format",
      "{{.ID}}|{{.Names}}|{{.Image}}|{{.Status}}"]

result=Docker1(a)
for j in result:
    print("Container Details: %s\n" % j)
