---
title: "tiffsplittiles(1)"
name: "tiffsplittiles"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiffsplittiles/"
description: "tiffsplittiles opens file.tif and deals with its first image only (other images, if present, will be omitted)."
---

<pre>  tiffsplittiles - Copies tiles from a tiled TIFF file into separate 
TIFF files</pre>
 <h2>USAGE</h2>
<pre>  tiffsplittiles [-t] file.tif</pre>
 <h2>DESCRIPTION</h2>
<p>tiffsplittiles opens file.tif and deals with its first image only (other images, if present, will be omitted). If this image is tiled, it produces one TIFF file containing each of the tiles; otherwise, it outputs an error message. The compression type of each output file is the same as in the input file. The output TIFF files are stripped by default, or tiled if the option -t is provided on the command line.</p>

<p>The names given to the output files are created by adding the row and column numbers of the piece after the name of the original image and before the extension.</p>

<p>To speed up treatment, tiles will be extracted in parallel by the available CPU cores, through the OpenMP library. Set environment variable OMP_NUM_THREADS to n (e.g. 1) to prevent the use of more than n cores.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b></dt> 
<dd>Do not report TIFF errors or warnings. Under Windows, they are reported with noisy dialog boxes.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tiffmakemosaic(1), tifffastcrop(1), <a href="/docs/linux/man/1-tiffsplit/">tiffsplit</a>(1), <a href="/docs/linux/man/1-tiffcrop/">tiffcrop</a>(1),</b> libtiff(3TIFF)</p>

<p><b>Home Page</b></p>
<pre>https://pperso.ijclab.in2p3.fr/page_perso/Deroulers/software/largetifftools/</pre>
 <h2>AUTHOR</h2>
<p>Christophe Deroulers</p>
