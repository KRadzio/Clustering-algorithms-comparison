from pathlib import Path

p = Path(r"./scores")

filecounter = 0.0

kmeansT = 0.0
kmeansSill = 0.0
kmeansDav = 0.0

ClaraT = 0.0
ClaraSill = 0.0
ClaraDav = 0.0

ClaransT = 0.0
ClaransSill = 0.0
ClaransDav = 0.0

BirchT = 0.0
BirchSill = 0.0
BirchDav = 0.0

for f in p.iterdir():
    if f.is_file():
        filecounter += 1
        lines = f.read_text().splitlines()
        time = lines[:4]
        sill = lines[5:9]
        dav = lines[10:]
        kmeansT += float(time[0].split(":").pop().split(" ").pop(0))
        BirchT += float(time[1].split(":").pop().split(" ").pop(0))
        ClaraT += float(time[2].split(":").pop().split(" ").pop(0))
        ClaransT += float(time[3].split(":").pop().split(" ").pop(0))
        
        kmeansSill += float(sill[0].split(":").pop())
        BirchSill += float(sill[1].split(":").pop())
        ClaraSill += float(sill[2].split(":").pop())
        ClaransSill += float(sill[3].split(":").pop())
        
        kmeansDav += float(dav[0].split(":").pop())
        BirchDav += float(dav[1].split(":").pop())
        ClaraDav += float(dav[2].split(":").pop())
        ClaransDav += float(dav[3].split(":").pop())
        

kmeansT /= filecounter
BirchT /= filecounter
ClaraT /= filecounter
ClaransT /= filecounter

kmeansSill /= filecounter
BirchSill /= filecounter
ClaraSill /= filecounter
ClaransSill /= filecounter

kmeansDav /= filecounter
BirchDav /= filecounter
ClaraDav /= filecounter
ClaransDav /= filecounter

print(kmeansT, BirchT, ClaraT, ClaransT)

print(kmeansSill, BirchSill, ClaraSill, ClaransSill)

print(kmeansDav, BirchDav, ClaraDav, ClaransDav)
    
