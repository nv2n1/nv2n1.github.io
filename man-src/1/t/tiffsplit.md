---

title: "tiffsplit(1)"
name: "tiffsplit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffsplit/"
description: "tiffsplit – split a multi-image TIFF into single-image TIFF files"
---

<p>tiffsplit – split a multi-image TIFF into single-image TIFF files</p> <h2>SYNOPSIS</h2>
<pre><code>tiffsplit src.tif [ prefix ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tiffsplit</b> takes a multi-directory (page) TIFF file and creates one or more single-directory (page) TIFF files from it. The output files are given names created by concatenating a prefix, a lexically ordered suffix in the range [aaa--zzz], the suffix <b>.tif</b> (e.g. <b>xaaa.tif</b>, <b>xaab.tif</b>, <b>…</b>, <b>xzzz.tif</b>). If a prefix is not specified on the command line, the default prefix of <b>x</b> is used.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p><b>tiffsplit</b> exits with one of the following values:</p>
<p>0:</p> <p>Success</p><p>1:</p> <p>An error occurred either reading the input or writing results.</p><h2>BUGS</h2>
<p>Only a select set of &quot;known tags&quot; are copied when splitting.</p> <h2>SEE ALSO</h2>
<p>tiffcp (1), tiffinfo (1), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
