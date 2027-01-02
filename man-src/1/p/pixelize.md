---
title: "pixelize(1)"
name: "pixelize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pixelize/"
description: "pixelize – Create an image consisting of many small images"
---

<p>pixelize – Create an image consisting of many small images</p> <h2>SYNOPSIS</h2>
<pre><code>pixelize [OPTIONS] [image_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>pixelize</b> is a program that will use many scaled down images to try to duplicate, as closely as possible, another image.</p>
<p><b>pixelize</b> works by splitting up the image you want rendered (or duplicated) into a grid of small rectangular areas. Each area is analyzed, and replaced with an image chosen from a large database of images. <b>pixelize</b> tries to pick images that best matches each area.</p>
<p>Note: Before running <b>pixelize</b> you have to create an image database (a file called <b>pic_db.dat</b>) using the <b>make_db</b>(1) utility.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<p>Application options : <br/> -i, --in=file_name Input file name <br/> -o, --out=file_name Output file name <br/> -m, --mode Command line mode</p> <h2>FILES</h2>
<p><b>pic_db.dat</b> <br/> File containing a database of all pictures <b>pixelise</b> is going to use to match and replace against areas of the processed image.</p> <h2>BUGS</h2>
<p>Please report any bugs you find to Paul Wilkins &lt;pwilkins@lashwhip.com&gt;.</p> <h2>LICENCE</h2>
<p><b>pixelize</b> is covered by the GNU General Public License (GPL), version 2 or later.</p> <h2>SEE ALSO</h2>
<p><b>make_db</b>(1).</p> <h2>AUTHOR</h2>
<p>Paul Wilkins &lt;pwilkins@lashwhip.com&gt;</p>
