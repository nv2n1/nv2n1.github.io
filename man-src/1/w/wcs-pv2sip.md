---
title: "wcs-pv2sip(1)"
name: "wcs-pv2sip"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcs-pv2sip/"
description: "wcs-pv2sip – Convert TPV WCS headers to SIP distortion headers"
---

<p>wcs-pv2sip – Convert TPV WCS headers to SIP distortion headers</p> <h2>SYNOPSIS</h2>
<pre><code>wcs-pv2sip [options] input-wcs output-wcs</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>order</i></dt> 
<dd>SIP polynomial order to fit (default: 5)</dd> 
<dt><b>-e</b> <i>ext</i></dt> 
<dd>FITS HDU number to read WCS from (default 0 = primary)</dd> 
<dt><b>-S</b></dt> 
<dd>Do NOT do the wcs_shift thing</dd> 
<dt><b>-s</b></dt> 
<dd>Treat input as Scamp .head file</dd> 
<dt><b>-t</b></dt> 
<dd>Override the CTYPE* cards in the WCS header, and assume they are TAN.</dd> 
<dt><b>-v</b></dt> 
<dd>+verboseness</dd> 
<dt><b>-W</b> <i>int</i></dt> 
<dd>Set the IMAGEW in the output file</dd> 
<dt><b>-H</b> <i>int</i></dt> 
<dd>Set the IMAGEH in the output file</dd> 
<dt><b>-x</b> <i>num</i></dt> 
<dd>x-low (default: 1)</dd> 
<dt><b>-y</b> <i>num</i></dt> 
<dd>y-low (default: 1)</dd> 
<dt><b>-X</b> <i>num</i></dt> 
<dd>x-high (default: image width)</dd> 
<dt><b>-Y</b> <i>num</i></dt> 
<dd>y-high (default: image width)</dd> 
<dt><b>-a</b> <i>size</i></dt> 
<dd>Set the pixel values used to compute the distortion polynomials with (default: closest to 100 yielding whole number of steps)</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
