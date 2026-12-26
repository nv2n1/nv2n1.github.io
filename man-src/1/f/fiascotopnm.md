---

title: "fiascotopnm(1)"
name: "fiascotopnm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiascotopnm/"
description: "fiascotopnm – Convert compressed FIASCO image to PGM, or PPM"
---

<p>fiascotopnm – Convert compressed FIASCO image to PGM, or PPM</p>
 <h2>SYNOPSIS</h2>
<p>fiascotopnm [option]... [filename]...</p><p>All option names may be abbreviated; for example, --output may be written --outp or --ou. For all options an one letter short option is provided. Mandatory or optional arguments to long options are mandatory or optional for short options, too. Both short and long options are case sensitive.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>fiascotopnm</b> decompresses the named FIASCO files, or the Standard Input if no file is named, and writes the images as PGM, or PPM files, depending on whether the FIASCO image is black and white or color.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>fiascotopnm</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-o</b>[<i>name</i>], <b>--output=</b>[<i>name</i>]</dt> 
<dd>Write decompressed image to the file <i>name</i>.ppm (if PPM) or <i>name</i>.pgm (if PGM). If <i>name</i> is <b>-</b>, then produce the image file on the standard output. The optional argument <i>name</i> can be omitted, then the input filename is used as basename with the suffix .ppm or .pgm. In case of video streams, the frames are stored in the files <i>name</i>.<b>N</b>.ppm where <b>N</b> is the frame number (of the form 00..0 - 99..9); output on the standard output is not possible with video streams. <p> <br/> If <i>name</i> is a relative path and the environment variable <b>FIASCO_IMAGES</b> is a (colon-separated) list of directories, then the output file(s) are written to the first (writable) directory of this list. Otherwise, the current directory is used to store the output file(s).</p>  </dd> 
<dt><b>-z</b>, <b>--fast</b></dt> 
<dd>Decompress images in the 4:2:0 format; i.e., each chroma channel is decompressed to an image of halved width and height. Use this option on slow machines when the desired frame rate is not achieved; the output quality is only slightly decreased.  </dd> 
<dt><b>-d</b>, <b>--double</b></dt> 
<dd>Double the size of the X11 window both in width and height; no pixel interpolation is used, each pixel is just replaced by four identical pixels.  </dd> 
<dt><b>-p</b>, <b>--panel</b></dt> 
<dd>Show a panel with play, stop, pause, record and exit buttons to control the display of videos. When pressing the record button, all frames are decompressed and stored in memory. The other buttons work in the usual way.  </dd> 
<dt><b>-m</b> <i>N</i>, <b>--magnify=</b><i>N</i></dt> 
<dd>Set magnification of the decompressed image. Positive values enlarge and negative values reduce the image width and height by a factor of 2^|<i>N</i>|.  </dd> 
<dt><b>-s</b> <i>N</i>, <b>--smoothing=</b><i>N</i></dt> 
<dd>Smooth decompressed image(s) along the partitioning borders by the given amount <i>N</i>. <i>N</i> is 1 (minimum) to 100 (maximum); default is 70. When <i>N</i>=0, then the smoothing amount specified in the FIASCO file is used (defined by the FIASCO coder).  </dd> 
<dt><b>-F</b> <i>N</i>, <b>--fps=</b><i>N</i></dt> 
<dd>Set number of frames per second to <i>N</i>. When using this option, the frame rate specified in the FIASCO file is overridden.  </dd> 
<dt><b>--verbose=</b><i>N</i></dt> 
<dd>Set verbose of <b>fiascotopnm</b> to <i>N</i>.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print <b>fiascotopnm</b> version number, then exit.  </dd> 
<dt><b>-f</b> <i>name</i>, <b>--config=</b><i>name</i></dt> 
<dd>Load parameter file <i>name</i> to initialize the options of <b>fiascotopnm</b>. See file <b>system.fiascorc</b> for an example of the syntax. Options of <b>fiascotopnm </b> are set by any of the following methods (in the specified order):   </dd>
</dl>
<ul> <li>Global resource file <b>/etc/system.fiascorc</b>  </li> <li>$HOME<b>/.fiascorc</b>  </li> <li>command line  </li> <li>--config=<i>name</i>   </li>
</ul>
<dl> 
<dt><b>-h</b>, <b>--info</b></dt> 
<dd>Print brief help, then exit.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Print detailed help, then exit.     </dd>
</dl> <h2>EXAMPLES</h2>
<pre>fiascotopnm foo.wfa &gt;foo.ppm
</pre>
<p>Decompress the FIASCO file &quot;foo.wfa&quot; and store it as &quot;foo.ppm&quot;.</p>

<pre>fiascotopnm -o foo1.wfa foo2.wfa
</pre>
<p>Decompress the FIASCO files &quot;foo1.wfa&quot; and &quot;foo2.wfa&quot; and write the frames to the image files &quot;foo1.wfa.ppm&quot; and &quot;foo2.wfa.ppm&quot;.</p>

<pre>fiascotopnm -oimage foo1.wfa
</pre>
<p>Decompress the FIASCO file &quot;foo1.wfa&quot; and write all 15 frames to the image files &quot;image.00.ppm&quot;, ... , &quot;image.14.ppm&quot;.</p>

<pre>fiascotopnm --fast --magnify=-1 --double video.wfa &gt;stream.ppm
</pre>
<p>Decompress the FIASCO file &quot;video.wfa&quot;. The decompression speed is as fast as possible: the image is decompressed (in 4:2:0 format) at a quarter of its original size; then the image is enlarged again by pixel doubling.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/system.fiascorc</b></dt> 
<dd>The systemwide initialization file.  </dd> 
<dt>$HOME<b>/.fiascorc</b></dt> 
<dd>The personal initialization file.    </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FIASCO_IMAGES</b></dt> 
<dd>Save path for image files. Default is &quot;./&quot;.  </dd> 
<dt><b>FIASCO_DATA</b></dt> 
<dd>Search path for FIASCO files. Default is &quot;./&quot;.     </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmtofiasco/">pnmtofiasco</a></b>(1), <b>pnm</b>(1)</p>
<p>Ullrich Hafner, Juergen Albert, Stefan Frank, and Michael Unger. <b>Weighted Finite Automata for Video Compression</b>, IEEE Journal on Selected Areas In Communications, January 1998 Ullrich Hafner. <b>Low Bit-Rate Image and Video Coding with Weighted</b> <b>Finite Automata</b>, Ph.D. thesis, Mensch &amp; Buch Verlag, ISBN 3-89820-002-7, October 1999.</p>
 <h2>AUTHOR</h2>
<p>Ullrich Hafner &lt;<i>hafner@bigfoot.de</i>&gt;</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/fiascotopnm.html</b></dd>
</dl>
