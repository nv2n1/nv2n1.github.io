---
title: "ppm(5)"
name: "ppm"
section: "5"
letter: "p"
url: "/docs/linux/man/5-ppm/"
description: "PPM – Netpbm color image format"
---

<p>PPM – Netpbm color image format</p>
 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p>The PPM format is a lowest common denominator color image file format.</p>
<p>It should be noted that this format is egregiously inefficient. It is highly redundant, while containing a lot of information that the human eye can't even discern. Furthermore, the format allows very little information about the image besides basic color, which means you may have to couple a file in this format with other independent information to get any decent use out of it. However, it is very easy to write and analyze programs to process this format, and that is the point.</p>
<p>It should also be noted that files often conform to this format in every respect except the precise semantics of the sample values. These files are useful because of the way PPM is used as an intermediary format. They are informally called PPM files, but to be absolutely precise, you should indicate the variation from true PPM. For example, &quot;PPM using the red, green, and blue colors that the scanner in question uses.&quot;</p>
<p>The name &quot;PPM&quot; is an acronym derived from &quot;Portable Pixel Map.&quot; Images in this format (or a precursor of it) were once also called &quot;portable pixmaps.&quot;</p>
 <h2>THE FORMAT</h2>
<p>The format definition is as follows. You can use the <b>libnetpbm</b>(1) C subroutine library to read and interpret the format conveniently and accurately.</p>
<p>A PPM file consists of a sequence of one or more PPM images. There are no data, delimiters, or padding before, after, or between images.</p>
<p>Each PPM image consists of the following:</p>

<ul> <li>A &quot;magic number&quot; for identifying the file type. A ppm image's magic number is the two characters &quot;P6&quot;.</li> <li>Whitespace (blanks, TABs, CRs, LFs).</li> <li>A width, formatted as ASCII characters in decimal.</li> <li>Whitespace.</li> <li>A height, again in ASCII decimal.</li> <li>Whitespace.</li> <li>The maximum color value (Maxval), again in ASCII decimal. Must be less than 65536 and more than zero.  </li> <li>A single whitespace character (usually a newline).  </li> <li>A raster of Height rows, in order from top to bottom. Each row consists of Width pixels, in order from left to right. Each pixel is a triplet of red, green, and blue samples, in that order. Each sample is represented in pure binary by either 1 or 2 bytes. If the Maxval is less than 256, it is 1 byte. Otherwise, it is 2 bytes. The most significant byte is first. <p>A row of an image is horizontal. A column is vertical. The pixels in the image are square and contiguous.</p> <p>In the raster, the sample values are &quot;nonlinear.&quot; They are proportional to the intensity of the ITU-R Recommendation BT.709 red, green, and blue in the pixel, adjusted by the BT.709 gamma transfer function. (That transfer function specifies a gamma number of 2.2 and has a linear section for small intensities). A value of Maxval for all three samples represents CIE D65 white and the most intense color in the color universe of which the image is part (the color universe is all the colors in all images to which this image might be compared).</p> <p>BT.709's range of channel values (16-240) is irrelevant to PPM.</p> <p>ITU-R Recommendation BT.709 is a renaming of the former CCIR Recommendation 709. When CCIR was absorbed into its parent organization, the ITU, ca. 2000, the standard was renamed. This document once referred to the standard as CIE Rec. 709, but it isn't clear now that CIE ever sponsored such a standard.</p> <p>Note that another popular color space is the newer sRGB. A common variation from PPM is to substitute this color space for the one specified. You can use <b>pnmgamma</b> to convert between this variation and true PPM.</p> <p>Note that a common variation from the PPM format is to have the sample values be &quot;linear,&quot; i.e. as specified above except without the gamma adjustment. <b>pnmgamma</b> takes such a PPM variant as input and produces a true PPM as output.</p>   </li>
</ul>
<p>Strings starting with &quot;#&quot; may be comments, the same as with <b>PBM</b>(1).</p>
<p>Note that you can use <b>pamdepth</b> to convert between the format with 1 byte per sample and the one with 2 bytes per sample.</p>
<p>All characters referred to herein are encoded in ASCII. &quot;newline&quot; refers to the character known in ASCII as Line Feed or LF. A &quot;white space&quot; character is space, CR, LF, TAB, VT, or FF (I.e. what the ANSI standard C isspace() function calls white space).</p>
 <h3>Minimal Subset</h3>
