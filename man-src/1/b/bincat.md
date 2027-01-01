---
title: "bincat(1)"
name: "bincat"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bincat/"
description: "bincat – AME"
---

<p>bincat – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-v][-a degrees][-p scale][-b ra dec][-j ra dec][-s nx ny] filename</code></pre><h2>DESCRIPTION</h2>
<p>Bin catalog into a FITS image</p>
<dl> 
 
<dd>[-x x y] [-c catname] file.fits ...</dd>
</dl>
<p><b>-a</b> ang: initial rotation angle in degrees (default 0)</p>
<p><b>-b</b> ra dec: initial center in B1950 (FK4) RA and Dec</p>
<p><b>-c</b> name: name of source catalog to bin</p>
<p><b>-d</b>: set CDELTn, CROTAn instead of CD matrix</p>
<p><b>-f</b> num: Set flux scaling factor (number if 0)</p>
<p><b>-g</b> long lat: initial center in Galactic longitude and latitude</p>
<p><b>-j</b> ra dec: initial center in J2000 (FK5) RA and Dec</p>
<p><b>-mx</b> mag1[,mag2]: Magnitude #x limit(s) (only one set allowed, default none)</p>
<p><b>-o</b> num: output pixel size in bits (FITS BITPIX, default=0)</p>
<p><b>-p</b> num: initial plate scale in arcsec per pixel (default 0)</p>
<p><b>-s</b> num num: size of image in x and y pixels (default 100x100)</p>
<p><b>-t</b> proj: set FITS CTYPE projection (default TAN)</p>
<p><b>-v</b>: verbose</p>
<p><b>-w</b> file: read WCS information from this FITS file</p>
<p><b>-x</b> x y: X and Y coordinates of reference pixel (default is center)</p>
<p><b>-z</b>: use AIPS classic projections instead of WCSLIB</p>
