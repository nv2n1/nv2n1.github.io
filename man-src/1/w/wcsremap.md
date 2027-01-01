---
title: "wcsremap(1)"
name: "wcsremap"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcsremap/"
description: "wcsremap – AME"
---

<p>wcsremap – AME</p> <h2>SYNOPSIS</h2>
<pre><code>remap [-v][-f WCSfile][-a rot][[-b][-j] ra dec][-i bits][-l num] file1.fit file2.fit ... filen.fit</code></pre><h2>DESCRIPTION</h2>
<p>Remap FITS or IRAF images into single FITS image using WCS</p>
<dl> 
 
<dd>or : remap [-v][-f WCSfile][-a rot][[-b][-j] ra dec][-i bits][-l num] @filelist <b>-a</b>: Output rotation angle in degrees (default 0) <b>-b</b> ra dec: Output center in B1950 (FK4) RA and Dec <b>-e</b> long lat: Output center in ecliptic longitude and latitude <b>-f</b> file: Use WCS from this file as output WCS <b>-g</b> long lat: Output center in galactic longitude and latitude <b>-i</b> num: Number of bits per output pixel (default is input) <b>-j</b> ra dec: center in J2000 (FK5) RA and Dec <b>-l</b> num: Log every num rows of output image <b>-m</b> mode: c closest pixel (more to come) <b>-n</b> num: integer pixel value for blank pixel <b>-o</b> name: Name for output image <b>-p</b> secpix: Output plate scale in arcsec/pixel (default =input) <b>-s</b>: Set BZERO and BSCALE in output file from input file <b>-t</b>: Number of samples per linear output pixel <b>-u</b>: Delete distortion keywords from output file <b>-v</b>: Verbose <b>-w</b> type: Output WCS type (input is default) <b>-x</b> x y: Output image reference X and Y coordinates (default is center) <b>-y</b> nx ny: Output image dimensions (default is first input image)</dd>
</dl>