<p>The PPM format is so simple that many programmers write programs to process <br/> it directly, without using a library such as <b>libnetpbm</b>, reverse <br/> engineering a subset of the format from examples rather than using the <br/> specification. Therefore, if you want to produce an image that as many <br/> programs as possible can read, you should stick to the following subset.</p>
<p>The image consists of the following bytes:</p>

<ul> <li>'P6' followed by newline</li> <li>width and height separated by a space (e.g. '50 100'), <br/> followed by newline</li> <li>maxval, followed by newline. At most 255; even more minimally, 255 <br/> exactly.</li> <li>The raster  </li>
</ul>
<p>There is only one image in the file.</p>
<p>The program <b>pnmtopnm</b> produces this minimal subset, so if you have a <br/> more complex PGM image, you can pass it to to a less tolerant program <br/> through <b>pnmtopnm</b>. <b>pamdepth</b> can make the maxval 255.</p>

 <h3>Plain PPM</h3>
<p>There is actually another version of the PPM format that is fairly rare: &quot;plain&quot; PPM format. The format above, which generally considered the normal one, is known as the &quot;raw&quot; PPM format. See <b><b>pbm</b> </b>(1) for some commentary on how plain and raw formats relate to one another and how to use them.</p>
<p>The difference in the plain format is:</p>

<ul> <li>There is exactly one image in a file.</li> <li>The magic number is P3 instead of P6.</li> <li>Each sample in the raster is represented as an ASCII decimal number (of arbitrary size).</li> <li>Each sample in the raster has white space before and after it. There must be at least one character of white space between any two samples, but there is no maximum. There is no particular separation of one pixel from another -- just the required separation between the blue sample of one pixel from the red sample of the next pixel.</li> <li>No line should be longer than 70 characters.  </li>
</ul>
<p>Here is an example of a small image in this format.</p>
<pre>P3
# feep.ppm
4 4
15
 0  0  0    0  0  0    0  0  0   15  0 15
 0  0  0    0 15  7    0  0  0    0  0  0
 0  0  0    0  0  0    0 15  7    0  0  0
15  0 15    0  0  0    0  0  0    0  0  0
</pre>
<p>There is a newline character at the end of each of these lines.</p>
<p>Programs that read this format should be as lenient as possible, accepting anything that looks remotely like a PPM image.</p>

 <h2>INTERNET MEDIA TYPE</h2>
<p>No Internet Media Type (aka MIME type, content type) for PPM has been registered with IANA, but the value image/x-portable-pixmap is conventional.</p>
<p>Note that the PNM Internet Media Type image/x-portable-anymap also applies.</p>

 <h2>FILE NAME</h2>
<p>There are no requirements on the name of a PPM file, but the convention is to use the suffix &quot;.ppm&quot;. &quot;pnm&quot; is also conventional, for cases where distinguishing between the particular subformats of PNM is not convenient.</p>

 <h2>COMPATIBILITY</h2>
<p>Before April 2000, a raw format PPM file could not have a maxval greater than 255. Hence, it could not have more than one byte per sample. Old programs may depend on this.</p>
<p>Before July 2000, there could be at most one image in a PPM file. As a result, most tools to process PPM files ignore (and don't read) any data after the first image.</p>
 <h2>SEE ALSO</h2>
<p><b>pnm</b>(1), <b>pgm</b>(1), <b>pbm</b>(1), <b>pam</b>(1), <b>programs that process PPM</b>(1)</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/ppm.html</b></dd>
</dl>
