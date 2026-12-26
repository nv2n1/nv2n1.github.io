---

title: "pamtotiff(1)"
name: "pamtotiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamtotiff/"
description: "pamtotiff – convert a Netpbm image to a TIFF file"
---

<p>pamtotiff – convert a Netpbm image to a TIFF file</p>
 <h2>SYNOPSIS</h2>
<p>pamtotiff</p><p>[-none | -packbits | -lzw | -g3 | -g4 | -flate | -adobeflate]</p><p>[-2d]</p><p>[-fill]</p><p>[-predictor=n]</p><p>[-msb2lsb|-lsb2msb]</p><p>[-rowsperstrip=n]</p><p>[-minisblack|-miniswhite|mb|mw]</p><p>[-truecolor]</p><p>[-color]</p><p>[-indexbits=bitwidthlist] [-xresolution=xres]</p><p>[-yresolution=yres] [-resolutionunit={inch | centimeter | none | in | cm | no}]</p><p>[-append]</p><p>[-tag=taglist]</p><p>[pamfile]</p><p>You can use the minimum unique abbreviation of the options. You can use two hyphens instead of one. You can separate an option name from its value with white space instead of an equals sign.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamtotiff</b> reads a PNM or PAM image as input and produces a TIFF file as output.</p>
<p>Actually, it handles multi-image Netpbm streams, producing multi-image TIFF streams (i.e. a TIFF stream with multiple &quot;directories&quot;). But before Netpbm 10.27 (March 2005), it ignored all but the first Netpbm image in the input stream.</p>
 <h3>The Output File</h3>
<p>By default, the output goes to Standard Output. Alternatively, you can specify an output file with the <b>-output</b> option and <b>pamtotiff</b> will write its output directly to that file.</p>
<p>Because of the way the TIFF library (which <b>pamtotiff</b> uses) works, when the program writes to Standard Output, it generates the entire TIFF image in a temporary file and then copies it to Standard Output; you may see negative performance effects of this.</p>
<p>The <b>-output</b> method avoids the performance effects of the copy through the temporary file, but there are restrictions on the output file: it must be seekable and it must be readable. The program fails if it is not. With Standard Output, neither of those restrictions applies.</p>
<p>With <b>-output</b>, if the file already exists and has data in it, <b>pamtotiff</b> appends the image to the existing TIFF file. (A TIFF file may contain multiple images).</p>
<p>By default, <b>pamtotiff</b> creates the file named by <b>-output</b> if it does not already exist. But if you also specify <b>-append</b>, the program fails if the file named by <b>-output</b> does not already exist.</p>
<p>Before Netpbm 10.67 (June 2014), there is no <b>-output</b> option and Standard Output must be seekable. So pipes are out.</p>
<p>Before Netpbm 10.67 (June 2014), you could append to Standard Output. See below. The current program does not have the ability; you must use <b>-output</b> to append to an existing TIFF file.</p>
<p>The difference above means current <b>pamtotiff</b> is actually not backward compatible, which is a rare thing for Netpbm. But it's a good thing because the previous function was very strange and probably hardly ever exploited.</p>

<p><b>Old Versions</b></p>
<p>As alluded to above, <b>pamtotiff</b> does output very differently in releases before 10.67. The following describes the old function, which is unusual both for Netpbm and for Unix programs in general.</p>

<ul> <li>The output file must be seekable. <b>pamtotiff</b> does not write it sequentially. Therefore, you can't use a pipe; you can't pipe the output of <b>pamtotiff</b> to some other program. But any regular file should work.  </li> <li>If the output file descriptor is readable, you must either specify <b>-append</b> so as to add to the existing file, or make sure the file is empty. Otherwise, <b>pamtotiff</b> will fail with an unhelpful message telling you that a TIFF library function failed to open the TIFF output stream.  </li> <li>If you are converting multiple images (your input stream contains multiple images), the output file must be both readable and writable.   </li>
</ul>
<p>If you're using a Unix command shell to run <b>pamtotiff</b>, you use facilities of your shell to set up Standard Output. In Bash, for example, you would set up a write-only Standard Output to the file /tmp/myimage.tiff like this:</p>

<pre>    $ pamtotiff myimage.pnm &gt;/tmp/myimage.tiff

</pre>
<p>In Bash, you would set up a read/write Standard Output to the file /tmp/myimage.tiff like this:</p>

<pre>    $ pamtotiff myimage.pnm 1&lt;&gt;/tmp/myimage.tiff

</pre>
 <h3>TIFF Capability</h3>
