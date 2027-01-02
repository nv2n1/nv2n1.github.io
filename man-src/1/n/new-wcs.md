---
title: "new-wcs(1)"
name: "new-wcs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-new-wcs/"
description: "new-wcs – Merge a WCS solution with existing FITS header cards"
---

<p>new-wcs – Merge a WCS solution with existing FITS header cards</p> <h2>SYNOPSIS</h2>
<pre><code>new-wcs -i input-file</code></pre><h2>DESCRIPTION</h2>
<p>Merge a WCS solution with existing FITS header cards. This can be used to create a new image file containing the WCS headers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>WCS file</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output file</dd> 
<dt><b>-d</b></dt> 
<dd>Also copy the data segment</dd> 
<dt><b>-v</b></dt> 
<dd>+verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
