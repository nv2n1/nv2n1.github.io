---
title: "crunchjpgs(1)"
name: "crunchjpgs"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crunchjpgs/"
description: "crunchjpgs – Compress all JPG images in a PDF"
---

<p>crunchjpgs – Compress all JPG images in a PDF</p> <h2>SYNOPSIS</h2>
<pre><code> crunchjpgs [options] infile.pdf [outfile.pdf]
 Options:
   -j --justjpgs       make script skip non-JPGs
   -q --quality        select JPG output quality (default 50)
   -s --scale=num      select a rescaling factor for the JPGs (default 100%)
   -m --scalemin=size  don't scale JPGs smaller than this pixel size (width or height)
   -O --only=imnum     only change the specified images (can be used multiple times)
   -S --skip=imnum     don't change the specified images (can be used multiple times)
   -o --order          preserve the internal PDF ordering for output
      --veryverbose    increases the verbosity
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><p>The available values for --scale are:</p><pre><code>    1  100%
    2   50%
    4   25%
    8   12.5%</code></pre><p>"imnum" is a comma-separated list of integers indicating the images in order that they appear in the PDF. Use listimages to retrieve the image numbers.</p><h2>DESCRIPTION</h2>
<p>Requires the ImageMagick <b>convert</b> program to be available</p>
<p>Tweak all of the JPG images embedded in a PDF to reduce their size. This reduction can come from increasing the compression and/or rescaling the whole image. Various options give you full control over which images are altered.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>listimages</i></p>
<p><i>extractallimages</i></p>
<p><i>extractjpgs</i></p>
<p><i>uninlinepdfimages</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