<p><b>pamtotiff</b> uses the Libtiff.org TIFF library (or whatever equivalent you provide) to generate the TIFF output. Details of the format it produces are therefore controlled by that library.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamtotiff</b> recognizes the following command line options:</p>
 <h3>Compression</h3>
<p>By default, <b>pamtotiff</b> creates a TIFF file with no compression. This is your best bet most of the time. If you want to try another compression scheme or tweak some of the other even more obscure output options, there are a number of options which to play.</p>
<p>Before Netpbm 8.4 (April 2000), the default was to use LZW compression. But then new releases of the TIFF library started omitting the LZW compression capability because of concern about patents on LZW. So since then, the default has been no compression. The LZW patents have now expired and new TIFF libraries do LZW, but the <b>pamtotiff</b> behavior remains the same for compatibility with older TIFF libraries and applications of <b>pamtotiff</b>.</p>
<p>The <b>-none</b>, <b>-packbits</b>, <b>-lzw</b>, <b>-g3</b>, <b>-g4</b>, <b>-flate</b>, and <b>-adobeflate</b> options are used to override the default and set the compression scheme used in creating the output file.</p>
<p>The <b>-predictor</b> option is meaningful only with LZW compression: a predictor value of 2 causes each scanline of the output image to undergo horizontal differencing before it is encoded; a value of 1 forces each scanline to be encoded without differencing. By default, <b>pamtotiff</b> creates a TIFF file with msb-to-lsb fill order. The <b>-msb2lsb</b> and <b>-lsb2msb</b> options are used to override the default and set the fill order used in creating the file.</p>
<p>With some older TIFF libraries, <b>-lzw</b> doesn't work because the TIFF library doesn't do LZW compression. This is because of concerns about Unisys's patent on LZW which was then in force. Actually, with very old TIFF libraries, <b>-lzw</b> works because no distributors of the TIFF library were sensitive yet to the patent issue.</p>
<p><b>-flate</b> chooses &quot;flate&quot; compression, which is the patent-free compression common in the Unix world implemented by the &quot;Z&quot; library. It is what the PNG format uses.</p>
<p><b>Fax Compression</b></p>
<p>If you have bilevel data (e.g. PBM), you can generate a TIFF that uses the same compression scheme specified for use by fax machines. See the <b>Fax Format</b>(1) page for more information on these compression schemes.</p>
<p>These formats all relate to ITU Group 3 and Group 4 fax machine standards.</p>
<p>The <b>-g3</b> option chooses MH or MR compression: MR with the additional option <b>-2d</b>; MH without it. <b>-g4</b> selects MMR. The option names are a little unfortunate and historical, but are consistent with the TIFF specification.</p>
<p>MMR has a better compression ratio than the other two.</p>
<p><b>-fill</b> specifies that for MH or MR compression, each encoded scanline shall be zero-filled to a byte boundary.</p>
<p><b>-2d</b> and <b>-fill</b> are meaningful only with <b>-g3</b>.</p>

 <h3>Fill Order</h3>
