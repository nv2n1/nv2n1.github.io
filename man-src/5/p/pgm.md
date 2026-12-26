---
title: "pgm(5)"
name: "pgm"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pgm/"
description: "pgm – Netpbm grayscale image format"
---

<p>pgm – Netpbm grayscale image format</p>
 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p>The PGM format is a lowest common denominator grayscale file format. It is designed to be extremely easy to learn and write programs for. (It's so simple that most people will simply reverse engineer it because it's easier than reading this specification).</p>
<p>A PGM image represents a grayscale graphic image. There are many pseudo-PGM formats in use where everything is as specified herein except for the meaning of individual pixel values. For most purposes, a PGM image can just be thought of an array of arbitrary integers, and all the programs in the world that think they're processing a grayscale image can easily be tricked into processing something else.</p>
<p>The name &quot;PGM&quot; is an acronym derived from &quot;Portable Gray Map.&quot;</p>
<p>One official variant of PGM is the transparency mask. A transparency mask in Netpbm is represented by a PGM image, except that in place of pixel intensities, there are opaqueness values. See below.</p>
 <h2>THE FORMAT</h2>
<p>The format definition is as follows. You can use the <b>libnetpbm</b>(1) C subroutine library to conveniently and accurately read and interpret the format.</p>
<p>A PGM file consists of a sequence of one or more PGM images. There are no data, delimiters, or padding before, after, or between images.</p>
<p>Each PGM image consists of the following:</p>

<ul> <li>A &quot;magic number&quot; for identifying the file type. A pgm image's magic number is the two characters &quot;P5&quot;.  </li> <li>Whitespace (blanks, TABs, CRs, LFs).  </li> <li>A width, formatted as ASCII characters in decimal.  </li> <li>Whitespace.  </li> <li>A height, again in ASCII decimal.  </li> <li>Whitespace.  </li> <li>The maximum gray value (Maxval), again in ASCII decimal. Must be less than 65536, and more than zero.  </li> <li>A single whitespace character (usually a newline).  </li> <li>A raster of Height rows, in order from top to bottom. Each row consists of Width gray values, in order from left to right. Each gray value is a number from 0 through Maxval, with 0 being black and Maxval being white. Each gray value is represented in pure binary by either 1 or 2 bytes. If the Maxval is less than 256, it is 1 byte. Otherwise, it is 2 bytes. The most significant byte is first. <p>A row of an image is horizontal. A column is vertical. The pixels in the image are square and contiguous.</p> <p>Each gray value is a number proportional to the intensity of the pixel, adjusted by the ITU-R Recommendation BT.709 gamma transfer function. (That transfer function specifies a gamma number of 2.2 and has a linear section for small intensities). A value of zero is therefore black. A value of Maxval represents CIE D65 white and the most intense value in the image and any other image to which the image might be compared.</p> <p>BT.709's range of channel values (16-240) is irrelevant to PGM.</p> <p>Note that a common variation from the PGM format is to have the gray value be &quot;linear,&quot; i.e. as specified above except without the gamma adjustment. <b>pnmgamma</b> takes such a PGM variant as input and produces a true PGM as output.</p> <p>Another popular variation from PGM is to substitute the newer sRGB transfer function for the BT.709 one. You can use <b>pnmgamma</b> to convert between this variation and true PGM.</p> <p>In the transparency mask variation from PGM, the value represents opaqueness. It is proportional to the fraction of intensity of a pixel that would show in place of an underlying pixel. So what normally means white represents total opaqueness and what normally means black represents total transparency. In between, you would compute the intensity of a composite pixel of an &quot;under&quot; and &quot;over&quot; pixel as under * (1-(alpha/alpha_maxval)) + over * (alpha/alpha_maxval). Note that there is no gamma transfer function in the transparency mask.</p>   </li>
</ul>
<p>Strings starting with &quot;#&quot; may be comments, the same as with <b>PBM</b>(1).</p>
<p>Note that you can use <b>pamdepth</b> to convert between the format with 1 byte per gray value and the one with 2 bytes per gray value.</p>
<p>All characters referred to herein are encoded in ASCII. &quot;newline&quot; refers to the character known in ASCII as Line Feed or LF. A &quot;white space&quot; character is space, CR, LF, TAB, VT, or FF (I.e. what the ANSI standard C isspace() function calls white space).</p>
 <h3>Minimal Subset</h3>
