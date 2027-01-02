---
title: "unibmpbump(1)"
name: "unibmpbump"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unibmpbump/"
description: "unibmpbump – adjust a .bmp image for unibmp2hex processing"
---

<p>unibmpbump – adjust a .bmp image for unibmp2hex processing</p> <h2>SYNOPSIS</h2>
<pre><code>unibmpbump [-iinput-file.bmp] [-ooutput-file.bmp] [-v|--verbose] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>unibmpbump</b> reads a Microsoft Bitmap Graphics (&quot;.bmp&quot;) graphics image file and, if it appears to be in a known format, converts it for processing by <b>unibmp2hex</b>(1).</p>
<p><b>unibmpbump</b> supports the following Device Independent Bitmap (DIB) header byte lengths for input image files:</p> <dl> 
<dt>12</dt> 
<dd>The BITMAPCOREHEADER format. This was the original Microsoft Windows header format. It has not been encoutered, and was added only as a subset of the formats that appear below.</dd> 
<dt>40</dt> 
<dd>The BITMAPINFOHEADER format. This is the format that most graphics creation programs support, and is the header format that <b>unibmp2hex</b> expects.</dd> 
<dt>108</dt> 
<dd>The BITMAPV4HEADER format. This is the format that the Image Magick <b>convert</b> program creates when converting a PNG image to a BMP image using the &quot;-monochrome&quot; option.</dd> 
<dt>124</dt> 
<dd>The BITMAPV5HEADER format. This is the format that the Image Magick <b>convert</b> program creates when converting a PNG image to a BMP image without the &quot;-monochrome&quot; option; <b>convert</b> will encode the image as a &quot;grayscale&quot; image, but with only two colors: black and white.</dd>
</dl> <p><b>unibmpbump</b> is able to read files created by <b>unihex2png</b> that were subsequently saved as BMP files, for example by the <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1) program, which is part of the Image Magick package. Images created by <b>unihex2png</b>(1) are 544 rows high by 560 columns wide. Images created by <b>unihex2bmp</b>(1) are 544 rows high by 576 columns wide. Thus, if the input Bitmap Graphics file is 544 by 560 pixels, <b>unibmpbump</b> assumes that the file was originally a Portable Network Graphics (&quot;.png&quot;) file created by <b>unihex2png</b> and realigns the glyphs so they are positioned as <b>unibmp2hex</b> expects.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify an input Bitmaps Graphics (&quot;.bmp&quot;) file. If no input file is specified, input is taken from stdin. The input file must be either 544 rows by 560 columns (for a file created by <b>unihex2png</b> originally) or 544 rows by 576 columns (for a file created by <b>unihex2bmp</b> originally).</dd> 
<dt><b>-o</b></dt> 
<dd>Specify an output Bitmaps Graphics (&quot;.bmp&quot;) file. If no output file is specified, output is sent to stdout. The output file will be 544 rows high by 576 columns wide with a 40 byte Device Independent Bitmap (DIB) header, which is the format that <b>unibmp2hex</b> expects.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output. Print information about the input file on stderr.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version of <b>unibmpbump</b> and exit.</dd>
</dl> <h2>FILES</h2>
<p>Bitmap Graphics (&quot;.bmp&quot;) input and output files.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unibmpbump</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unibmpbump</b> is Copyright © 2019 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
