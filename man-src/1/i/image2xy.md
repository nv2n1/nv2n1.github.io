---
title: "image2xy(1)"
name: "image2xy"
section: "1"
letter: "i"
url: "/docs/linux/man/1-image2xy/"
description: "image2xy – Source extractor."
---

<p>image2xy – Source extractor.</p> <h2>SYNOPSIS</h2>
<pre><code>image2xy [options] fitsname.fits</code></pre><h2>DESCRIPTION</h2>
<p>Read a FITS file, find objects, and write out X, Y, FLUX to fitsname.xy.fits.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>Read from a single FITS extension</dd> 
<dt><b>-O</b></dt> 
<dd>Overwrite existing output file.</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Write XYlist to given filename.</dd> 
<dt><b>-L</b> <i>order</i></dt> 
<dd>Lanczos order</dd> 
<dt><b>-8</b></dt> 
<dd>Don't use optimization for byte (u8) images.</dd> 
<dt><b>-H</b></dt> 
<dd>Downsample by a factor of 2 before running simplexy.</dd> 
<dt><b>-d</b> <i>factor</i></dt> 
<dd>Downsample by an integer factor before running simplexy.</dd> 
<dt><b>-D</b> <i>factor</i></dt> 
<dd>Downsample, if necessary, by this many factors of two.</dd> 
<dt><b>-s</b> <i>scale</i></dt> 
<dd>Set median-filter box size (default 100 pixels)</dd> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Set Gaussian PSF sigma (default 1 pixel)</dd> 
<dt><b>-g</b> <i>sigma</i></dt> 
<dd>Set image noise level</dd> 
<dt><b>-p</b> <i>significance</i></dt> 
<dd>Set significance level of peaks in sigmas (default 8 sigmas)</dd> 
<dt><b>-a</b> <i>saddle</i></dt> 
<dd>Set &quot;saddle&quot; level joining peaks i sigmas (default 5 sigmas)</dd> 
<dt><b>-P</b> <i>plane</i></dt> 
<dd>Pull out a single plane of a multi-color image (default: first plane)</dd> 
<dt><b>-b</b></dt> 
<dd>Don't do (median-based) background subtraction</dd> 
<dt><b>-G</b> <i>background</i></dt> 
<dd>Subtract this 'global' background value; implies <b>-b</b></dd> 
<dt><b>-m</b></dt> 
<dd>Set maximum extended object size for deblending (default 2000 pixels)</dd> 
<dt><b>-S</b> <i>file</i></dt> 
<dd>Save background-subtracted image to this filename (FITS float image)</dd> 
<dt><b>-B</b> <i>file</i></dt> 
<dd>Save background image to filename</dd> 
<dt><b>-U</b> <i>file</i></dt> 
<dd>Save smoothed background-subtracted image to filename</dd> 
<dt><b>-M</b> <i>file</i></dt> 
<dd>Save mask image to filename</dd> 
<dt><b>-C</b> <i>file</i></dt> 
<dd>Save connected-components image to filename</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose. repeat for more and more verboseness</dd> 
<dt>image2xy 'file.fits[1]'</dt> 
<dd>Process first extension.</dd> 
<dt>image2xy 'file.fits[2]'</dt> 
<dd>Process second extension</dd> 
<dt>image2xy file.fits+2</dt> 
<dd>Same as above</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
