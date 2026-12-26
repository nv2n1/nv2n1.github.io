---
title: "pbm(5)"
name: "pbm"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pbm/"
description: "pbm – Netpbm bi-level image format"
---

<p>pbm – Netpbm bi-level image format</p>
 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p>The PBM format is a lowest common denominator monochrome file format. It serves as the common language of a large family of bitmap image conversion filters. Because the format pays no heed to efficiency, it is simple and general enough that one can easily develop programs to convert to and from just about any other graphics format, or to manipulate the image.</p>
<p>The name &quot;PBM&quot; is an acronym derived from &quot;Portable Bit Map.&quot;</p>
<p>This is not a format that one would normally use to store a file or to transmit it to someone -- it's too expensive and not expressive enough for that. It's just an intermediary format. In it's purest use, it lives only in a pipe between two other programs.</p>
 <h2>THE LAYOUT</h2>
<p>The format definition is as follows.</p>
<p>A PBM file consists of a sequence of one or more PBM images. There are no data, delimiters, or padding before, after, or between images.</p>
<p>Each PBM image consists of the following:</p>

<ul> <li>A &quot;magic number&quot; for identifying the file type. A pbm image's magic number is the two characters &quot;P4&quot;.  </li> <li>Whitespace (blanks, TABs, CRs, LFs).  </li> <li>The width in pixels of the image, formatted as ASCII characters in decimal.  </li> <li>Whitespace.  </li> <li>The height in pixels of the image, again in ASCII decimal.  </li> <li>A single whitespace character (usually a newline).  </li> <li>A raster of Height rows, in order from top to bottom. Each row is Width bits, packed 8 to a byte, with don't care bits to fill out the last byte in the row. Each bit represents a pixel: 1 is black, 0 is white. The order of the pixels is left to right. The order of their storage within each file byte is most significant bit to least significant bit. The order of the file bytes is from the beginning of the file toward the end of the file. <p>A row of an image is horizontal. A column is vertical. The pixels in the image are square and contiguous.</p>  </li> <li>Before the whitespace character that delimits the raster, any characters from a &quot;#&quot; to but not including the next carriage return or newline character, or end of file, is a comment and is ignored. <p>(Before June 2024, the carriage return or line feed was specified to be <br/> part of the comment and ignored, but in the 22 years that comments had <br/> existed in the specification, Netpbm never implemented that).</p>   </li>
</ul>
<p>All characters referred to herein are encoded in ASCII. &quot;newline&quot; refers to the character known in ASCII as Line Feed or LF. A &quot;white space&quot; character is space, CR, LF, TAB, VT, or FF (I.e. what the ANSI standard C isspace() function calls white space).</p>
 <h3>Minimal Subset</h3>
<p>The PBM format is so simple that many programmers write programs to process <br/> it directly, without using a library such as <b>libnetpbm</b>, reverse <br/> engineering a subset of the format from examples rather than using the <br/> specification. Therefore, if you want to produce an image that as many <br/> programs as possible can read, you should stick to the following subset.</p>
<p>The image consists of the following bytes:</p>

<ul> <li>'P4' followed by newline</li> <li>width and height separated by a space (e.g. '50 100'), <br/> followed by newline</li> <li>The raster  </li>
</ul>
<p>There is only one image in the file.</p>
<p>The program <b>pnmtopnm</b> produces this minimal subset, so if you have a <br/> more complex PBM image, you can pass it to to a less tolerant program <br/> through <b>pnmtopnm</b>.</p>

 <h3>Plain PBM</h3>
<p>There is actually another version of the PBM format, even more simplistic, more lavishly wasteful of space than PBM, called Plain PBM. Plain PBM actually came first, but even its inventor couldn't stand its recklessly squanderous use of resources after a while and switched to what we now know as the regular PBM format. But Plain PBM is so redundant -- so overstated -- that it's virtually impossible to break. You can send it through the most liberal mail system (which was the original purpose of the PBM format) and it will arrive still readable. You can flip a dozen random bits and easily piece back together the original image. And we hardly need to define the format here, because you can decode it by inspection.</p>
<p>Netpbm programs generate Raw PBM format instead of Plain PBM by default, but the common option <b>-plain</b> chooses Plain PBM.</p>
<p>The difference is:</p>

<ul> <li>There is exactly one image in a file.</li> <li>The &quot;magic number&quot; is &quot;P1&quot; instead of &quot;P4&quot;.</li> <li>Each pixel in the raster is represented by a byte containing ASCII '1' or '0', representing black and white respectively. There are no fill bits at the end of a row.</li> <li>White space in the raster section is ignored.</li> <li>You can put any junk you want after the raster, if it starts with a white space character.</li> <li>No line should be longer than 70 characters.  <p>Here is an example of a small image in the plain PBM format.</p> <pre>P1
# feep.pbm
24 7
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
0 1 1 1 1 0 0 1 1 1 1 0 0 1 1 1 1 0 0 1 1 1 1 0
0 1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 1 0
0 1 1 1 0 0 0 1 1 1 0 0 0 1 1 1 0 0 0 1 1 1 1 0
0 1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0
0 1 0 0 0 0 0 1 1 1 1 0 0 1 1 1 1 0 0 1 0 0 0 0
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
    </pre> </li>
</ul>
<p>There is a newline character at the end of each of these lines.</p>
<p>You can generate the Plain PBM format from the regular PBM format (first image in the file only) with the <b>pnmtoplainpnm</b> program.</p>
<p>Programs that read this format should be as lenient as possible, accepting anything that looks remotely like a bitmap.</p>

 <h2>INTERNET MEDIA TYPE</h2>
<p>No Internet Media Type (aka MIME type, content type) for PBM has been registered with IANA, but the value image/x-portable-bitmap is conventional.</p>
<p>Note that the PNM Internet Media Type image/x-portable-anymap also applies.</p>

 <h2>FILE NAME</h2>
<p>There are no requirements on the name of a PBM file, but the convention is to use the suffix &quot;.pbm&quot;. &quot;pnm&quot; is also conventional, for cases where distinguishing between the particular subformats of PNM is not convenient.</p>

 <h2>COMPATIBILITY</h2>
<p>Before July 2000, there could be at most one image in a PBM file. As a result, most tools to process PBM files ignore (and don't read) any data after the first image.</p>
 <h2>SEE ALSO</h2>
<p><b>libnetpbm</b>(1), <b>pnm</b>(1), <b>pgm</b>(1), <b>ppm</b>(1), <b>pam</b>(1), <b>programs that process PBM</b>(1)</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbm.html</b></dd>
</dl>
