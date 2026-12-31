---

title: "imrot(1)"
name: "imrot"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imrot/"
description: "imrot – Rotate and/or Reflect FITS and IRAF image files"
---

<p>imrot - Rotate and/or Reflect FITS and IRAF image files</p> <h2>Synopsis</h2>
<pre><code>imrot [options] Fits or IRAF file(s)</code></pre><h2>Description</h2>
<p><i>imrot</i> is a utility for rotating and/or reflecting FITS or IRAF images. Images can be rotated only in multiples of 90 degrees. The image may be output with a different data type than that in which it is input, and IRAF files may be written out as FITS files.</p> <h2>Options</h2>
<p><b>-a</b> Mirror if IRAF image WCS says to <b>-f</b> Write FITS image from IRAF input <b>-l</b> Reflect image across vertical axis <b>-o</b> Allow overwriting of input image, else write new one <b>-r &lt;angle&gt;</b> Image rotation angle in degrees (default 0) <b>-s</b> Split multi-extension FITS file <b>-v</b> Verbose <b>-x &lt;num&gt;</b> Output pixel size in bits (FITS code, default=input) Allowed values are 8, 16, 32 for integers, -16 for unsigned integers, and -32 and -64 for 4- and 8-byte floating point numbers</p>
 <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
