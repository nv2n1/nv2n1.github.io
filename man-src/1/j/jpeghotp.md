---
title: "jpeghotp(1)"
name: "jpeghotp"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpeghotp/"
description: "jpeghotp – find hot or dead pixels in otherwise black or white JPEG images"
---

<p>jpeghotp – find hot or dead pixels in otherwise black or white JPEG images</p> <h2>SYNOPSIS</h2>
<pre><code>jpeghotp [OPTION]... JPEG-FILE [PIXEL-BLOCKS-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Jpeghotp automatically finds hot pixels in an otherwise black JPEG image (default) or dead pixels in an otherwise white JPEG image (if the <b>--invert</b> option is specified). The output is suitable as a pixel block specification file for the <b>jpegpixi</b>(1) program. A typical application is to process an image taken with a digital camera with CCD defects.</p>
<p>To obtain a black image, take a picture in total darkness or with covered lens. To obtain a while image, take an overexposed picture of a well-lit piece of white paper.</p>
<p><i>JPEG-FILE</i> is the filename of the JPEG image to read. It can be <b>-</b>, which refers to standard input.</p>
<p><i>PIXEL-BLOCKS-FILE</i> is the name of the file to write the coordinates and sizes of the hot (or dead) pixel blocks to. If it is omitted, the coordinates and sizes are written to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>THRESHOLD</i>, <b>--threshold</b>=<i>THRESHOLD</i></dt> 
<dd>Specify the threshold between noise and signal. Pixel luminosities below the threshold are considered CCD noise, luminosities above are considered hot pixels. <i>THRESHOLD</i> must be a number between 0 and 100 followed by a percent character (<b>%</b>). The default is <b>10%</b>.</dd> 
<dt><b>-i, </b><b>--invert</b></dt> 
<dd>Invert the image. If this option is specified, dead pixels in an otherwise white image instead of hot pixels in an otherwise black image are found.</dd> 
<dt><b>-c</b>, <b>--comments</b></dt> 
<dd>Output comments with the luminosities of the hot (or dead) pixel blocks. This can be helpful in hand tuning the pixel blocks file.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a short help text and exit immediately.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit immediately.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to &lt;martin-jpegpixi@zero-based.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003, 2004, 2005 Martin Dickopp</p>
<p>Jpeghotp is free software; it may be copied and/or modified under the terms of the GNU General Public License version 2 or (at your option) any later version. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>jpegpixi</b>(1)</p>
<p>The jpegpixi homepage: http://www.zero-based.org/software/jpegpixi/</p>
