---
title: "extractjpgs(1)"
name: "extractjpgs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractjpgs/"
description: "extractjpgs – Save copies of all PDF JPG images to a directory"
---

<p>extractjpgs – Save copies of all PDF JPG images to a directory</p> <h2>SYNOPSIS</h2>
<pre><code> extractjpgs [options] infile.pdf outdirectory
 Options:
   -S --skip=imnum     don't output the specified images (can be used multiple times)
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><p>"imnum" is a comma-separated list of integers indicating the images in order that they appear in the PDF. Use listimages to retrieve the image numbers.</p><h2>DESCRIPTION</h2>
<p>Requires the ImageMagick <b>convert</b> program to be available</p>
<p>Searches the PDF for JPG images and saves them as individual files in the specified directory. The files are named &quot;&lt;imnum&gt;.jpg&quot;.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>crunchjpgs</i></p>
<p><i>listimages</i></p>
<p><i>extractallimages</i></p>
<p><i>uninlinepdfimages</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
