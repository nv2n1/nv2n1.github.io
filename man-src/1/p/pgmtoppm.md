---

title: "pgmtoppm(1)"
name: "pgmtoppm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgmtoppm/"
description: "pgmtoppm – colorize a PGM (grayscale) image into a PPM (color) image"
---

<p>pgmtoppm – colorize a PGM (grayscale) image into a PPM (color) image</p>
 <h2>SYNOPSIS</h2>
<p>pgmtoppm [-black=colorspec1] [-white=colorspec2] [pgmfile] pgmtoppm -map=filename [pgmfile] pgmtoppm colorspec [pgmfile] pgmtoppm colorspec1-colorspec2 [pgmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p>If all you want to do is convert PGM to PPM, keeping the same gray pixels, <br/> you may not need to. All Netpbm programs that expect PPM input also <br/> recognize PGM. And if you must have a PPM file, use <b>ppmtoppm</b> <br/> instead. It is more efficient and easier to use.</p>
<p><b>pgmtoppm</b> reads a PGM as input and produces a PPM file as output with a specific color assigned to each gray value in the input.</p>
<p>You can specify the color in the output to which black in the input maps, <br/> and the color to which white maps. All the gray values in between map <br/> linearly (across a three dimensional space) to colors between the black and <br/> white colors you specify.</p>
<p>Use the <b>-black</b> and <b>-white</b> options for this. For historical <br/> reasons, you can alternatively use a non-option argument to specify the <br/> colors. If you do that, <b>pgmtoppm</b> interprets the color argument <br/> like this: if the argument takes the form <i>black</i>-<i>white</i>, <br/> it has the effect of <b>-black=</b><i>black</i> <b>-white=</b><i>white</i> <br/> If instead there is no hyphen in the color argument, it has the effect of <br/> <b>-white=</b><i>color_argument</i>.</p>
<p>Because of the historical syntax, it is not possible to let both <br/> <b>-black</b> and <b>-white</b> default (but you shouldn't want to -- <br/> see below for advice on making such a null conversion).</p>

<p>You can alternatively specify an entire colormap with the <b>-map</b> option.</p>

<p>A more direct way to specify a particular color to replace each particular gray level is to use <b>pamlookup</b>. You make an index file that explicitly associates a color with each possible gray level.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pgmtoppm</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-black=</b><i>colorspec</i></dt> 
<dd>The program maps black pixels in the input to this color in the output. The default is black. <p>Specify the color (<i>color</i>) as described for the <a href="libnetpbm_image.html#colorname">argument of the <b>pnm_parsecolor()</b> library routine</a> .</p> <p>You cannot specify this together with <b>-map</b>.</p> <p>This option was new in Netpbm 10.97 (December 2021). Before that, <br/> use the color argument.</p>  </dd> 
<dt><b>-white=</b><i>colorspec</i></dt> 
<dd>The program maps white pixels in the input to this color in the output. The default is white. <p>Specify the color (<i>color</i>) as described for the <a href="libnetpbm_image.html#colorname">argument of the <b>pnm_parsecolor()</b> library routine</a> .</p> <p>You cannot specify this together with <b>-map</b>.</p> <p>This option was new in Netpbm 10.97 (December 2021). Before that, <br/> use the color argument.</p>  </dd> 
<dt><b>-map=</b><i>filename</i></dt> 
<dd>This option specifies a complete mapping of gray values in the input to <br/> color values in the output. The map file (named <i>filename</i>) is just <br/> a <b>ppm</b> file; it can be any shape, all that matters is the colors in <br/> it and their order. In this case, black gets mapped into the first color <br/> in the map file, and white gets mapped to the last and gray values in <br/> between are mapped linearly onto the sequence of colors in between. The <br/> maxval of the output image is the maxval of the map image.     </dd>
</dl> <h2>NOTE - MAXVAL</h2>
<p>When you don't use <b>-map</b>, the &quot;maxval,&quot; or depth, of the output image is the same as that of the input image. The maxval affects the color resolution, which may cause quantization errors you don't anticipate in your output. For example, you have a simple black and white image as a PGM with maxval 1. Run this image through <b>pgmtoppm 0f/00/00</b> to try to make the image black and faint red. Because the output image will also have maxval 1, there is no such thing as faint red. It has to be either full-on red or black. <b>pgmtoppm</b> rounds the color 0f/00/00 down to black, and you get an output image that is nothing but black.</p>
<p>The fix is easy: Pass the input through <b>pamdepth</b> on the way into <b>pgmtoppm</b> to increase its depth to something that would give you the resolution you need to get your desired color. In this case, <b>pamdepth 16</b> would do it. Or spare yourself the unnecessary thinking and just say <b>pamdepth 255</b>.</p>
<p>PBM input is a special case. While you might think this would be equivalent to a PGM with maxval 1 since only two gray levels are necessary to represent a PBM image, <b>pgmtoppm</b>, like all Netpbm programs, in fact treats it as a maxval of 255.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppmtoppm/">ppmtoppm</a></b>(1), <b><a href="/docs/linux/man/1-pamdepth/">pamdepth</a></b>(1), <b><a href="/docs/linux/man/1-rgb3toppm/">rgb3toppm</a></b>(1), <b><a href="/docs/linux/man/1-ppmtopgm/">ppmtopgm</a></b>(1), <b><a href="/docs/linux/man/1-ppmtorgb3/">ppmtorgb3</a></b>(1), <b>ppm</b>(1), <b>pgm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1991 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pgmtoppm.html</b></dd>
</dl>
