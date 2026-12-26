---

title: "pbmtoescp2(1)"
name: "pbmtoescp2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmtoescp2/"
description: "pbmtoescp2 – convert a PBM image to a ESC/P2 printer file"
---

<p>pbmtoescp2 – convert a PBM image to a ESC/P2 printer file</p>
 <h2>SYNOPSIS</h2>
<p>pbmtoescp2</p><p>[-compress=compressionmode] [-resolution={180|360|720}] [-stripeheight=n] [-formfeed] [-raw] [pbmfile]</p><p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or equals signs between an option name and its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pbmtoescp2</b> reads a PBM image as input. It produces an ESC/P2 raster graphic printer control stream as output.</p>
<p> <br/> This program creates an output that is printable on Epson printers that understand the ESC/P2 printer control language (e.g. the Stylus models). For older Epson 9-pin dot matrix printers, which use the ESC/P protocol, see <b>pbmtoepson</b>.</p>
<p>The printed output has one pixel for each pixel of the input image, except that it is padded up to the stripe size (see <b>-stripeheight</b> option) vertically and to a multiple of 8 columns horizontally. Before Netpbm 10.72 (September 2015), the output is instead truncated to those boundaries.</p>
<p>Input is read from file <i>pbmfile</i> if specified, otherwise from stdin. Output is written to stdout.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pbmtoescp2</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-compress=</b><i>compressionmode</i></dt> 
<dd>This determines the compression mode that <b>pbmtoescp2</b> uses in its output. Valid values for <i>compressionmode</i> are <b>0</b> and <b>1</b>. <b>-compress=0</b> results in a printer control stream with uncompressed raster graphic data. <b>-compress=1</b> results in a printer control stream with RLE compressed raster graphic data (RLE means Run Length Encoding). The default is <b>-compress=1</b>.   </dd> 
<dt><b>-resolution=</b><i>dpi</i></dt> 
<dd>This determines the horizontal and the vertical print resolution set in the printer control stream. Another way of looking at it is a declaration of what the resolution of the input image is (PBM images don't have inherent resolution). Valid values for <i>dpi</i> are <b>180</b>, <b>360</b>, and <b>720</b>. See hints for more information on this. <p>The default is <b>-resolution=360</b>.</p> <p>Before Netpbm 10.72 (September 2015), <b>720</b> is not valid.</p>    </dd> 
<dt><b>-stripeheight=</b><i>n</i></dt> 
<dd>This option controls the height in lines of the stripes in the output. <p>The valid stripe heights in the printer language are 1, 8, and 24, but it is capable of expressing any height up to 255 and <b>pbmtoescp2</b> accepts any value in the range 1-255. It issues a warning, though, if you choose something other than 1, 8, or 24.</p> <p>The default is 24.</p> <p>This option was new in Netpbm 10.72 (September 2015). Before that, the stripe size is always 24.</p>  </dd> 
<dt><b>-formfeed</b></dt> 
<dd>This option causes <b>pbmtoescp2</b> to place a formfeed command at the end of the output. <p>This option was new in Netpbm 10.72 (September 2015).</p>   </dd> 
<dt><b>-raw</b></dt> 
<dd>This option causes <b>pbmtoescp2</b> to generate only the data blocks. It does not generate printer commands to set up the output (for example, setting the line spacing). <p>You can use this to insert graphics into a larger printer command stream.</p> <p>This option was new in Netpbm 10.72 (September 2015).</p>    </dd>
</dl> <h2>HINTS</h2>
<p>RLE compresses very well bitmaps of line drawings, preferably horizontal oriented contents like texts, sheets of music, etc. However, bitmaps derived from photographs are not ideal for RLE. In extreme cases, when no byte repetitions occur in the input, the result will be even slightly bigger than the input. To avoid this, use compression mode 0 to switch off RLE.</p>
<p>Each pixel in the input PBM image becomes one dot in the printed output. Therefore, you must make sure the width and height of the input are appropriate for the print resolution you choose and the print area you want. E.g. if you print at 180 dpi and want the image to print as 8 inches by 10, you must supply a PBM that is 1440 pixels wide by 1800 pixels high. You can adjust the size of the input with <b>pamscale</b>, <b>pamstretch</b>, <b>pbmreduce</b>, or <b>pamenlarge</b>.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-escp2topbm/">escp2topbm</a></b>(1), <b><a href="/docs/linux/man/1-pbmtoepson/">pbmtoepson</a></b>(1), <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1), <b><a href="/docs/linux/man/1-pamstretch/">pamstretch</a></b>(1), <b><a href="/docs/linux/man/1-pbmreduce/">pbmreduce</a></b>(1), <b><a href="/docs/linux/man/1-pamenlarge/">pamenlarge</a></b>(1), <b>pbm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2003 by Ulrich Walcher (<i>u.walcher@gmx.de</i>).</p>
 <h2>HISTORY</h2>
<p><b>pbmtoescp2</b> was added to Netpbm in Release 10.18 (August 2003); it was created around the same time.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbmtoescp2.html</b></dd>
</dl>