<p>The <b>-msb2lsb</b> and <b>lsb2msb</b> options control the fill order.</p>
<p>The fill order is the order in which pixels are packed into a byte in the Tiff raster, in the case that there are multiple pixels per byte. msb-to-lsb means that the leftmost columns go into the most significant bits of the byte in the Tiff image. However, there is considerable confusion about the meaning of fill order. Some believe it means whether 16 bit sample values in the Tiff image are little-endian or big-endian. This is totally erroneous (The endianness of integers in a Tiff image is designated by the image's magic number). However, ImageMagick and older Netpbm both have been known to implement that interpretation. 2001.09.06.</p>
<p>If the image does not have sub-byte pixels, these options have no effect other than to set the value of the FILLORDER tag in the Tiff image (which may be useful for those programs that misinterpret the tag with reference to 16 bit samples).</p>
 <h3>Color Space</h3>
<p><b>-color</b> tells <b>pamtotiff</b> to produce a color, as opposed to grayscale, TIFF image if the input is PPM, even if it contains only shades of gray. Without this option, <b>pamtotiff</b> produces a grayscale TIFF image if the input is PPM and contains only shades of gray, and at most 256 shades. Otherwise, it produces a color TIFF output. For PBM and PGM input, <b>pamtotiff</b> always produces grayscale TIFF output and this option has no effect.</p>
<p>The <b>-color</b> option can prevent <b>pamtotiff</b> from making two passes through the input file, thus improving speed and memory usage. See Multiple Passes .</p>
<p><b>-truecolor</b> tells <b>pamtotiff</b> to produce the 24-bit RGB form of TIFF output if it is producing a color TIFF image. Without this option, <b>pamtotiff</b> produces a colormapped (paletted) TIFF image unless there are more than 256 colors (and in the latter case, issues a warning).</p>
<p>The <b>-truecolor</b> option can prevent <b>pamtotiff</b> from making two passes through the input file, thus improving speed and memory usage. See Multiple Passes .</p>
<p>The <b>-color</b> and <b>-truecolor</b> options did not exist before Netpbm 9.21 (December 2001).</p>
<p>If <b>pamtotiff</b> produces a grayscale TIFF image, this option has no effect.</p>
<p>The <b>-minisblack</b> and <b>-miniswhite</b> options force the output image to have a &quot;minimum is black&quot; or &quot;minimum is white&quot; photometric, respectively. If you don't specify either, <b>pamtotiff</b> uses minimum is black except when using Group 3 or Group 4 compression, in which case <b>pamtotiff</b> follows CCITT fax standards and uses &quot;minimum is white.&quot; This usually results in better compression and is generally preferred for bilevel coding. These photometrics are for grayscale images, so these options are invalid if the image is color (but only if it is truly color; they are valid with, for example, a PPM image that contains only shades of gray).</p>
<p>Before Netpbm 9.11 (February 200)1, <b>pamtotiff</b> always produced &quot;minimum is black,&quot; because of a bug. In either case, <b>pamtotiff</b> sets the photometric interpretation tag in the TIFF output according to which photometric is actually used.</p>
<p>Before Netpbm 10.78 (March 2017), <b>pamtotiff</b> respected <b>-miniswhite</b> and <b>-minisblack</b> even with color images, producing invalid TIFF images that have the indicated photometric but red, green, and blue raster planes.</p>
<p>The <b>-indexbits</b> option is meaningful only for a colormapped (paletted) image. In this kind of image, the raster contains values which are indexes into a table of colors, with the indexes normally taking less space that the color description in the table. <b>pamtotiff</b> can generate indexes of 1, 2, 4, or 8 bits. By default, it will use 8, because many programs that interpret TIFF images can't handle any other width.</p>
<p>But if you have a small number of colors, you can make your image considerably smaller by allowing fewer than 8 bits per index, using the <b>-indexbits</b> option. The value is a comma-separated list of the bit widths you allow. <b>pamtotiff</b> chooses the smallest width you allow that allows it to index the entire color table. If you don't allow any such width, <b>pamtotiff</b> fails. Normally, the only useful value for this option is <b>1,2,4,8</b>, because a program either understands the 8 bit width (default) or understands them all.</p>
<p>In a Baseline TIFF image, according to the 1992 TIFF 6.0 specification, 4 and 8 are the only valid widths. There are no formal standards that allow any other values.</p>
<p>This option was added in June 2002. Before that, only 8 bit indices were possible.</p>
 <h3>Extra Tags</h3>
<p>There are lots of tag types in the TIFF format that don't correspond to any information in the PNM format or to anything in the conversion process. For example, a TIFF_ARTIST tag names the artist who created the image.</p>
<p>You can tell <b>pamtotiff</b> explicitly to include tags such as this in its output with the <b>-tag</b> option. You identify a list of tag types and values and <b>pamtotiff</b> includes a tag in the output for each item in your list.</p>
<p>The value of <b>-tag</b> is the list of tags, like this example:</p>

<pre>    -tag=subfiletype=reducedimage,documentname=Fred,xposition=25

</pre>
<p>As you see, it is a list of tag specifications separated by commas. Each tag specification is a name and a value separated by an equal sign. The name is the name of the tag type, except in arbitrary upper/lower case. One place to see the names of TIFF tag types is in the TIFF library's <b>tiff.h</b> file, where there is a macro defined for each consisting of &quot;TIFF_&quot; plus the name. E.g. for the SUBFILETYPE tag type, there is a macro TIFF_SUBFILETYPE.</p>
<p>The format of the value specification for a tag (stuff after the equal sign) depends upon what kind of value the tag type has:</p>

<ul> <li>Integer: a decimal number  </li> <li>Floating point number: a decimal number  </li> <li>String: a string  </li> <li>Enumerated (For example, a 'subfiletype' tag takes an enumerated value. Its possible values are REDUCEDIMAGE, PAGE, and MASK.): The name of the value. You can see the possible value names in the TIFF library's <b>tiff.h</b> file, where there is a macro defined for each consisting of a qualifier plus the value name. E.g. for the REDUCEDIMAGE value of a SUBFILETYPE tag, you see the macro FILETYPE_REDUCEDIMAGE. <p>The TIFF format assigns a unique number to each enumerated value and you can specify that number, in decimal, as an alternative. This is useful if you are using an extension of TIFF that <b>pamtotiff</b> doesn't know about.</p>   </li>
</ul>
<p>If you specify a tag type with <b>-tag</b> that is not independent of the content of your PNM source image and <b>pamtotiff</b>'s conversion process (i.e. a tag type in which <b>pamtotiff</b> is interested), <b>pamtotiff</b> fails. For example, you cannot specify an IMAGEWIDTH tag with <b>-tag</b>, because <b>pamtotiff</b> generates an IMAGEWIDTH tag that gives the actual width of the image.</p>
<p><b>-tag</b> was new in Netpbm 10.31 (December 2005).</p>
 <h3>Output</h3>
<p>See The Output File .</p>
<p><b>-output</b> names the output file. Without this option <b>pamtotiff</b> writes to Standard Output.</p>
<p>The <b>-append</b> option tells <b>pamtotiff</b> only to append to the file named by <b>output</b>; not create it. Without this option, the program creates the file it does not already exist. But even then, if the file does already exist, the program appends the image to what is in the file already. (A TIFF file may contain multiple images).</p>
<p><b>-append</b> has no effect if you don't also specify <b>-output</b>.</p>
<p>Before Netpbm 10.67 (June 2014), <b>-append</b> means something rather different: it means to append the image to the output TIFF file (which is always Standard Output in 10.67) instead of replacing its contents.</p>
<p><b>-append</b> was new in Netpbm 10.27 (March 2005).</p>

 <h3>Other</h3>
<p>You can use the <b>-rowsperstrip</b> option to set the number of rows (scanlines) in each strip of data in the output file. By default, the output file has the number of rows per strip set to a value that will ensure each strip is no more than 8 kilobytes long.</p>

 <h2>NOTES</h2>
<p>There are myriad variations of the TIFF format, and this program generates only a few of them. <b>pamtotiff</b> creates a grayscale TIFF file if its input is a PBM (monochrome) or PGM (grayscale) or equivalent PAM file. <b>pamtotiff</b> also creates a grayscale file if it input is PPM (color) or equivalent PAM, but there is only one color in the image.</p>
<p>If the input is a PPM (color) file and there are 256 colors or fewer, but more than 1, <b>pamtotiff</b> generates a color palette TIFF file. If there are more colors than that, <b>pamtotiff</b> generates an RGB (not RGBA) single plane TIFF file. Use <b>pnmtotiffcmyk</b> to generate the cyan-magenta-yellow-black ink color separation TIFF format.</p>
<p>The number of bits per sample in the TIFF output is determined by the maxval of the Netpbm input. If the maxval is less than 256, the bits per sample in the output is the smallest number that can encode the maxval. If the maxval is greater than or equal to 256, there are 16 bits per sample in the output.</p>
 <h3>Extra Channels</h3>
<p>Like most Netpbm programs, <b>pamtotiff</b>'s function is mostly undefined if the input is PAM image with tuple type other than BLACKANDWHITE, GRAYSCALE, or RGB. Most of the statements in this manual assume the input is not such an exotic PAM. But there is a little defined processing of other PAM subformats.</p>
<p><b>pamtotiff</b> assumes any 1 plane PAM image is BLACKANDWHITE or GRAYSCALE (and doesn't distinguish between those two).</p>
<p><b>pamtotiff</b> assumes a PAM with more than 1 plane is of tuple type RGB except with that number of planes instead of 3. <b>pamtotiff</b> doesn't really understand red, green, and blue, so it has no trouble with a 2-component or 5-component color space. The TIFF format allows an arbitrary number of color components, so <b>pamtotiff</b> simply maps the PAM planes directly to TIFF color components. I don't know if the meanings of 5 components in a TIFF image are standard at all, but the function is there if you want to use it.</p>
<p>Note that <b>pamtotiff</b> may generate either a truecolor or colormapped image with an arbitrary number of color components. In the truecolor case, the raster has that number of planes. In the colormapped case, the raster has of course 1 plane, but the color map has all the color components in it.</p>
<p>The most common reason for a PAM to have extra planes is when the tuple type is xxx_ALPHA, which means the highest numbered plane is a transparency plane (alpha channel). At least one user found that a TIFF with an extra plane for transparency was useful.</p>
<p>Note that the grayscale detection works on N-component colors, so if your planes aren't really color components, you'll want to disable this via the <b>-color</b> option.</p>

 <h3>Multiple Passes</h3>
<p><b>pamtotiff</b> reads the input image once if it can, and otherwise twice. It needs that second pass (which happens before the main pass, of course) to analyze the colors in the image and generate a color map (palette) and determine if the image is grayscale. So the second pass happens only when the input is PPM. And you can avoid it then by specifying both the <b>-truecolor</b> and <b>-color</b> options.</p>
<p> <br/> If the input image is small enough to fit in your system's file cache, the second pass is very fast. If not, it requires reading from disk twice, which can be slow.</p>
<p>When the input is from a file that cannot be rewound and reread, <b>pamtotiff</b> reads the entire input image into a temporary file which can, and works from that. Even if it needs only one pass.</p>
<p>Before Netpbm 9.21 (December 2001), <b>pamtotiff</b> always read the entire image into virtual memory and then did one, two, or three passes through the memory copy. The <b>-truecolor</b> and <b>-color</b> options did not exist. The passes through memory would involve page faults if the entire image did not fit into real memory. The image in memory required considerably more memory (12 bytes per pixel) than the cached file version of the image would.</p>

 <h3>Resolution</h3>
<p>A Tiff image may contain information about the resolution of the image, which means how big in real dimensions (centimeters, etc.) each pixel in the raster is. That information is in the TIFF XRESOLUTION, YRESOLUTION, and RESOLUTIONUNIT tags. By default, <b>pamtotiff</b> does not include any tags of these types, but you can specify them with the <b>-tags</b> option.</p>
<p>There are also options <b>-xresolution</b>, <b>-yresolution</b>, and <b>-resolutionunit</b>, but those are obsolete. Before <b>-tags</b> existed (before Netpbm 10.31 (December 2005), they were the only way.</p>
<p>Note that the number of pixels in the image and how much information each contains is determined independently from the setting of the resolution tags. The number of pixels in the output is the same as in the input, and each pixel contains the same information. For your resolution tags to be meaningful, they have to consistent with whatever created the PNM input. E.g. if a scanner turned a 10 centimeter wide image into a 1000 pixel wide PNM image, then your horizontal resolution is 100 pixels per centimeter, and if your XRESOLUTION tag says anything else, something that prints your TIFF image won't print the proper 10 centimeter image.</p>
<p>The value of the XRESOLUTION tag is a floating point decimal number that tells how many pixels there are per unit of distance in the horizontal direction. <b>-yresolution</b> is analogous for the vertical direction.</p>
<p>The unit of distance is given by the value of the RESOLUTIONUNIT option. That value is either INCH, CENTIMETER, or NONE. NONE means the unit is arbitrary or unspecified. This could mean that the creator and user of the image have a separate agreement as to what the unit is. But usually, it just means that the horizontal and vertical resolution values cannot be used for anything except to determine aspect ratio (because even though the unit is arbitrary or unspecified, it has to be the same for both resolution numbers).</p>
<p>If you <i>don't</i> use a <b>-tag</b> option to specify the resolution tag and use the obsolete options instead, note the following:</p>

<ul> <li>If you don't include an specify <b>-xresolution</b>, the Tiff image does not contain horizontal resolution information. Likewise for <b>-yresolution</b>. If you don't specify <b>-resolutionunit</b>, the default is inches.  </li> <li>Before Netpbm 10.16 (June 2003), <b>-resolutionunit</b> did not exist and the resolution unit was always inches.    </li>
</ul> <h2>HISTORY</h2>
<p><b>pamtotiff</b> was originally <b>pnmtotiff</b> and did not handle PAM input. It was extended and renamed in Netpbm 10.30 (October 2005).</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tifftopnm/">tifftopnm</a></b>(1), <b><a href="/docs/linux/man/1-pnmtotiffcmyk/">pnmtotiffcmyk</a></b>(1), <b><a href="/docs/linux/man/1-pamdepth/">pamdepth</a></b>(1), <b><a href="/docs/linux/man/1-pamtopnm/">pamtopnm</a></b>(1), <b>pam</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Derived by Jef Poskanzer from ras2tiff.c, which is Copyright (c) 1990 by Sun Microsystems, Inc. Author: Patrick J. Naughton (<i>naughton@wind.sun.com</i>).</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamtotiff.html</b></dd>
</dl>
