---

title: "dvigif(1)"
name: "dvigif"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvigif/"
description: "dvipng – A DVI-to-PNG translator"
---

<p>dvipng – A DVI-to-PNG translator</p> <h2>SYNOPSIS</h2>
<p>dvipng [options] filename</p><p>dvipng [options] [filename] -</p><h2>DESCRIPTION</h2>
<p>This program makes PNG and/or GIF graphics from DVI files as obtained from TeX and its relatives.</p>
<p>If GIF support is enabled, GIF output is chosen by using the <b>dvigif</b> binary or with the <b>--gif</b> option.</p>
<p>The benefits of <b>dvipng</b>/<b>dvigif</b> include</p>
<ul> <li>Speed. It is a very fast bitmap-rendering code for DVI files, which makes it suitable for generating large amounts of images on-the-fly, as needed in preview-latex, WeBWorK and others.</li> <li>It does not read the postamble, so it can be started before TeX finishes. There is a <b>--follow</b> switch that makes dvipng wait at end-of-file for further output, unless it finds the POST marker that indicates the end of the DVI.</li> <li>Interactive query of options. dvipng can read options interactively through stdin, and all options are usable. It is even possible to change the input file through this interface.</li> <li>Supports PK, VF, PostScript Type1, and TrueType fonts, subfonts (i.e., as used in CJK-LaTeX), color specials, and inclusion of PostScript, PNG, JPEG or GIF images.</li> <li>and more...</li>
</ul> <h2>OPTIONS</h2>
<p>Many of the parameterless options listed here can be turned off by suffixing the option with a zero (<b>0</b>); for instance, to turn off page reversal, use <b>-r0</b>. Such options are marked with a trailing <b>*</b>.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Read additional options from standard input after processing the command line.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-bd</b> <i>num</i></dt> 
 
<dt><b>-bd</b> <i>color_spec</i></dt> 
 
<dt><b>-bd '</b><i>num</i><b> </b><i>color_spec</i><b>'</b></dt> 
<dd>Set the pixel width of the transparent border (default 0). Using this option will make the image edges transparent, but it only affects pixels with the background color. Giving a <i>color_spec</i> will set the fallback color, to be used in viewers that cannot handle transparency (the default is the background color). The color spec should be in TeX color \special syntax, e.g., 'rgb 1.0 0.0 0.0'. Setting the fallback color makes the default border width 1 px.</dd> 
<dt><b>--bdpi</b> <i>num</i></dt> 
<dd>This option only has an effect when using bitmapped (PK) fonts. The option sets the base (Metafont) resolution, both horizontal and vertical, to <i>num</i> dpi (dots per inch). This option is necessary when manually selecting Metafont mode with the --mode option (see below).</dd> 
<dt><b>-bg</b> <i>color_spec</i></dt> 
<dd>Choose background color for the images. This option will be ignored if there is a background color \special in the DVI. The color spec should be in TeX color \special syntax, e.g., 'rgb 1.0 0.0 0.0'. You can also specify 'Transparent' or 'transparent' which will give you a transparent background with the normal background as a fallback color. A capitalized 'Transparent' will give a full-alpha transparency, while an all-lowercase 'transparent' will give a simple fully transparent background with non-transparent antialiased pixels. The latter would be suitable for viewers who cannot cope with a true alpha channel. GIF images do not support full alpha transparency, so in case of GIF output, both variants will use the latter behaviour.</dd> 
<dt><b>-d</b> <i>num</i></dt> 
<dd>Set the debug flags, showing what dvipng (thinks it) is doing. This will work unless dvipng has been compiled without the &quot;DEBUG&quot; option (not recommended). Set the flags as you need them, use <b>-d -1</b> as the first option for maximum output.</dd> 
<dt><b>-D</b> <i>num</i></dt> 
<dd>Set the output resolution, both horizontal and vertical, to <i>num</i> dpi (dots per inch). <p>One may want to adjust this to fit a certain text font size (e.g., on a web page), and for a text font height of <i>font_px</i> pixels (in Mozilla) the correct formula is</p>  <pre>        &lt;dpi&gt; = &lt;font_px&gt; * 72.27 / 10 [px * TeXpt/in / TeXpt]
    </pre> <p>The last division by ten is due to the standard font height 10pt in your document, if you use 12pt, divide by 12. Unfortunately, some proprietary browsers have font height in pt (points), not pixels. You have to rescale that to pixels, using the screen resolution (default is usually 96 dpi) which means the formula is</p>  <pre>        &lt;font_px&gt; = &lt;font_pt&gt; * 96 / 72 [pt * px/in / (pt/in)]
    </pre> <p>On some high-res screens, the value is instead 120 dpi. Good luck!</p> </dd> 
