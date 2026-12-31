---

title: "tiff2ps(1)"
name: "tiff2ps"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff2ps/"
description: "tiff2ps – convert TIFF image to PostScript™"
---

<p>tiff2ps – convert TIFF image to PostScript™</p> <h2>SYNOPSIS</h2>
<pre><code>tiff2ps [ options ] input.tif …</code></pre><h2>DESCRIPTION</h2>
<p><b>tiff2ps</b> reads TIFF images and writes PostScript™ or Encapsulated PostScript™ (EPS) on the standard output. By default <b>tiff2ps</b> writes Encapsulated PostScript™ for the first image in the specified TIFF image file.</p>
<p>By default, <b>tiff2ps</b> will generate PostScript™ that fills a printed area specified by the TIFF tags in the input file. If the file does not contain <b>XResolution</b> or <b>YResolution</b> tags, then the printed area is set according to the image dimensions. The <b>-w</b> and <b>-h</b> options (see below) can be used to set the dimensions of the printed area in inches; overriding any relevant TIFF tags.</p>
<p>The PostScript™ generated for RGB, palette, and CMYK images uses the <b>colorimage</b> operator. The PostScript™ generated for greyscale and bilevel images uses the <b>image</b> operator. When the <b>colorimage</b> operator is used, PostScript™ code to emulate this operator on older PostScript™ printers is also generated. Note that this emulation code can be very slow.</p>
<p>Color images with associated alpha data are composited over a white background.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-1</b></dt> 
<dd>Generate PostScript™ Level 1 (the default).</dd>
</dl><dl> 
<dt><b>-2</b></dt> 
<dd>Generate PostScript™ Level 2.</dd>
</dl><dl> 
<dt><b>-3</b></dt> 
<dd>Generate PostScript™ Level 3. It basically allows one to use the <b>`/flateDecode</b> filter for ZIP compressed TIFF images.</dd>
</dl><dl> 
<dt><b>-8</b></dt> 
<dd>Disable use of ASCII85 encoding with PostScript™ Level 2/3.</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>Generate output for all IFDs (pages) in the input file.</dd>
</dl><dl> 
<dt><b>-b margin</b></dt> 
<dd>Specify the bottom margin for the output (in inches). This does not affect the height of the printed image.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>Center the image in the output. This option only shows an effect if both the <b>-w</b> and the <b>-h</b> option are given.</dd>
</dl><dl> 
<dt><b>-C name</b></dt> 
<dd>Specify the document creator name.</dd>
</dl><dl> 
<dt><b>-d dir</b></dt> 
<dd>Set the initial TIFF directory to the specified directory number. (NB: Directories are numbered starting at zero.) This option is useful for selecting individual pages in a multi-page (e.g. facsimile) file.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Enable duplex printing (two pages per sheet of paper).</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>Force the generation of Encapsulated PostScript™ (implies <b>-z</b>).</dd>
</dl><dl> 
<dt><b>-h size</b></dt> 
<dd>Specify the vertical size of the printed area (in inches).</dd>
</dl><dl> 
<dt><b>-H</b></dt> 
<dd>Specify the maximum height of image (in inches). Images with larger sizes will be split in several pages. Option <b>-L</b> may be used for specifying size of split images overlapping.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>Enable/disable pixel interpolation. This option requires a single numeric value: zero to disable pixel interpolation and non-zero to enable. The default is enabled.</dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>Specify the size of overlapping for split images (in inches). Used in conjunction with <b>-H</b> and <b>-W</b> options.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Specify the left margin for the output (in inches). This does not affect the width of the printed image.</dd>
</dl><dl> 
<dt><b>-M size</b></dt> 
<dd>Set maximum memory allocation size (in MiB). The default is 256MiB. Set to 0 to disable the limit.</dd>
</dl><dl> 
<dt><b>-m</b></dt> 
<dd>Where possible render using the <b>imagemask</b> PostScript™ operator instead of the <b>image</b> operator. When this option is specified <b>tiff2ps</b> will use <b>imagemask</b> for rendering 1 bit deep images. If this option is not specified or if the image depth is greater than 1 then the <b>image</b> operator is used.</dd>
</dl><dl> 
<dt><b>-o ifdoffset</b></dt> 
<dd>Set the initial TIFF directory to the IFD at the specified file offset. This option is useful for selecting thumbnail images and the like which are hidden using the <b>SubIFD</b> tag.</dd>
</dl><dl> 
<dt><b>-O</b></dt> 
<dd>Write PostScript™ to specified file instead of standard output.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Force the generation of (non-Encapsulated) PostScript™.</dd>
</dl><dl> 
<dt><b>-P L|P</b></dt> 
<dd>Set optional PageOrientation DSC comment to Landscape or Portrait.</dd>
</dl><dl> 
<dt><b>-r 90|180|270|auto</b></dt> 
<dd>Rotate image by 90, 180, 270 degrees or auto. Auto picks the best fit for the image on the specified paper size (eg portrait or landscape) if <b>-h</b> or <b>-w</b> is specified. Rotation is in degrees counterclockwise. Auto rotates 90 degrees ccw to produce landscape.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Generate output for a single IFD (page) in the input file.</dd>
</dl><dl> 
<dt><b>-t title</b></dt> 
<dd>Specify the document title string.</dd>
</dl><dl> 
<dt><b>-T</b></dt> 
<dd>Print pages for top edge binding.</dd>
</dl><dl> 
<dt><b>-w size</b></dt> 
<dd>Specify the horizontal size of the printed area (in inches).</dd>
</dl><dl> 
<dt><b>-W size</b></dt> 
<dd>Specify the maximum width of image (in inches). Images with larger sizes will be split in several pages. Options <b>-L</b> and <b>-W</b> are mutually exclusive.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>Override resolution units specified in the TIFF as centimeters.</dd>
</dl><dl> 
<dt><b>-y</b></dt> 
<dd>Override resolution units specified in the TIFF as inches.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>When generating PostScript™ Level 2, data is scaled so that it does not image into the <b>deadzone</b> on a page (the outer margin that the printing device is unable to mark). This option suppresses this behavior. When PostScript™ Level 1 is generated, data is imaged to the entire printed page and this option has no affect.</dd>
</dl><h2>EXAMPLES</h2>
<p>The following generates PostScript™ Level 2 for all pages of a facsimile:</p> 
<pre>tiff2ps \-a2 fax.tif | lpr
</pre>
<p>Note also that if you have version 2.6.1 or newer of Ghostscript then you can efficiently preview facsimile generated with the above command.</p>
<p>To generate Encapsulated PostScript™ for a the image at directory 2 of an image use:</p> 
<pre>tiff2ps \-d 1 foo.tif
</pre>
<p>(Notice that directories are numbered starting at zero.)</p>
<p>If you have a long image, it may be split in several pages:</p> 
<pre>tiff2ps \-h11 \-w8.5 \-H14 \-L.5 foo.tif &gt; foo.ps
</pre>
<p>The page size is set to 8.5x11 by <b>-w</b> and <b>-h</b> options. We will accept a small amount of vertical compression, so <b>-H</b> set to 14. Any pages between 11 and 14 inches will be fit onto one page. Pages longer than 14 inches are cut off at 11 and continued on the next page. The <b>-L.5</b> option says to repeat a half inch on the next page (to improve readability).</p> <h2>BUGS</h2>
<p>Because PostScript™ does not support the notion of a colormap, 8-bit palette images produce 24-bit PostScript™ images. This conversion results in output that is six times bigger than the original image and which takes a long time to send to a printer over a serial line. Matters are even worse for 4-, 2-, and 1-bit palette images.</p>
<p>Does not handle tiled images when generating PostScript™ Level I output.</p> <h2>SEE ALSO</h2>
<p>pal2rgb (1), tiffinfo (1), tiffcp (1), tiffgt (1), tiffmedian (1), tiff2bw (1), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
