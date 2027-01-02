---
title: "wcs-resample(1)"
name: "wcs-resample"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcs-resample/"
description: "wcs-resample – Project one FITS image onto another image."
---

<p>wcs-resample – Project one FITS image onto another image.</p> <h2>SYNOPSIS</h2>
<pre><code>wcs-resample [options] input-FITS output-WCS output-FITS</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b> <i>extension</i></dt> 
<dd>Input image FITS extension (default: 0)</dd> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>Input WCS file (default is to read WCS from input FITS image)</dd> 
<dt><b>-e</b> <i>file</i></dt> 
<dd>Input WCS FITS extension (default: 0)</dd> 
<dt><b>-x</b> <i>extension</i></dt> 
<dd>Output WCS FITS extension (default: 0)</dd> 
<dt><b>-L</b> <i>order</i></dt> 
<dd>Lanczos order (default: nearest-neighbor resampling)</dd> 
<dt><b>-z</b></dt> 
<dd>Zero out inf/nan input image value</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