<dt><b>--depth*</b></dt> 
<dd>Report the depth of the image. This only works reliably when the LaTeX style <i>preview.sty</i> from preview-latex is used with the <b>active</b> option. It reports the number of pixels from the bottom of the image to the baseline of the image. This can be used for vertical positioning of the image in, e.g., web documents, where one would use (Cascading StyleSheets 1)  <pre>        &lt;IMG SRC=&quot;&lt;filename.png&gt;&quot; STYLE=&quot;vertical-align: -&lt;depth&gt;px&quot;&gt;
    </pre> <p>The depth is a negative offset in this case, so the minus sign is necessary, and the unit is pixels (px).</p> </dd> 
<dt><b>--dvinum*</b></dt> 
<dd>Set this option to make the output page number be the TeX page numbers rather than the physical page number. See the <b>-o</b> switch.</dd> 
<dt><b>-fg</b> <i>color_spec</i></dt> 
<dd>Choose foreground color for the images. This option will be ignored if there is a foreground color \special in the DVI. The color spec should be in TeX color \special syntax, e.g., 'rgb 1.0 0.0 0.0'.</dd> 
<dt><b>--follow*</b></dt> 
<dd>Wait for data at end-of-file. One of the benefits of dvipng is that it does not read the postamble, so it can be started before TeX finishes. This switch makes dvipng wait at end-of-file for further output, unless it finds the POST marker that indicates the end of the DVI. This is similar to <b>tail -f</b> but for DVI-to-PNG conversion.</dd> 
<dt><b>--freetype*</b></dt> 
<dd>Enable/disable FreeType font rendering (default on). This option is available if the FreeType2 font library was present at compilation time. If this is the case, dvipng will have direct support for PostScript Type1 and TrueType fonts internally, rather than using <b>gsftopk</b> for rendering the fonts. If you have PostScript versions of Computer Modern installed, there will be no need to generate bitmapped (PK) variants on disk of these. Then, you can render images at different (and unusual) resolutions without cluttering the disk with lots of bitmapped fonts. One reason to disable FreeType font rendering would be to generate identical output on different platforms, since FreeType uses the native renderer and therefore can give slightly different output on each platform.</dd> 
<dt><b>--gamma</b> <i>num</i></dt> 
<dd>Control the interpolation of colors in the greyscale anti-aliasing color palette. Default value is 1.0. For 0 &lt; <i>num</i> &lt; 1, the fonts will be lighter (more like the background), and for <i>num</i> &gt; 1, the fonts will be darker (more like the foreground).</dd> 
<dt><b>--gif*</b></dt> 
<dd>The images are output in the GIF format, if GIF support is enabled. This is the default for the <b>dvigif</b> binary, which only will be available when GIF support is enabled. GIF images are palette images (see the <b>--palette</b> option) and does not support true alpha channels (see the <b>--bg</b> option). See also the <b>--png</b> option.</dd> 
<dt><b>--height*</b></dt> 
<dd>Report the height of the image. This only works reliably when the LaTeX style <i>preview.sty</i> from preview-latex is used with the <b>active</b> option. It reports the number of pixels from the top of the image to the baseline of the image. The total height of the image is obtained as the sum of the values reported from <b>--height</b> and <b>--depth</b>.</dd> 
<dt><b>-l [=]</b><i>num</i></dt> 
<dd>The last page printed will be the first one numbered <i>num</i>. Default is the last page in the document. If <i>num</i> is prefixed by an equals sign, then it (and the argument to the <b>-p</b> option, if specified) is treated as a physical (absolute) page number, rather than a value to compare with the TeX <b>\count0</b> values stored in the DVI file. Thus, using <b>-l =9</b> will end with the ninth page of the document, no matter what the pages are actually numbered.</dd> 
<dt><b>--mode</b> <i>mode</i></dt> 
<dd>This option only has an effect when using bitmapped (PK) fonts. Use <i>mode</i> as the Metafont device name for the PK fonts (both for path searching and font generation). This needs to be augmented with the base device resolution, given with the <b>--bdpi</b> option. See the file &lt;<b>ftp://ftp.tug.org/tex/modes.mf</b>&gt; for a list of resolutions and mode names for most devices.</dd> 
<dt><b>-M*</b></dt> 
<dd>This option only has an effect when using bitmapped (PK) fonts. It turns off automatic PK font generation (<i>mktexpk</i>).</dd> 
<dt><b>--nogs*</b></dt> 
<dd>This switch prohibits the internal call to GhostScript for displaying PostScript specials. <b>--nogs0</b> turns the call back on.</dd> 
<dt><b>--nogssafer*</b></dt> 
<dd>Normally, if GhostScript is used to render PostScript specials, the GhostScript interpreter is run with the option <b>-dSAFER</b>. The <b>--nogssafer</b> option runs GhostScript without <b>-dSAFER</b>. The <b>-dSAFER</b> option in Ghostscript disables PostScript operators such as deletefile, to prevent possibly malicious PostScript programs from having any effect.</dd> 
<dt><b>--norawps*</b></dt> 
<dd>Some packages generate raw PostScript specials, even non-rendering such specials. This switch turns off the internal call to GhostScript intended to display these raw PostScript specials. <b>--norawps0</b> turns the call back on.</dd> 
<dt><b>-o</b> <i>name</i></dt> 
<dd>Send output to the file <i>name</i>. A single occurrence of <b>%d</b><b></b> or <b></b><b>%01d</b><b></b>, ..., <b></b><b>%09d</b><b></b> will be exchanged for the physical page number (this can be changed, see the <b>--dvinum</b> switch). The default output filename is <i>file</i><b></b><b>%d</b><b>.png</b> where the input DVI file was <i>file</i><b>.dvi</b>.</dd> 
<dt><b>-O</b> <i>x-offset</i><b>,</b><i>y-offset</i></dt> 
<dd>Move the origin by <i>x-offset</i>,<i>y-offset</i>, a comma-separated pair of dimensions such as <b>.1in,-.3cm</b>. The origin of the page is shifted from the default position (of one inch down, one inch to the right from the upper left corner of the paper) by this amount.</dd> 
<dt><b>-p [=]</b><i>num</i></dt> 
<dd>The first page printed will be the first one numbered <i>num</i>. Default is the first page in the document. If <i>num</i> is prefixed by an equals sign, then it (and the argument to the <b>-l</b> option, if specified) is treated as a physical (absolute) page number, rather than a value to compare with the TeX <b>\count0</b> values stored in the DVI file. Thus, using <b>-p =3</b> will start with the third page of the document, no matter what the pages are actually numbered.</dd> 
<dt><b>--palette*</b></dt> 
<dd>When an external image is included, <b>dvipng</b> will automatically switch to truecolor mode, to avoid unnecessary delay and quality reduction, and enable the EPS translator to draw on a transparent background and outside of the boundingbox. This switch will force palette (256-color) output and make <b>dvipng</b> revert to opaque clipped image inclusion. This will also override the <b>--truecolor</b> switch if present.</dd> 
<dt><b>--picky*</b></dt> 
<dd>No images are output when a warning occurs. Normally, dvipng will output an image in spite of a warning, but there may be something missing in this image. One reason to use this option would be if you have a more complete but slower fallback converter. Mainly, this is useful for failed figure inclusion and unknown \special occurrences, but warnings will also occur for missing or unknown color specs and missing PK fonts.</dd> 
<dt><b>--png*</b></dt> 
<dd>The images are output in the PNG format. This is the default for the <b>dvipng</b> binary. See also the <b>--gif</b> option.</dd> 
<dt><b>-pp</b> <i>firstpage</i><b>-</b><i>lastpage</i></dt> 
<dd>Print pages <i>firstpage</i> through <i>lastpage</i>; but not quite equivalent to <b>-p</b> <i>firstpage</i> <b>-l</b> <i>lastpage</i>. For example, when rendering a book, there may be several instances of a page in the DVI file (one in &quot;\frontmatter&quot;, one in &quot;\mainmatter&quot;, and one in &quot;\backmatter&quot;). In case of several pages matching, <b>-pp</b> <i>firstpage</i><b>-</b><i>lastpage</i> will render <i>all</i> pages that matches the specified range, while <b>-p</b> <i>firstpage</i> <b>-l</b> <i>lastpage</i> will render the pages from the <i>first</i> occurrence of <i>firstpage</i> to the <i>first</i> occurrence of <i>lastpage</i>. This is the (undocumented) behaviour of dvips. In dvipng you can give both kinds of options, in which case you get all pages that matches the range in <b>-pp</b> between the pages from <b>-p</b> to <b>-l</b>. Also multiple <b>-pp</b> options accumulate, unlike <b>-p</b> and <b>-l</b>. The <b>-</b> separator can also be <b>:</b>. Note that <b>-pp -1</b> will be interpreted as &quot;all pages up to and including 1&quot;, if you want a page numbered -1 (only the table of contents, say) put <b>-pp -1--1</b>, or more readable, <b>-pp -1:-1</b>.</dd> 
<dt><b>-q*</b></dt> 
<dd>Run quietly. Don't chatter about pages converted, etc. to standard output; report no warnings (only errors) to standard error.</dd> 
<dt><b>-Q</b> <i>num</i></dt> 
<dd>Set the quality to <i>num</i>. That is, choose the number of antialiasing levels for bitmapped fonts (PK), to be <i>num</i>*<i>num</i>+1. The default value is 4 which gives 17 levels of antialiasing for antialiased fonts from these two. If FreeType is available, its rendering is unaffected by this option.</dd> 
<dt><b>-r*</b></dt> 
<dd>Toggle output of pages in reverse/forward order. By default, the first page in the DVI is output first.</dd> 
<dt><b>--strict*</b></dt> 
<dd>The program exits when a warning occurs. Normally, dvipng will output an image in spite of a warning, but there may be something missing in this image. One reason to use this option would be if you have a more complete but slower fallback converter. See the <b>--picky</b> option above for a list of when warnings occur.</dd> 
<dt><b>-T</b> <i>image_size</i></dt> 
<dd>Set the image size to <i>image_size</i> which can be either of <b>bbox</b>, <b>tight</b>, or a comma-separated pair of dimensions <i>hsize</i>,<i>vsize</i> such as <b>.1in,.3cm</b>. The default is <b>bbox</b> which produces a PNG that includes all ink put on the page and in addition the DVI origin, located 1in from the top and 1in from the left edge of the paper. This usually gives whitespace above and to the left in the produced image. The value <b>tight</b> will make dvipng only include all ink put on the page, producing neat images.</dd> 
<dt><b>--truecolor*</b></dt> 
<dd>This will make <b>dvipng</b> generate truecolor output. Note that truecolor output is automatic if you include an external image in your DVI, e.g., via a PostScript special (i.e., the <b>graphics</b> or <b>graphicx</b> package). This switch is overridden by the <b>--palette</b> switch.</dd> 
<dt><b>-v*</b></dt> 
<dd>Enable verbose operation. This will currently indicate what fonts is used, in addition to the usual output.</dd> 
<dt><b>--width*</b></dt> 
<dd>Report the width of the image. See also <b>--height</b> and <b>--depth</b>.</dd> 
<dt><b>-x</b> <i>num</i></dt> 
<dd>This option is deprecated; it should not be used. It is much better to select the output resolution directly with the <b>-D</b> option. This option sets the magnification ratio to <i>num</i>/1000 and overrides the magnification specified in the DVI file. Must be between 10 and 100000. It is recommended that you use standard magstep values (1095, 1200, 1440, 1728, 2074, 2488, 2986, and so on) to help reduce the total number of PK files generated. <i>num</i> may be a real number, not an integer, for increased precision.</dd> 
<dt><b>-z</b> <i>num</i></dt> 
<dd>Set the PNG compression level to <i>num</i>. This option is enabled if your <b>libgd</b> is new enough. The default compression level is 1, which selects maximum speed at the price of slightly larger PNGs. For an older <b>libgd</b>, the hard-soldered value 5 is used. The include file <b>png.h</b> says &quot;Currently, valid values range from 0 - 9, corresponding directly to the zlib compression levels 0 - 9 (0 - no compression, 9 - &quot;maximal&quot; compression). Note that tests have shown that zlib compression levels 3-6 usually perform as well as level 9 for PNG images, and do considerably fewer calculations. In the future, these values may not correspond directly to the zlib compression levels.&quot;</dd>
</dl> <h2>NOTES</h2>
<p>The full manual is accessible in info format, on most systems by typing</p>

<pre>        info dvipng
</pre> <h2>COPYRIGHT</h2>
<p>This program is released under the GNU Lesser General Public License version 3, see the COPYING file in the dvipng distribution or &lt;<b>http://www.gnu.org/licenses/gpl.html</b>&gt;.</p>
<p>Copyright (c) 2002-2015, 2019 Jan-AAke Larsson</p>
