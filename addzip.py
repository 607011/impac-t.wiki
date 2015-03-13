#!/usr/bin/python

from os import listdir, getcwd, path, system, stat, chdir
import re, Image
from datetime import datetime

def main():
	cwd = getcwd()
	print "Starting conversion in", cwd, "..."
	impact_exe = "\"C:/Program Files (x86)/Impact/Impact.exe\""
	stat_file = cwd + "/FILES"
	if path.exists(stat_file):
		hashes = [ line.strip() for line in open(stat_file, 'r') ]
	else:
		hashes = []
	re_sha1file = re.compile("([a-z0-9]{40}).zip");

	chdir("C:/Program Files (x86)/Impact/")
	for f in listdir(cwd):
		if path.isfile(cwd + "/" + f) and f.endswith(".zip"):
			if not re_sha1file.match(f):
				print "  Processing ", f, " ..."
				system(impact_exe + " " + cwd + "/" + f)

	for f in listdir(cwd):
		m = re_sha1file.match(f)
		size = 256, 256
		if path.isfile(cwd + "/" + f) and m:
			sha1 = m.group(1)
			if not sha1 in hashes:
				hashes.append(sha1)
				screenshot = Image.open(cwd + "/" + sha1 + ".png")
				screenshot.thumbnail(size, Image.ANTIALIAS)
				screenshot.save(cwd + "/" + sha1 + ".jpg", "JPEG")
	
	out = open(stat_file, 'w+')
	out.write("\n".join(hashes))
	out.close()

if __name__ == "__main__":
	main()