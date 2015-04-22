#!/usr/bin/python

import re, sys, getopt
from os import listdir, getcwd, path, system, stat, chdir, remove
from datetime import datetime
from PIL import Image

def main():
	path_to_impact = "d:/Impact/"
	impact_exe = path_to_impact + "/Impact.exe"
	max_image_size = 640
	try:
		opts, args = getopt.getopt(sys.argv[1:], "", ["dry-run", "no-commit"])
	except getopt.GetoptError as err:
		print str(err)
		sys.exit(2)
	dry_run = False
	for o, a in opts:
		if o in ("--dry-run", "--no-commit"):
			dry_run = True
	cwd = getcwd()
	print "Starting conversion in", cwd, "..."
	stat_file = cwd + "/FILES"
	if path.exists(stat_file):
		hashes = [ line.strip() for line in open(stat_file, 'r') ]
	else:
		hashes = []
	re_sha1file = re.compile("([a-z0-9]{40}).zip")

	chdir(path_to_impact)
	for f in listdir(cwd):
		full_path = cwd + "/" + f
		if path.isfile(full_path) and f.endswith(".zip"):
			if not re_sha1file.match(f):
				print "  Processing ", full_path, " ..."
				system(impact_exe + " " + full_path)

	new_hashes = []
	chdir(cwd)
	size = max_image_size, max_image_size
	for f in listdir(cwd):
		m = re_sha1file.match(f)
		if path.isfile(f) and m:
			sha1 = m.group(1)
			if not sha1 in hashes:
				print "  Post-processing ", f, " ..."
				hashes.append(sha1)
				new_hashes.append(sha1)
				png_file = sha1 + ".png"
				jpg_file = sha1 + ".jpg"
				screenshot = Image.open(png_file)
				cropped = screenshot.crop((0, 0, 640, 400))
				cropped.thumbnail(size, Image.ANTIALIAS)
				cropped.save(jpg_file, "JPEG")
				if not dry_run:
					system("git add --all " + jpg_file + " " + f)
				remove(png_file)
	
	if len(new_hashes) > 0:
		out = open(stat_file, 'w+')
		out.write("\n".join(hashes))
		out.close()
		if not dry_run:
			system("git add UserContributedLevels.md FILES")
			system("git commit -m \"Added levels: " + ", ".join(new_hashes) + "\"")
			print "\nType \"git push\" to upload changes to wiki."
		else:
			print "\nThis was a dry run. Nothing has been committed."


if __name__ == "__main__":
	main()
