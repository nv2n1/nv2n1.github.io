---
title: "extractallimages(1)"
name: "extractallimages"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractallimages/"
description: "extractallimages – Save copies of all PDF images to a directory"
---

<p>extractallimages – Save copies of all PDF images to a directory</p> <h2>SYNOPSIS</h2>
<pre><code> extractallimages [options] infile.pdf outdirectory
 Options:
   -O --only=imnum     only output the specified images (can be used multiple times)
   -S --skip=imnum     don't output the specified images (can be used multiple times)
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><p>"imnum" is a comma-separated list of integers indicating the images in order that they appear in the PDF. Use listimages to retrieve the image numbers.</p><h2>DESCRIPTION</h2>
<p>Requires the ImageMagick <b>convert</b> program to be available</p>
<p>Searches the PDF for images and saves them as individual files in the specified directory. The files are named &quot;&lt;imnum&gt;.jpg&quot; or &quot;&lt;imnum&gt;.gif&quot;.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>crunchjpgs</i></p>
<p><i>listimages</i></p>
<p><i>extractjpgs</i></p>
<p><i>uninlinepdfimages</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
