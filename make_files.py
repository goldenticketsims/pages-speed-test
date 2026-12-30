# made-up stand-in for the live site: about 3,800 files, 280 MB, random content, no real data
import os, random
random.seed(1)
os.makedirs("data", exist_ok=True)
for i in range(3600): open("data/s%04d.bin" % i, "wb").write(os.urandom(20000))
for i in range(200): open("data/b%03d.bin" % i, "wb").write(os.urandom(1050000))
open("index.html", "w").write("<!doctype html><title>publish test</title><p>Made-up files for a publishing speed test.</p>")
open("stamp.json", "w").write('{"n":0}')
open(".nojekyll", "w").write("")
