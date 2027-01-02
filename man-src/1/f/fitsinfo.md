---
title: "fitsinfo(1)"
name: "fitsinfo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsinfo/"
description: "fitsinfo – Print a summary of the HDUs in one or more FITS files(s)"
---

<p>fitsinfo – Print a summary of the HDUs in one or more FITS files(s)</p> <h2>SYNOPSIS</h2>
<pre><code>fitsinfo filename [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>fitsinfo</b> is a command-line script based on astropy.io.fits for printing a summary of the HDUs in one or more FITS files(s) to the standard output.</p> <h2>EXAMPLES</h2>
<p>Example usage of <b>fitsinfo</b>:</p>
<p>1. Print a summary of the HDUs in a FITS file:</p>
<p> <br/> $ fitsinfo filename.fits</p>
<p> <br/> Filename: filename.fits <br/> No. Name Type Cards Dimensions Format <br/> 0 PRIMARY PrimaryHDU 138 () <br/> 1 SCI ImageHDU 61 (800, 800) int16 <br/> 2 SCI ImageHDU 61 (800, 800) int16 <br/> 3 SCI ImageHDU 61 (800, 800) int16 <br/> 4 SCI ImageHDU 61 (800, 800) int16</p>
<p>2. Print a summary of HDUs of all the FITS files in the current directory:</p>
<p> <br/> $ fitsinfo *.fits</p>
