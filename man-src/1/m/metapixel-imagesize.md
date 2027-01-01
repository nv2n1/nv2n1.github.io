---
title: "metapixel-imagesize(1)"
name: "metapixel-imagesize"
section: "1"
letter: "m"
url: "/docs/linux/man/1-metapixel-imagesize/"
description: "metapixel – generator for photomosaics"
---

<p>metapixel – generator for photomosaics</p> <h2>SYNOPSIS</h2>
<p>metapixel-prepare [options] [srcdir] [destdir]</p><pre><code>prepares the pictures in srcdir by creating resized images and a table file in destdir</code></pre><p>metapixel [options] [--metapixel input.jpg output.png --library destdir]</p><pre><code>creates a photomosaic output.png using input.jpg as the input image and destdir/tables.mxt as table file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>metapixel</b> and <b>metapixel-prepare</b> commands. For more information check the README file included in the distribution.</p>
<p><b>metapixel</b> is a program for generating photomosaics. It can generate classical photomosaics, in which the source image is viewed as a matrix of equally sized rectangles for each of which a matching image is substitued, as well as collage-style photomosaics, in which rectangular parts of the source image at arbitrary positions (i.e. not aligned to a matrix) are substituted by matching images.</p>
<p><b>metapixel-prepare</b> is a utility that needs to be run before metapixel can be used. It prepares your source images so that they can be used by <b>metapixel</b> to create the actual photomosaic.</p> <h2>USAGE</h2>
<p><b>metapixel-prepare </b><b>srcdir</b><b> </b><b>destdir</b> has to be run first. srcdir is the path to the directory containing the source images, e.g. ~/Pictures/Holidays. destdir, e.g. ~/.metapixel, is the path to the directory where you want to store the rescaled images and the tables.mxt index file. This directory should be created manually before running <b>metapixel-prepare</b>.</p>
<p><b>metapixel --metapixel </b><b>input.jpg</b><b> </b><b>output.png</b><b> --library </b><b>destdir</b> is then used to transform an image (input.jpg) into a mosaic (output.png) using the source images (described by destdir/tables.mxt).</p> <h2>OPTIONS</h2>
<p>The options are described in the README file or by running <b>metapixel</b> or <b>metapixel-prepare</b> with the --help option.</p> <h2>SEE ALSO</h2>
<p>The README file is included in the Metapixel distribution.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Chris Vanden Berghe &lt;Chris@VandenBerghe.org&gt; for the Debian(TM) system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>AUTHOR</h2>
<p><b>Chris Vanden Berghe</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 Chris Vanden Berghe</p>
