---
title: "newfits(1)"
name: "newfits"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newfits/"
description: "newfits – AME"
---

<p>newfits – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-v][-a degrees][-p scale][-b ra dec][-j ra dec][-s nx ny][-i file]</code></pre><h2>DESCRIPTION</h2>
<p>Make dataless FITS image header files</p>
<dl> 
 
<dd>[-x x y] file.fits ...</dd>
</dl>
<p><b>-a</b> num: initial rotation angle in degrees (default 0)</p>
<p><b>-b</b> ra dec: initial center in B1950 (FK4) RA and Dec</p>
<p><b>-d</b>: set CDELTn, CROTAn instead of CD matrix</p>
<p><b>-g</b> lon lat: initial center in Galactic longitude and latitude</p>
<p><b>-i</b> file : read image from a binary file</p>
<p><b>-j</b> ra dec: initial center in J2000 (FK5) RA and Dec</p>
<p><b>-o</b> num: output pixel size in bits (FITS code, default=0)</p>
<p><b>-p</b> arcsec: initial plate scale in arcsec per pixel (default 0)</p>
<p><b>-s</b> num num: size of image in x and y pixels (default 100x100)</p>
<p><b>-t</b> proj: set FITS CTYPE projection (default TAN)</p>
<p><b>-v</b>: verbose</p>
<p><b>-w</b> file: Read FITS WCS from this file</p>
<p><b>-x</b> num num: X and Y coordinates of reference pixel (default is center)</p>
