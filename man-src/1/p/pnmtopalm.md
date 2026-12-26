---

title: "pnmtopalm(1)"
name: "pnmtopalm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pnmtopalm/"
description: "pnmtopalm – convert a PNM image to a Palm Bitmap"
---

<p>pnmtopalm – convert a PNM image to a Palm Bitmap</p>
 <h2>SYNOPSIS</h2>
<p>pnmtopalm</p><p>[-verbose]</p><p>[-depth=N]</p><p>[-maxdepth=N]</p><p>[-colormap]</p><p>[-transparent=colorspec]</p><p>[-density=N]</p><p>[-offset]</p><p>[-withdummy] [-scanline_compression | -rle_compression | -packbits_compression]</p><p>[pnmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pnmtopalm</b> reads a PNM image as input, from Standard Input or <i>pnmfile</i> and produces a Palm Bitmap as output.</p>
<p>Palm Bitmap files are either grayscale files with 1, 2, or 4 bits per pixel, or mapped color files with 8 bit per pixel, or a direct color file with 16 bits per pixel, and <b>pnmtopalm</b> chooses this color depth based on the maxval and number of colors in the input, unless you specify a depth (bits per pixel) with <b>-depth</b>. You can also specify a maximum depth with <b>-maxdepth</b> to partially constrain <b>pnmtopalm</b>'s choice. Input files must have an appropriate number and set of colors for the selected output constraints.</p>
<p>This often means that you should run the PNM image through <b>pnmquant</b> or <b>pnmremap</b> before you pass it to <b>pnmtopalm</b>. Netpbm comes with several colormap files you can use with <b>pnmremap</b> for this purpose. They are <i>palmgray2.map</i> (4 shades of gray for a depth of 2), <i>palmgray4.map</i> (16 shades of gray for a depth of 4), and <i>palmcolor8.map</i> (232 colors in default Palm colormap). In a standard Netpbm installation, these are in the Netpbm data directory, and you can find the Netpbm data directory with a <b>netpbm-config</b> <b>--datadir</b> shell command.</p>
<p>Example:</p>

<pre>  pnmremap myimage.ppm \
           -mapfile=$(netpbm-config --datadir)/palmgray2.map \
  | pnmtopalm -depth=2 &gt;myimage.palm
</pre>
<p>Compressed Palm Bitmap files, at least the ones <b>pnmtopalm</b> knows how to create, cannot have more than 8 bits per pixel. <b>pnmtopalm</b> defaults to 8 bits per pixel if you specify a compressed output. You can specify the number of bits per pixel explicitly with <b>-depth</b>. <b>-maxdepth</b> has the same effect as <b>-depth</b>. If you specify more than 8 bits per pixel with either of these, <b>pnmtopalm</b> fails.</p>
 <h3>Palm Bitmap Version</h3>
<p><b>pnmtopalm</b> generates a Version 0, 1, 2, or 3 Palm Bitmap. It generates the oldest (lowest) version it can for the given image and the options you specify.</p>

<ul> <li>If you specify a density (<b>-density</b> option) higher than &quot;low,&quot; the version is at least 3.  </li> <li>If you specify transparency (<b>-transparent</b> option) or any compression, the version is at least 2.  </li> <li>If you specify a custom colormap (<b>-colormap</b> option), the version is at least 1.  </li> <li>If the image has more than one bit per pixel, the version is at least 1. The image has more than one bit per pixel if you specify it with <b>-depth</b> or if you let it default and the image has more than two colors (or shades of gray).   </li>
</ul>
<p>All releases of Palm OS can read a Version 0 bitmap. Palm OS 3.0 and later can read a Version 1 bitmap. Palm OS 3.5 and later can read a Version 2 bitmap. To read a Version 3 bitmap, you need Palm OS Garnet or a handheld running the High Density Display Feature Set.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pnmtopalm</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-verbose</b></dt> 
<dd>Display the format of the output file.  </dd> 
<dt><b>-depth=</b><i>N</i></dt> 
<dd>Produce a file of depth <i>N</i>, where <i>N</i> must be either 1, 2, 4, 8, or 16. Because the default Palm 8-bit colormap is not grayscale, if the input is a grayscale or monochrome image, the output will never be more than 4 bits deep, regardless of the specified depth. Note that 8-bit color works only in PalmOS 3.5 (and higher), and 16-bit direct color works only in PalmOS 4.0 (and higher). However, the 16-bit direct color format is also compatible with the various PalmOS 3.x versions used in the Handspring Visor, so these images may also work in that device.  </dd> 
<dt><b>-maxdepth=</b><i>N</i></dt> 
<dd>Produce a file of minimal depth, but in any case less than <i>N</i> bits wide. If you specify 16-bit, the output will always be 16-bit direct color.  </dd> 
<dt><b>-offset</b></dt> 
<dd>Set the <b>nextDepthOffset</b> field in the palm file header to indicate the end of the file (and pad the end of the file to 4 bytes, since <b>nextDepthOffset</b> can point only to 4 byte boundaries). <p>A palm image file can contain multiple renditions of the same image, with different color depths, so a viewer can choose one appropriate for the display. The <b>nextDepthOffset</b> field tells where in the stream the next rendition begins.</p> <p><b>pnmtopalm</b> creates a file that contains only one image, but you can separately concatenate multiple one-image files to create a multi-image file. If you do that, you'll need to use <b>-offset</b> so that the resulting concatenation is a correct stream.</p> <p>By default (if you don't specify <b>-offset</b>), <b>pnmtopalm</b> generates a <b>nextDepthOffset</b> field that says there is no following image (and does not add any padding after the image).</p> <p>Version 3 Palm Bitmaps actually have a <b>nextBitmapOffset</b> field instead of the <b>nextDepthOffset</b>. The foregoing applies to whichever is relevant.</p> <p>The <b>-offset</b> option was new in Netpbm 10.26 (January 2005). Before that, <b>pnmtopalm</b> always set the <b>nextDepthOffset</b> field to &quot;none.&quot;</p> <p>Before Netpbm 10.27 (March 2005), you cannot use <b>-offset</b> if you create a compressed raster (because <b>pnmtopalm</b> isn't smart enough to be able to know the size of the image at the time it writes the header). You also cannot use it with 16 bit color depth or with the <b>-colormap</b> option, for much the same reason.</p>  </dd> 
<dt><b>-withdummy</b></dt> 
<dd>This option tells <b>pnmtopalm</b> to put in the stream, after the image, a dummy image header to introduce subsequent high density images. <p>This dummy image header is a special sequence specified in Palm Bitmap specifications. It looks to an older Palm Bitmap interpreter like an invalid image header, so such an interpreter will stop reading the stream there. But a new Palm Bitmap interpreter recognizes it for what it is (just something to choke an old interpreter) and skips over it. Presumably, you will add to the stream after this high density images which would confuse an older interpreter.</p> <p>If you specify <b>-withdummy</b>, you must also specify <b>-offset</b>, since it doesn't make any sense otherwise.</p> <p><b>-withdummy</b> was new in Netpbm 10.27 (March 2005).</p>  </dd> 
<dt><b>-colormap</b></dt> 
<dd>Build a custom colormap and include it in the output file. This is not recommended by Palm, for efficiency reasons. Otherwise, <b>pnmtopalm</b> uses the default Palm colormap for color output.  </dd> 
<dt><b>-transparent=</b><i>colorspec</i></dt> 
<dd>Marks <i>one</i> particular color as fully transparent. <p><i>colorspec</i> is as described for the argument of the <b>pnm_parsecolor()</b> library routine .</p> <p>Transparency works only on Palm OS 3.5 and higher.</p>  </dd> 
<dt><b>-scanline_compression</b></dt> 
<dd>Specifies that the output Palm bitmap will use the Palm scanline compression scheme. Scanline compression works only in Palm OS 2.0 and higher.  </dd> 
<dt><b>-rle_compression</b></dt> 
<dd>Specifies that the output Palm bitmap will use the Palm RLE compression scheme. RLE compression works only with Palm OS 3.5 and higher.  </dd> 
<dt><b>-packbits_compression</b></dt> 
<dd>Specifies that the output Palm bitmap will use the Palm packbits compression scheme. Packbits compression works only with Palm OS 4.0 and higher. <p>This option was new in Netpbm 10.27 (March 2005).</p>  </dd> 
<dt><b>-density</b>=<i>N</i></dt> 
<dd>This specifies the Palm Bitmap density. The density is a number that is proportional to the resolution the image should have when displayed. The proportionality factor is up to whatever is doing the displaying, but it's helpful to think of these numbers as being pixels per inch. The allowable values are:   </dd>
</dl>
<ul> <li>72</li> <li>108</li> <li>144</li> <li>216</li> <li>288  <p>This option was new in Netpbm 10.27 (March 2005). Earlier Netpbm could not generate Version 3 Palm Bitmaps, so there was no such thing as density.</p>    </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-palmtopnm/">palmtopnm</a></b>(1), <b><a href="/docs/linux/man/1-pdbimgtopam/">pdbimgtopam</a></b>(1), <b><a href="/docs/linux/man/1-pnmquant/">pnmquant</a></b>(1), <b><a href="/docs/linux/man/1-pnmremap/">pnmremap</a></b>(1), <b>pnm</b>(1)</p>
 <h2>NOTES</h2>
<p>Palm Bitmaps may contains multiple renditions of the same bitmap, in different depths. To construct an N-multiple-rendition Palm Bitmap with <b>pnmtopalm</b>, first construct renditions 1 through N-1 using the <b>-offset</b> option, then construct the Nth image without the <b>-offset</b> option. Then concatenate the individual renditions together in a single file using <b>cat</b>.</p>
<p>If you will include both high density and low density renditions, put the high density images last and when you create the last of the low density images, use the <b>-withdummy</b> option.</p>
<p>If you specify the Palm packbits compression scheme for a 16-bit direct color bitmap, this program generates an invalid bitmap.</p>

 <h2>AUTHORS</h2>
<p>This program was originally written as ppmtoTbmp.c, by Ian Goldberg and George Caswell. It was completely re-written by Bill Janssen to add color, compression, and transparency function. Copyright 1995-2001 by Ian Goldberg, George Caswell, and Bill Janssen.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pnmtopalm.html</b></dd>
</dl>