<p>The PGM format is so simple that many programmers write programs to process <br/> it directly, without using a library such as <b>libnetpbm</b>, reverse <br/> engineering a subset of the format from examples rather than using the <br/> specification. Therefore, if you want to produce an image that as many <br/> programs as possible can read, you should stick to the following subset.</p>
<p>The image consists of the following bytes:</p>

<ul> <li>'P5' followed by newline</li> <li>width and height separated by a space (e.g. '50 100'), <br/> followed by newline</li> <li>maxval, followed by newline. At most 255; even more minimally, 255 <br/> exactly.</li> <li>The raster  </li>
</ul>
<p>There is only one image in the file.</p>
<p>The program <b>pnmtopnm</b> produces this minimal subset, so if you have a <br/> more complex PGM image, you can pass it to to a less tolerant program <br/> through <b>pnmtopnm</b>. <b>pamdepth</b> can make the maxval 255.</p>

 <h3>Plain PGM</h3>
<p>There is actually another version of the PGM format that is fairly rare: &quot;plain&quot; PGM format. The format above, which generally considered the normal one, is known as the &quot;raw&quot; PGM format. See <b>pbm</b>(1) for some commentary on how plain and raw formats relate to one another and how to use them.</p>
<p>The difference in the plain format is:</p>

<ul> <li>There is exactly one image in a file.</li> <li>The magic number is P2 instead of P5.</li> <li>Each pixel in the raster is represented as an ASCII decimal number (of arbitrary size).</li> <li>Each pixel in the raster has white space before and after it. There must be at least one character of white space between any two pixels, but there is no maximum.</li> <li>No line should be longer than 70 characters.  </li>
</ul>
<p>Here is an example of a small image in the plain PGM format.</p>

<pre>P2
# feep.pgm
24 7
15
0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
0  3  3  3  3  0  0  7  7  7  7  0  0 11 11 11 11  0  0 15 15 15 15  0
0  3  0  0  0  0  0  7  0  0  0  0  0 11  0  0  0  0  0 15  0  0 15  0
0  3  3  3  0  0  0  7  7  7  0  0  0 11 11 11  0  0  0 15 15 15 15  0
0  3  0  0  0  0  0  7  0  0  0  0  0 11  0  0  0  0  0 15  0  0  0  0
0  3  0  0  0  0  0  7  7  7  7  0  0 11 11 11 11  0  0 15  0  0  0  0
0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
</pre>
<p>There is a newline character at the end of each of these lines.</p>
<p>Programs that read this format should be as lenient as possible, accepting anything that looks remotely like a PGM image.</p>

 <h2>INTERNET MEDIA TYPE</h2>
<p>No Internet Media Type (aka MIME type, content type) for PGM has been registered with IANA, but the value image/x-portable-graymap is conventional.</p>
<p>Note that the PNM Internet Media Type image/x-portable-anymap also applies.</p>

 <h2>FILE NAME</h2>
<p>There are no requirements on the name of a PGM file, but the convention is to use the suffix &quot;.pgm&quot;. &quot;pnm&quot; is also conventional, for cases where distinguishing between the particular subformats of PNM is not convenient.</p>

 <h2>COMPATIBILITY</h2>
<p>Before April 2000, a raw format PGM file could not have a maxval greater than 255. Hence, it could not have more than one byte per sample. Old programs may depend on this.</p>
<p>Before July 2000, there could be at most one image in a PGM file. As a result, most tools to process PGM files ignore (and don't read) any data after the first image.</p>
 <h2>SEE ALSO</h2>
<p><b>pnm</b>(1), <b>pbm</b>(1), <b>ppm</b>(1), <b>pam</b>(1), <b>libnetpbm</b>(1), <b>programs that process PGM</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989, 1991 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pgm.html</b></dd>
</dl>
