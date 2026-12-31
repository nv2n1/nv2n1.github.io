---

title: "fig2dev(1)"
name: "fig2dev"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fig2dev/"
description: "fig2dev – translates Fig code to various graphics languages"
---

<p>fig2dev – translates Fig code to various graphics languages</p>
 <h2>SYNOPSIS</h2>
<p>fig2dev [-L language] [-m mag] [-s fsize] [-Z maxdimension | &lt;width&gt;w | &lt;height&gt;h ] [-D +/-rangelist [-K]] [other options] [fig-file [out-file]]</p><p>fig2dev -h|-V</p><h2>DESCRIPTION</h2>
<p><b>fig2dev</b> translates fig code in the named <i>fig-file</i> into the specified graphics <i>language</i> and puts them in <i>out-file.</i> The graphics language is inferred from the suffix of <i>out-file,</i> or it must be given with the <b>-L</b> option. The default <i>fig-file</i> and <i>out-file</i> are standard input and standard output, respectively. A minus (-) in place of <i>fig-file</i> or <i>out-file</i> also denotes either standard input or standard output.</p>

<p>Xfig (Facility for Interactive Generation of figures) is a screen-oriented tool which runs under the X Window System, and allows the user to draw and manipulate objects interactively. This version of fig2dev is compatible with xfig versions 1.3, 1.4, 2.0, 2.1, 3.0, 3.1 and 3.2.</p>
<p>Xfig version 3.2.3 and later saves and allows the user to edit comments for each Fig object. These comments are output with several of the output languages, such as PostScript, CGM, EMF, LaTeX, MetaFont, PicTeX, (as % comments), tk (as # comments), and pic (as .\&quot; comments).</p>

 <h2>GENERAL OPTIONS (all drivers)</h2>
<dl> 
<dt><b>-L language</b></dt> 
<dd>Set the output graphics language. Valid languages are <b>box, cgm, dxf, epic, eepic, eepicemu, emf, eps, gbx (Gerber beta</b> <b>driver), gif, ibmgl, jpeg, latex, map (HTML image map), mf (MetaFont),</b> <b>mp (MetaPost), pcx, pdf, pdftex, pdftex_t, pic,</b> <b>pict2e, pictex, png, ppm, ps, pstex, pstex_t, pstricks, ptk (Perl/tk),</b> <b>shape (LaTeX shaped paragraphs), sld (AutoCad slide format), svg,</b> <b>textyl, tiff, tikz, tk (tcl/tk), tpic, xbm and xpm</b>. <p>Notes: <br/> You must have ghostscript installed to get the pdf output, and ghostscript and one from the netpbm, the ImageMagick or the GraphicsMagick packages to get the bitmap formats (png, jpeg, etc.).</p>  </dd> 
<dt><b>-h</b></dt> 
<dd>Print help message with all options for all output languages then exit.  </dd> 
<dt><b>-V</b></dt> 
<dd>Print the program version number and exit.  </dd> 
<dt><b>-D +/-rangelist</b></dt> 
<dd>With <i>+rangelist</i>, keep only those depths in the list. With <i>-rangelist</i>, keep all depths except those in the list. The rangelist may be a list of comma-separated numbers or ranges separated by colon (:). For example, <b>-D +10,40,55:70,80</b> means keep only layers 10, 40, 55 through 70, and 80.  </dd> 
<dt><b>-K</b></dt> 
<dd>The selection of the depths with the <b>-D</b><i> +/-rangelist</i> option does normally not affect the calculation of the bounding box. Thus the generated document might have a much larger bounding box than necessary. If <b>-K</b> is given then the bounding box is adjusted to include only those objects in the selected depths.  </dd> 
<dt><b>-E encoding</b></dt> 
<dd>Specify the character encoding of the input file. Must be one of the strings listed by `iconv --list`, e.g., ISO-8859-1 or UTF-8. Defaults to the encoding of the current locale. It may be necessary to set this option if the input file was produced on a different computer, or in a different language environment.  </dd> 
<dt><b>-G minor[:major][:unit]</b></dt> 
<dd>Draws a grid on the page. Specify thin, or thin and thick line spacing in one of several units. For example, <b>-G .25:1cm</b> draws a thin, gray line every .25 cm and a thicker gray line every 1 cm. Specifying <b>-G 1in</b> draws a thin line every 1 inch. Fractions may be used, e.g. <b>-G :1/2in</b> will draw a thick line every 1/2 inch. <br/> Allowable units are: i, in, inch, f, ft, feet, c, cm, mm, and m. <br/> <b>Only allowed for PostScript, EPS, PDF, pstricks, tikz and</b> <b>bitmap (GIF, JPEG, etc) drivers.</b>  </dd> 
<dt><b>-m mag</b></dt> 
<dd>Set the magnification at which the figure is rendered to <i>mag.</i> The default is 1.0. This may not be used with the maxdimension option (<b>-Z</b>).  </dd> 
<dt><b>-s fsize</b></dt> 
<dd>Set the default font size (in points, 1/72 inch) for text objects to <i>fsize.</i> The default is 11*mag, and thus is scaled by the <b>-m</b> option. If there is no scaling, the default font is eleven point Roman.  </dd> 
<dt><b>-Z maxdimension|&lt;width&gt;w|&lt;height&gt;h|&lt;width&gt;:|:&lt;height&gt;</b></dt> 
<dd>Scale the figure so that the maximum dimension (width or height) is <i>maxdimension</i> inches or cm, depending on whether the figure was saved with imperial or metric units. Scale the figure to the given width by appending a 'w' or a colon, scale to the given height by appending a 'h' or prepending a colon. This may not be used with the magnification option (<b>-m</b>).  </dd> 
<dt><i>other options</i></dt> 
<dd>The other options are specific to the choice of graphics <i>language,</i> as described below.   </dd>
</dl> <h2>OPTIONS COMMON TO ALL BITMAP FORMATS</h2>
<dl> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i> (1/72 inch).  </dd> 
<dt><b>-F</b></dt> 
<dd>Use correct font sizes (points, 1/72 inch) instead of the traditional size that xfig/fig2dev uses, which is 1/80 inch. The corresponding xfig command-line option is -correct_font_size.  </dd> 
<dt><b>-g color</b></dt> 
<dd>Use <i>color</i> for the background.  </dd> 
<dt><b>-N</b></dt> 
<dd>Convert all colors to grayscale.  </dd> 
<dt><b>-S smoothfactor</b></dt> 
<dd>This will smooth the output by passing <i>smoothfactor</i> to ghostscript in the <i>-dTextAlphaBits</i> and <i>-dGraphicsAlphaBits</i> options to improve font rendering and graphic smoothing. A value of 2 for <i>smoothfactor</i> provides some smoothing and 4 provides more.   </dd>
</dl> <h2>GIF OPTIONS</h2>
<dl> 
<dt><b>-t color</b></dt> 
<dd>Use <i>color</i> for the transparent color in the GIF file. This must be specified in the same format that <a href="/docs/linux/man/1-ppmmake/">ppmmake</a>(1) allows. It may allow an X11 color name, but at least you may use a six-digit hexadecimal RGBvalue using the # sign, e.g. #ff0000 (Red).   </dd>
</dl> <h2>JPEG OPTIONS</h2>
<dl> 
<dt><b>-q image_quality</b></dt> 
<dd>use the integer value <i>image_quality</i> for the JPEG &quot;Quality&quot; factor. Valid values are 0 - 100, with the default being 75.   </dd>
</dl> <h2>CGM OPTIONS</h2>
<p>CGM is Computer Graphics Metafile, developed by ISO and ANSI and is a vector-based plus bitmap language. Microsoft WORD, PowerPoint and probably other products can import this format <i>and display it on the screen,</i> something that they won't do with EPS files that have an ASCII preview.</p>

<dl> 
<dt><b>-a</b></dt> 
<dd>Generate binary output.  </dd> 
<dt><b>-r</b></dt> 
<dd>Position arrowheads for CGM viewers that display rounded arrowheads. Normally, arrowheads are pointed, so fig2dev compensates for this by moving the endpoint of the line back so the tip of the arrowhead ends where the original endpoint of the line was. If the <b>-r</b> option is used, the position of arrows will <i>NOT</i> be corrected for compensating line width effects, because the rounded arrowhead doesn't extend beyond the endpoint of the line.   </dd>
</dl> <h2>DXF OPTIONS</h2>
<p>DXF is the Drawing Interchange File Format. The output to DXF is experimental.</p>

<dl> 
<dt><b>-P</b></dt> 
<dd>Rotate the figure to portrait mode. The default is landscape mode.   </dd>
</dl> <h2>EMF OPTIONS</h2>
<p>EMF is Enhanced Metafile, developed by Microsoft and is a vector-based plus bitmap language. Microsoft WORD, PowerPoint and probably other products can import this format <i>and display it on the screen,</i> something that they won't do with EPS files that have an ASCII preview.</p>

<dl> 
<dt><b>-l lang</b></dt> 
<dd>Set the compatibility level to <i>lang</i>, where <i>lang</i> is one of <i>win95, win98</i> or <i>winnt.</i> The default is <i>winnt</i>.  </dd> 
<dt><b>-r</b></dt> 
<dd>Position arrowheads for EMF viewers that display rounded arrowheads. See the discussion of the <b>-r</b> option for the CGM output driver above.  </dd>
</dl> <h2>EPIC OPTIONS</h2>
<p>EPIC is an enhancement to LaTeX picture drawing environment.</p>
<p>EEPIC is an extension to EPIC and LaTeX picture drawing environment which uses tpic specials as a graphics mechanism. It was written by Conrad Kwok of Division of Computer Science at University of California, Davis. Conrad Kwok has also written the EEPIC driver of fig2dev.</p>
<p>EEPIC-EMU is an EEPIC emulation package which does not use tpic specials.</p>
<p>When including EPIC/EEPIC output in a LaTeX file, use &quot;<b>\usepackage{epic,eepic}</b>&quot; in the preamble.</p>

<dl> 
<dt><b>-d factor</b></dt> 
<dd>Scale arrowheads by <i>factor.</i> The width and height of arrowheads is <i>divided</i> by this factor. This is because EPIC arrowheads are normally about double the size of TeX arrowheads.  </dd> 
<dt><b>-F</b></dt> 
<dd>Don't set the font face, series, and style; only set it's size and the baselineskip. By default, fig2dev sets all 5 font parameters when it puts some text. The disadvantage is that you can't set the font from your LaTeX document. With this option on, you can set the font from your LaTeX document.</dd>
<dd>If any of the pictures included in your LaTeX document has been generated with <b>-F</b>, then all pictures must be generated with this option.  </dd></dl>
<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i> or <i>tt</i>. The default is <i>rm</i>.  </dd> 
<dt><b>-l lwidth</b></dt> 
<dd>Use &quot;<b>\thicklines</b>&quot; when the width of the line is equal or wider than <i>lwidth.</i> The default is 2.  </dd> 
<dt><b>-P</b></dt> 
<dd>Generate a complete LaTeX file. In other words, the output file can be formatted without requiring any changes.  </dd> 
<dt><b>-R dummyarg</b></dt> 
<dd>Allow rotated text. Rotated text will be set using the \rotatebox command. So, you will need to include &quot;<b>\usepackage{graphics}</b>&quot; in the preamble of your LaTeX document. A dummy argument is required after the <b>-R</b>.</dd>
<dd>If this option is not set, then rotated text will be set horizontally.  </dd></dl>
<dl> 
<dt><b>-S scale</b></dt> 
<dd>Set the scale to which the figure is rendered. This option automatically sets the <i>magnification</i> and <i>fsize</i> to <i>scale</i>/12 and <i>scale</i> respectively. <i>Scale</i> must be between 8 and 12, inclusively.  </dd> 
<dt><b>-t stretch</b></dt> 
<dd>Set the stretch factor of dashed lines to <i>stretch.</i> The default is 30.  </dd> 
<dt><b>-v</b></dt> 
<dd>Include comments in the output file.  </dd> 
<dt><b>-W</b></dt> 
<dd>Enable variable line width. By default, only two line widths are available: The normal line width (&quot;<b>\thinlines</b>&quot;), and thick lines (&quot;<b>\thicklines</b>&quot;). See also the <b>-l</b> option above.  </dd> 
<dt><b>-w</b></dt> 
<dd>Disable variable line width. Only &quot;<b>\thicklines</b>&quot; and/or &quot;<b>\thinlines</b>&quot; commands will be generated in the output file. <p>When variable line width option is enabled, the &quot;<b>\thinlines</b>&quot; command is still used when the line width is less than <i>LineThick</i>. One potential problem is that the width of &quot;<b>\thinlines</b>&quot; is 0.4pt but the resolution of Fig is 1/80 inch (approx. 1pt). If <i>LineThick</i> is set to 2, normal lines will be drawn in 0.4pt wide lines but the next line width is already 2pt. One possible solution is to set <i>LineThick</i> to 1 and set the width of those lines you want to be drawn in &quot;<b>\thinlines</b>&quot; to 0.</p> <p>Due to this problem, variable line width is disabled by default (<b>-w</b>).</p>   </dd>
</dl> <h2>IBM-GL (HP/GL) OPTIONS</h2>
<p>IBM-GL (IBM Graphics Language) is compatible with HP-GL (Hewlett-Packard Graphics Language).</p>

<dl> 
<dt><b>-a</b></dt> 
<dd>Select ANSI A paper size instead of the default ISO A4.  </dd> 
<dt><b>-c</b></dt> 
<dd>Generate instructions for an IBM 6180 Color Plotter without an IBM Graphics Enhancement Cartridge (IBM-GEC).  </dd> 
<dt><b>-d xll,yll,xur,yur</b></dt> 
<dd>Restrict plotting to a rectangular area of the plotter paper which has a lower left hand corner at <i>(xll,yll)</i> and a upper right hand corner at <i>(xur,yur).</i> All four numbers are in inches and follow <b>-d</b> in a comma-separated list - <i>xll,yll,xur,yur</i> - with no spaces between them.  </dd> 
<dt><b>-f fontfile</b></dt> 
<dd>Load text character specifications from the table in the file <i>fontfile</i>. The table must have 36 entries - one for each font plus a default. Each entry consists of 5 numbers which specify the <br/> 1.) standard character set (0 - 4, 6 - 9, 30 - 39), <br/> 2.) alternate character set (0 - 4, 6 - 9, 30 - 39), <br/> 3.) character slant angle (degrees), <br/> 4.) character width scale factor and <br/> 5.) character height scale factor.  </dd> 
<dt><b>-k</b></dt> 
<dd>Precede output with PCL command to use HP/GL.  </dd> 
<dt><b>-l pattfile</b></dt> 
<dd>Load area fill line patterns from the table in the <i>pattfile</i> file. The table must have 21 entries - one for each of the area fill patterns. Each entry consists of 5 numbers which specify the <br/> 1.) pattern number (-1 - 6), <br/> 2.) pattern length (inches), <br/> 3.) fill type (1 - 5), <br/> 4.) fill spacing (inches) and <br/> 5.) fill angle (degrees).  </dd> 
<dt><b>-P</b></dt> 
<dd>Rotate the figure to portrait mode. The default is landscape mode.  </dd> 
<dt><b>-p penfile</b></dt> 
<dd>Load plotter pen specifications from the table in the <i>penfile</i> file. The table must have 9 entries - one for each color plus a default. Each entry consists of 2 numbers which specify the <br/> 1.) pen number (1 - 8) and <br/> 2.) pen thickness (millimeters).  </dd> 
<dt><b>-S speed</b></dt> 
<dd>Set the pen speed to <i>speed</i> (centimeters/second).  </dd> 
<dt><b>-v</b></dt> 
<dd>Plot the figure upside-down in portrait mode or backwards in landscape mode. This allows you to write on the top surface of overhead transparencies without disturbing the plotter ink on the bottom surface.  </dd> 
<dt><b>-x offset</b></dt> 
<dd>Shift figure left by <i>offset</i> inches.  </dd> 
<dt><b>-y offset</b></dt> 
<dd>Shift figure up by <i>offset</i> inches.  </dd>
</dl>
<p>Fig2dev may be installed with either ANSI A or ISO A4 default paper size. The <b>-a</b> option selects the alternate paper size. Fig2dev does not fill closed splines. The IBM-GEC is required to fill other polygons. Fig2dev may be installed for plotters with or without the IBM-GEC. The <b>-c</b> option selects the alternate instruction set.</p>

 <h2>LATEX OPTIONS</h2>
<p>LaTeX cannot accurately represent all the graphics objects which can be described by Fig. For example, the possible slopes which lines may have are limited. Some objects, such as spline curves, cannot be drawn at all. Fig2latex chooses the closest possible line slope, and prints error messages when objects cannot be drawn accurately.</p>

<dl> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i> (1/72 inch).  </dd> 
<dt><b>-d dmag</b></dt> 
<dd>Set a separate magnification for the length of line dashes to <i>dmag</i>.  </dd> 
<dt><b>-F</b></dt> 
<dd>Don't set the font face, series, and style; only set it's size and the baselineskip. By default, fig2dev sets all 5 font parameters when it puts some text. The disadvantage is that you can't set the font from your LaTeX document. With this option on, you can set the font from your LaTeX document.</dd>
<dd>If any of the pictures included in your LaTeX document has been generated with <b>-F</b>, then all pictures must be generated with this option.  </dd></dl>
<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i> or <i>tt</i>. The default is <i>rm</i>.  </dd> 
<dt><b>-l lwidth</b></dt> 
<dd>Sets the threshold between LaTeX thin and thick lines to <i>lwidth</i> pixels. LaTeX supports only two different line widths: \thinlines and \thicklines. Lines of width greater than <i>lwidth</i> pixels are drawn as \thicklines. Also affects the size of dots in dotted line style. The default is 1.  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Include comments in the otput file.  </dd>
</dl> <h2>MAP (HTML image map) OPTIONS</h2>
<p>Xfig version 3.2.3 and later saves and allows the user to edit comments for each Fig object. The fig2dev map output language will produce an HTML image map using Fig objects that have href=&quot;some_html_reference&quot; in their comments. Any Fig object except compound objects may be used for this. Usually, besides generating the map file, you would also generate a PNG file, which is the image to which the map refers.</p>
<p>For example, you may have an xfig drawing with an imported image that has the comment href=&quot;go_here.html&quot; and a box object with a comment href=&quot;go_away.html&quot;. This will produce an image map file such the user may click on the image and the browser will load the &quot;go_here.html&quot; page, or click on the box and the browser will load the &quot;go_away.html&quot; page.</p>
<p>After the map file is generated by <i>fig2dev</i> you will need to edit it to fill out any additional information it may need.</p>

<dl> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i> (1/72 inch).   </dd>
</dl> <h2>METAFONT OPTIONS</h2>
<p><i>Fig2dev</i> scales the figure by 1/8 before generating METAFONT code. The magnification can be further changed with the <b>-m</b> option or by giving magnification options to <b>mf</b>.</p>
<p>In order to process the generated METAFONT code, the mfpic macros must be installed where <b>mf</b> can find them. The mfpic macro package is available at any CTAN cite under the subdirectory: graphics/mfpic</p>

<dl> 
<dt><b>-C code</b></dt> 
<dd>Specify the starting METAFONT font code. The default is 32.  </dd> 
<dt><b>-n name</b></dt> 
<dd>Specify the name to use in the output file.  </dd> 
<dt><b>-p pen_magnification</b></dt> 
<dd>Specify how much the line width should be magnified compared to the original figure. The default is 1.  </dd> 
<dt><b>-t top</b></dt> 
<dd>Specify the top of the whole coordinate system. The default is <b>ypos</b>.  </dd> 
<dt><b>-x xmin</b></dt> 
<dd>Specify the minimum x coordinate value of the figure (inches). The default is 0.  </dd> 
<dt><b>-y ymin</b></dt> 
<dd>Specify the minimum y coordinate value of the figure (inches). The default is 0.  </dd> 
<dt><b>-X xmax</b></dt> 
<dd>Specify the maximum x coordinate value of the figure (inches). The default is 8.  </dd> 
<dt><b>-Y ymax</b></dt> 
<dd>Specify the maximum y coordinate value of the figure (inches). The default is 8.   </dd>
</dl> <h2>METAPOST OPTIONS</h2>
<dl> 
<dt><b>-d file</b></dt> 
<dd>Include file content as additional header.  </dd> 
<dt><b>-i file</b></dt> 
<dd>Include file content via \input-command.  </dd> 
<dt><b>-M</b></dt> 
<dd>Multipage mode, generate one figure for each depth.  </dd> 
<dt><b>-o</b></dt> 
<dd>Old mode (no latex).  </dd> 
<dt><b>-p number</b></dt> 
<dd>Adds the line &quot;prologues:=number&quot; to the output.   </dd>
</dl> <h2>PIC OPTIONS</h2>
<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>R</i> (roman), <i>B</i> (bold), <i>I</i> (italic), <i>H</i> (sans serif) or <i>C</i> (typewriter). The default is <i>R</i>.  </dd> 
<dt><b>-p ext</b></dt> 
<dd>Enables the use of certain PIC extensions which are known to work with the groff package; compatibility with DWB PIC is unknown. The extensions enabled by each option are:</dd>
</dl>

<pre><b>arc</b>	Allow ARC_BOX i.e. use rounded corners
<b>line</b>	Use the 'line_thickness' value
<b>fill</b>	Allow ellipses to be filled
<b>all</b>	Use all of the above
<b>psfont</b>	Don't convert PostScript fonts generic type
	(useful for files going to be Ditroff'ed for
	and printed on PS printer). DWB-compatible.
<b>allps</b>	Use all of the above (i.e. &quot;all&quot; + &quot;psfont&quot;)
</pre>
 <h2>PICT2E OPTIONS</h2>
<p>PICT2E is an enhancement to the LaTeX picture environment. It is enabled by inserting &quot;<b>\usepackage{pict2e}</b>&quot; in the document preamble. Depending on the content of the figure, it may be necessary to also include &quot;<b>\usepackage{color}</b>&quot; and &quot;<b>\usepackage{graphics}</b>&quot;. Figures produced with the PICT2E driver can be processed with any LaTeX engine, e.g., LaTeX + dvips, LaTeX + dvipdfm, pdflatex, xelatex, ConTeX, etc. Pattern fills are not supported by the PICT2E output language. The PICT2E driver renders patterns by filling the respective area with the pen-color at 25% intensity, i.e., a 75% tint of the pen-color. The PICT2E driver allows one to choose any font available to the LaTeX engine, including PostScript fonts. TeX an PostScript fonts may appear together in the same document.</p>

<dl> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i>*(1/72) inches.  </dd> 
<dt><b>-C num</b></dt> 
<dd>Do not emit a \color-command for the color number <b>num</b>. (0 = black, 1 = blue, 2 = green - see the color chooser widget in Xfig). By default, <i>fig2dev</i> does not issue a \color-command for objects which have the color set to &quot;Default&quot; in xfig. With this option, the &quot;\color&quot;-command is also omitted for objects having the color <b>num</b>. The color of these objects, as well as of those having the color set to &quot;Default&quot;, is picked up from the including LaTeX-document. <p>The option <b>-C 0</b> is particularly useful. By default, xfig starts with the color set to black. Then, <i>fig2dev</i> emits &quot;\color{black}&quot; commands, and the color-package must be included in the document preamble. For black text and black-and-white drawings, this is superfluous.</p>  </dd> 
<dt><b>-e</b></dt> 
<dd>Do not try to be compatible with epic/eepic. By default, you can include &quot;<b>\usepackage{pict2e, epic, eepic}</b>&quot; (in this order!) in the document preamble and mix LaTeX pictures using the epic/eepic command set and pictures produced with the PICT2E output language within one document. With this option on, epic or eepic pictures can not be mixed with PICT2E-pictures. <p>By default, <i>fig2dev</i> avoids the use of the &quot;\circle&quot; and &quot;\oval&quot;-commands, which are defined by epic, in lieu of the &quot;\circlearc&quot;-command exclusive to pict2e. In addition, line widths are not only set using &quot;\linethickness&quot;, but also with the eepic-command &quot;\allinethickness&quot; (if it is defined).</p>  </dd> 
<dt><b>-F</b></dt> 
<dd>Do not set the font family, series or shape. By default, <i>fig2dev</i> sets the font family, series, shape, font size and baselineskip. With this option on, the text font can be set from the including LaTeX-document, e.g., &quot;<b>\itshape \input{fig1.pict2e}</b>&quot;. See also <b>-o</b> (no font size).  </dd> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>. The string <i>font</i> may be one of <i>rm</i>, <i>bf, </i><i>it</i>, <i>sf</i>, <i>tt</i>, <i>\rmfamily</i>, <i>\bfseries</i>, <i>\itshape</i>, <i>\sffamily</i>, <i>\ttfamily</i>, or one of the 35 standard PostScript font names. The default is <i>\rmfamily</i>.  </dd> 
<dt><b>-i dir</b></dt> 
<dd>Prepend the string <i>dir</i> to graphics files included in the pict2e-picture. For instance, having imported &quot;image.jpg&quot; in xfig, with <b>-i '$HOME/Figures/'</b> the code &quot;\incudegraphics{$HOME/Figures/image.jpg}&quot; will be generated.  </dd> 
<dt><b>-o</b></dt> 
<dd>Do not set the font size or baselineskip. Text will be rendered at the size that is in force where the pict2e-code is inserted into the LaTeX-document, e.g., &quot;<b>\small \input{fig1.pict2e}</b>&quot;. See also <b>-F</b> (no font properties).  </dd> 
<dt><b>-O</b></dt> 
<dd>Do not quote characters special to TeX/LaTeX. Useful to get, e.g., an italic <i>x</i>, not $x$, if it was forgotten to set the text flag &quot;TeX&quot; in xfig. This option effectively sets the &quot;TeX&quot; flag for all text.  </dd> 
<dt><b>-P</b></dt> 
<dd>Pagemode, generate a stand-alone LaTeX-file as <i>out-file</i>. The document produced from the LaTeX-file will have the paper size equal to the figure's bounding box (but see the <b>-b</b> option to add a margin). The generated LaTeX-file calls the package &quot;geometry.sty&quot; to set the paper size.  </dd> 
<dt><b>-R num</b></dt> 
<dd>Replace arrowheads <i>num</i> by LaTeX-arrows (&quot;\vector&quot;). The number of an arrowhead (&quot;Arrow Type&quot; in xfig) can be found by opening the arrow chooser widget in xfig and counting the arrows, starting from 1. For instance, to replace filled triangle arrowheads with LaTeX \vector-commands, use <b>-R 3</b>.  </dd> 
<dt><b>-r</b></dt> 
<dd>Replace all arrows by LaTeX-arrows.  </dd> 
<dt><b>-T</b></dt> 
<dd>Only use TeX fonts, even where PostScript-fonts are specified.  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Write comment lines into the output file, usually naming the type of the object that is drawn.  </dd> 
<dt><b>-w</b></dt> 
<dd>Remove the suffix from included graphics-files. With this option on, <i>fig2dev</i> generates code that contains, e.g., &quot;<b>\includegraphics{fig1}</b>&quot;, instead of &quot;<b>\includegraphics{fig1.eps}</b>&quot;.   </dd>
</dl> <h2>PICTEX OPTIONS</h2>
<p>In order to include PiCTeX pictures into a document, it is necessary to load the PiCTeX macros.</p>
<p>PiCTeX uses TeX integer register arithmetic to generate curves, and so it is very slow. PiCTeX draws curves by <b>\put</b>-ing the <i>psymbol</i> repeatedly, and so requires a large amount of TeX's internal memory, and generates large DVI files. The size of TeX's memory limits the number of plot symbols in a picture. As a result, it is best to use PiCTeX to generate small pictures.</p>

<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i> or <i>tt</i>. The default is <i>rm</i>.  </dd> 
<dt><b>-l dimen</b></dt> 
<dd>Set line thickness to <i>dimen</i>. Default &quot;1pt&quot;.  </dd> 
<dt><b>-p psymbol</b></dt> 
<dd>Set the <i>psymbol</i>. Default &quot;\makebox(0,0)[l]{\tencirc\symbol{'160}}&quot;.  </dd> 
<dt><b>-r</b></dt> 
<dd>Do not allow rotated text. Otherwise, files with PiCTeX macros and rotated text need to be processed with <i>dvips</i>.  </dd>
</dl> <h2>GBX OPTIONS (Gerber, RS-247-X)</h2>
<p>Typically you will wish to set the y scale to -1. See <b>-g</b> for more information.</p>

<dl> 
<dt><b>-d [mm|in]</b></dt> 
<dd>Output dimensions should be assumed to be millimeters (mm) or inches (in). The default is millimeters.  </dd> 
<dt><b>-p [pos|neg]</b></dt> 
<dd>Select the image polarity. For positive images lines drawn in the fig file will generate lines of material. For negative images lines drawn in the fig file will result in removed material. Consider etching a chrome on glass transmission mask. Drawing lines in the fig file and choosing 'neg' will result in these lines being etched through the chrome, leaving transparent lines.  </dd> 
<dt><b>-g &lt;x scale&gt;x&lt;y scale&gt;+&lt;x offset&gt;+&lt;y offset&gt;</b></dt> 
<dd>This controls the geometry of the output, scaling the dimensions as shown and applying the given offset. Typically you will wish to set the y scale to -1, mirroring about the x axis. This is because Gerber assumes the origin to be bottom left, while xfig selects top left.  </dd> 
<dt><b>-f &lt;n digits&gt;.&lt;n digits&gt;</b></dt> 
<dd>This controls the number of digits of precision before and after the implied decimal point. With <b>-f 5.3</b> the following number 12345678 corresponds to 12345.678. Whereas with <b>-f 3.5</b> it corresponds to 123.45678. The default is for 3 places before the decimal point and 5 after. This corresponds, to a range of 0 to 1m in 10 micron increments.  </dd> 
<dt><b>-v</b></dt> 
<dd>Output comments describing the type of objects being output. The text appears as comments starting with ## on each line in the output file.   </dd>
</dl> <h2>POSTSCRIPT, ENCAPSULATED POSTSCRIPT (EPS), and PDF OPTIONS</h2>
<p>With PostScript, xfig can be used to create multiple page figures. Specify the <b>-M</b> option to produce a multi-page output. For posters, add <b>-O</b> to overlap the pages slightly to get around the problem of the unprintable area in most printers, then cut and paste the pages together. Great for text with very big letters.</p>
<p>The EPS driver has the following differences from PostScript: <br/> <br/> o No showpage is generated because the output is meant to be imported into another program or document and not printed <br/> o The landscape/portrait options are ignored <br/> o The centering option is ignored <br/> o The multiple-page option is ignored <br/> o The paper size option is ignored <br/> o The x/y offset options are ignored</p>
<p>The EPS driver has the following two special options:</p>

<dl> 
<dt><b>-B 'Wx [Wy X0 Y0]'</b></dt> 
<dd>This specifies that the bounding box of the EPS file should have the width <i>Wx</i> and the height <i>Wy</i>. Note that it doesn't scale the figure to this size, it merely sets the bounding box. If a value less than or equal to 0 is specified for <i>Wx</i> or <i>Wy</i>, these are set to the width/height respectively of the figure. Origin is relative to screen (0,0) (upper-left). <i>Wx</i>, <i>Wy</i>, <i>X0</i> and <i>Y0</i> are interpreted in centimeters or inches depending on the measure given in the fig-file. Remember to put either quotes (&quot;) or apostrophes (') to group the arguments to <b>-B</b>.  </dd> 
<dt><b>-R 'Wx [Wy X0 Y0]'</b></dt> 
<dd>Same as the <b>-B</b> option except that <i>X0</i> and <i>Y0</i> is relative to the lower left corner of the <b>figure.</b> Remember to put either quotes (&quot;) or apostrophes (') to group the arguments to <b>-R</b>.  </dd>
</dl>
<p>The PDF driver accepts all of the PostScript options, if the <b>-P</b> (pagemode) option is given. In this case, the size of the PDF is the pagesize given in the file or set from the command line via the <b>-z</b> option. Otherwise, if <b>-P</b> is not given, the PDF is cropped to the bounding box of the figure (optionally with a blank border margin set by the <b>-b</b> option), and all of the EPS options are supported.</p>

<p>Text can now include various ISO-character codes above 0x7f, which is useful for language specific characters to be printed directly. Not all ISO-characters are implemented.</p>
<p>Color support: Colored objects created by Fig can be printed on a color postscript printer. There are 32 standard colors: black, yellow, white, gold, five shades of blue, four shades of green, four shades of cyan, four shades of red, five shades of magenta, four shades of brown, and four shades of pink. In addition there may be user-defined colors in the file. See the xfig FORMAT3.2 file for the definition of these colors. On a monochrome printer, colored objects will be mapped into different grayscales by the printer. Filled objects are printed using the given area fill and color. There are 21 &quot;shades&quot; going from black to full saturation of the fill color, and 21 more &quot;tints&quot; from full saturation + 1 to white. In addition, there are 16 patterns such as bricks, diagonal lines, crosshatch, etc.</p>

<dl> 
<dt><b>-A</b></dt> 
<dd>Add an ASCII (EPSI) preview. Not for PDF.  </dd> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i> (1/72 inch).  </dd> 
<dt><b>-C dummy_arg</b></dt> 
<dd>Add a color *binary* TIFF preview for Microsoft products that need a binary preview. See also -T (monochrome preview). A dummy argument must be supplied for historical reasons. Not for PDF output.  </dd> 
<dt><b>-c</b></dt> 
<dd>Center the figure on the page. The centering may not be accurate if there are texts in the <i>fig_file</i> that extends too far to the right of other objects.  </dd> 
<dt><b>-e</b></dt> 
<dd>Put the figure against the edge (not centered) of the page. Not available in EPS.  </dd> 
<dt><b>-F</b></dt> 
<dd>Use correct font sizes (points, 1/72 inch) instead of the traditional size that xfig/fig2dev uses, which is 1/80 inch. The corresponding xfig command-line option is -correct_font_size.  </dd> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of the 35 standard PostScript font names. The default is <i>Times-Roman</i>.  </dd> 
<dt><b>-g color</b></dt> 
<dd>Use <i>color</i> for the background.  </dd> 
<dt><b>-j</b></dt> 
<dd>Enable composite fonts for text objects containing japanese or korean texts. With this option on and if your environment variable LC_CTYPE is set to one of ja_JP.eucJP, ja_JP.EUC, ja_JP, ja_JP.ujis, ja, japanese, ko_KR.eucKR, ko_KR.EUC, ko_KR, ko, or korean, fig2dev will insert a postscript preamble taken from the fig2dev/i18n directory into the output file. Japanese characters written with the Times-Roman font will then be taken from the fonts Ryumin-Light-EUC-H or HeiseiMin-W3-EUC-H, japanese characters written with Times-Bold will be taken from GothicBBB-Medium-EUC-H. For the korean locales, korean characters appearing in text objects for which Times-Roman is selected will be taken from Munhwa-Regular-KSC-EUC-H or HLaTeX-Myoungjo-Regular-KSC-EUC-H. Korean characters in Times-Bold text will be taken from MunhwaGothic-Bold-KSC-EUC-H or HLaTeX-Gothic-Regular-KSC-EUC-H. Ghostscript must be able to find these fonts.  </dd> 
<dt><b>-l dummy_arg</b></dt> 
<dd>Generate figure in landscape mode. The dummy argument is ignored, but must appear on the command line for reasons of compatibility. This option will override the orientation specification in the file (for file versions 3.0 and higher). Not available in EPS.  </dd> 
<dt><b>-M</b></dt> 
<dd>Generate multiple pages if figure exceeds paper size. Not available in EPS.  </dd> 
<dt><b>-N</b></dt> 
<dd>Convert all colors to grayscale.  </dd> 
<dt><b>-n name</b></dt> 
<dd>Set the Title part of the PostScript output to <i>name.</i> This is useful when the input to <i>fig2dev</i> comes from standard input.  </dd> 
<dt><b>-O</b></dt> 
<dd>When used with <b>-M</b>, overlaps the pages slightly to get around the problem of the unprintable area in most printers. Not available in EPS.  </dd> 
<dt><b>-p dummy_arg</b></dt> 
<dd>Generate figure in portrait mode. The dummy argument is ignored, but must appear on the command line for reasons of compatibility. This option will override the orientation specification in the file (for file versions 3.0 and higher). This is the default for Fig files of version 2.1 or lower. Not available in EPS.  </dd> 
<dt><b>-T</b></dt> 
<dd>Add a monochrome *binary* TIFF preview for Microsoft products that need a binary preview. See also <b>-C</b> (color preview). Not available for PDF output.  </dd> 
<dt><b>-x offset</b></dt> 
<dd>Shift the figure in the X direction by <i>offset</i> PostScript points (1/72 inch). A negative value shifts the figure to the left and a positive value to the right. Not available in EPS.  </dd> 
<dt><b>-y offset</b></dt> 
<dd>Shift the figure in the Y direction by <i>offset</i> points (1/72 inch). A negative value shifts the figure up and a positive value down. Not available in EPS.  </dd> 
<dt><b>-z papersize</b></dt> 
<dd>Set the papersize. Not available in EPS. <br/> Available paper sizes are: <br/> <br/> <table> <tr> <td><i>Letter</i></td> <td>(8.5&quot; x 11&quot; also <i>A</i>),</td> </tr> <tr> <td><i>Legal</i></td> <td>( 11&quot; x 14&quot;)</td> </tr> <tr> <td><i>Ledger</i></td> <td>( 11&quot; x 17&quot;),</td> </tr> <tr> <td><i>Tabloid</i></td> <td>( 17&quot; x 11&quot;, really <i>Ledger</i> in Landscape mode),</td> </tr> <tr> <td><i>A</i></td> <td>(8.5&quot; x 11&quot; also <i>Letter</i>),</td> </tr> <tr> <td><i>B</i></td> <td>( 11&quot; x 17&quot; also <i>Ledger</i>),</td> </tr> <tr> <td><i>C</i></td> <td>( 17&quot; x 22&quot;),</td> </tr> <tr> <td><i>D</i></td> <td>( 22&quot; x 34&quot;),</td> </tr> <tr> <td><i>E</i></td> <td>( 34&quot; x 44&quot;),</td> </tr> <tr> <td><i>A9</i></td> <td>( 37 mm x 52 mm),</td> </tr> <tr> <td><i>A8</i></td> <td>( 52 mm x 74 mm),</td> </tr> <tr> <td><i>A7</i></td> <td>( 74 mm x 105 mm),</td> </tr> <tr> <td><i>A6</i></td> <td>(105 mm x 148 mm),</td> </tr> <tr> <td><i>A5</i></td> <td>(148 mm x 210 mm),</td> </tr> <tr> <td><i>A4</i></td> <td>(210 mm x 297 mm),</td> </tr> <tr> <td><i>A3</i></td> <td>(297 mm x 420 mm),</td> </tr> <tr> <td><i>A2</i></td> <td>(420 mm x 594 mm),</td> </tr> <tr> <td><i>A1</i></td> <td>(594 mm x 841 mm),</td> </tr> <tr> <td><i>A0</i></td> <td>(841 mm x1189 mm),</td> </tr> <tr> <td><i>B10</i></td> <td>( 32 mm x 45 mm),</td> </tr> <tr> <td><i>B9</i></td> <td>( 45 mm x 64 mm),</td> </tr> <tr> <td><i>B8</i></td> <td>( 64 mm x 91 mm),</td> </tr> <tr> <td><i>B7</i></td> <td>( 91 mm x 128 mm),</td> </tr> <tr> <td><i>B6</i></td> <td>(128 mm x 182 mm),</td> </tr> <tr> <td><i>B5</i></td> <td>(182 mm x 257 mm),</td> </tr> <tr> <td><i>B4</i></td> <td>(257 mm x 364 mm),</td> </tr> <tr> <td><i>B3</i></td> <td>(364 mm x 515 mm),</td> </tr> <tr> <td><i>B2</i></td> <td>(515 mm x 728 mm),</td> </tr> <tr> <td><i>B1</i></td> <td>(728 mm x1030 mm),</td> </tr> <tr> <td><i>B0</i></td> <td>(1030mm x1456 mm).</td> </tr> </table></dd>
</dl> <h2>PSTEX and PDFTEX OPTIONS</h2>
<p>The <b>pstex</b> and <b>pdftex</b> languages are a variant of <b>ps</b> which suppress text that has the text flag &quot;TeX Text&quot; set. The <b>pstex_t</b> and <b>pdftex_t</b> languages have the complementary behavior: they generate only the text that has the &quot;Tex Text&quot; flag set and the commands necessary to position this text. They also generate the commands necessary to overlay the PostScript or PDF file generated using <b>pstex</b>/<b>pdftex</b>. These two drivers can be used to generate a figure which combines the flexibility of PostScript graphics with LaTeX text formatting of text flagged as &quot;TeX Text&quot;.</p>
<p>The pstex and pdftex drivers accept the same options that the EPS driver accepts.</p>

<dl> 
<dt><b>-n name</b></dt> 
<dd>Set the Title part of the PostScript output to <i>name.</i> This is useful when the input to <i>fig2dev</i> comes from standard input.  </dd>
</dl> <h2>PSTEX_T and PDFTEX_T OPTIONS</h2>
<p>The <b>pstex_t</b> and <b>pdftex_t</b> languages produce only the text flagged with the &quot;TeX Text&quot; flag, the commands necessary to position this text, and the commands necessary to overlay the PostScript or PDF file generated using <b>pstex</b> or <b>pdftex</b> (see above).</p>

<dl> 
<dt><b>-F</b></dt> 
<dd>Don't set the font face, series, and style; only set it's size and the baselineskip. By default, fig2dev sets all 5 font parameters when it puts some text. The disadvantage is that you can't set the font from your LaTeX document. With this option on, you can set the font from your LaTeX document (like &quot;<b>\sfshape \input picture.eepic</b>&quot;).  </dd> 
<dt><b>-p file</b></dt> 
<dd>specifies the name of the PostScript file to be overlaid. If not set or its value is null then no PS file will be inserted.   </dd>
</dl> <h2>PSTricks OPTIONS</h2>
<p>The <b>PSTricks</b> driver provides full <b>LaTeX</b> text and math formatting for XFig drawings without overlaying separate outputs as in the <b>PSTEX</b> methods. The output matches the quality of output of the PostScript driver except for text, where the <b>Latex</b> font selection mechanism is used as for other <i>fig2dev</i> LaTeX drivers. In addition, text is rendered black, although font color-changing <b>LaTex</b> code can be embedded in the drawing. The generated PSTricks code is meant to be readable. Each command stands alone, not relying on global option state variables. Thus the user can easily use XFig to rough out a PSTricks drawing, then finish by hand editing.</p>
<p>To use the driver's output, give the command &quot;<b>\usepackage{pstricks}</b>&quot; in your document preamble. The <b>graphicx</b> and <b>pstricks-add</b> packages may also be required. The former is used for bitmap graphics and the second for complex line styles and/or hollow PSTricks arrows (with the -R 1 option). The driver will tell you which packages are needed. In the document body, include the figure with &quot;<b>\input{pstfile}</b>&quot; where <b>pstfile.tex</b> is the output file. Use the <b>XFig TeX text</b> flag to have text passed as-is to LaTeX. For non-TeX text, the same mechanism as the LaTeX and epic driver mechanism is used to match font specs, but this is imprecise.</p>

<dl> 
<dt><b>Known bugs and limitations.</b></dt> 
<dd>PSTricks support for join styles is version dependent. Raw postscript is inserted with &quot;<b>\pstVerb</b>&quot; for old versions when other than angle joins are needed. The <b>-t</b> option controls this behavior. PSTricks does not support rotated ellipses directly, so a <b>rput</b> command is emitted that rotates and locates a horizontal ellipse. This makes a problem with hatch patterns, which are moved and rotated along with the ellipse. Hatch rotation is fixed by a counter-rotation, but the origin is not adjusted, so registration with adjacent hatch patterns will be incorrect. Flipped bitmap graphics use an undocumented feature of the <b>graphicx</b> package: a negative height flips the image vertically. This appears to work reliably. However, you may want to flip graphics with another program before including them in <b>Xfig</b> drawings just to be sure. With the <b>-p</b> option, the driver attempts to convert non-EPS pictures to EPS with the TeX distribution's <b>bmeps</b> program, but <b>bmeps</b> does not know about very many file formats including <b>gif</b>.  </dd> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i> or <i>tt</i>. The default is <i>rm</i>.  </dd> 
<dt><b>-G dummy_arg</b></dt> 
<dd>Draws a standard PSTricks grid in light gray, ignoring the size parameters, numbered in PSTricks units.  </dd> 
<dt><b>-l weight</b></dt> 
<dd>Sets a line weight factor that is multiplied by the actual Fig line width. The default value 0.5 roughly matches the output of the PS driver.  </dd> 
<dt><b>-n 0|1|2|3</b></dt> 
<dd>Sets environment type. Default 0 creates a <b>\picture</b> environment with bounding box exactly enclosing the picture (but see <b>-x</b> and <b>-y</b> ). A 1 emits bare PSTricks commands with no environment at all, which can be used with <b>\input{commands}</b> inside an existing <b>\pspicture</b>. A 2 emits a complete LaTeX document. A 3 also emits a complete LaTeX document but attempts to set the PSTricks unit to fit a 7.5 by 10 inch (portrait aspect) box.  </dd> 
<dt><b>-P</b></dt> 
<dd>Shorthand for <b>-n 3</b>.  </dd> 
<dt><b>-p dir</b></dt> 
<dd>Attempts to run the <b>bmeps</b> program to translate picture files to EPS, which is required by PSTricks. The translated files go in <i>dir</i> , which must already exist (the driver will not create it). Moreover, (BIG CAVEAT HERE) the driver overwrites files with impunity in this directory! Don't put your stuff here. The <b>includegraphics</b> commands in the output file refer to this directory. Even if the -p option is not used, <b>includegraphics</b> commands follow this convention with the default directory <i>./eps .</i> In this case, the user must do the conversions independently. The <b>bmeps</b> program is part of the standard TeX distribution. It converts the following formats to EPS: <b>png jpg pnm tif.</b> You can see the bmeps command with the <b>-v</b> option.  </dd> 
<dt><b>-R 0|1|2</b></dt> 
<dd>Sets arrow style. With the default style 0, Fig arrows are converted to lines and polygons. With style 1, the Fig arrowhead dimensions are converted to PSTricks arrowhead dimensions and PSTricks arrowhead options are emitted. Hollow arrows will require the additional package <b>pstricks-add</b>. With style 2, PSTricks arrowhead options are emitted with no dimensions at all, and arrowhead size may be controlled globally with <b>psset</b>.  </dd> 
<dt><b>-S scale</b></dt> 
<dd>Scales the image according to the same convention as the EPIC driver, i.e., to size <i>scale</i>/12.  </dd> 
<dt><b>-t version</b></dt> 
<dd>Provides the driver with PSTricks version number so output can match expected LaTeX input.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose warnings and extra comments in the output file. Information provided includes font substitution details, the <b>bmeps</b> commands used for picture conversion, if any, and one comment per Fig object in the output.  </dd> 
<dt><b>-x marginsize</b></dt> 
<dd>Adds <i>marginsize</i> on the left and right of the <b>PStricks</b> bounding box. By default, the box exactly encloses the image.  </dd> 
<dt><b>-y marginsize</b></dt> 
<dd>Adds <i>marginsize</i> on the top and bottom of the <b>PStricks</b> bounding box. By default, the box exactly encloses the image.   </dd> 
<dt><b>-z 0|1|2</b></dt> 
<dd>Sets font handling option. Default option 0 attempts to honor Fig font names and sizes, finding the best match with a standard LaTeX font. Option 1 sets LaTeX font size only. Option 2 issues no font commands at all.   </dd>
</dl> <h2>TEXTYL OPTIONS</h2>
<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>, where <i>font</i> is one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i> or <i>tt</i>. The default is <i>rm</i>.  </dd> 
<dt><b>-l lwidth</b></dt> 
<dd>Set the line thickness. <i>lwidth</i> must be a value between 1 and 12.  </dd>
</dl> <h2>TIKZ OPTIONS</h2>
<p>TIKZ is a powerful frontend to the Portable Graphics Format (PGF) for TeX/LaTeX. To use figures created by the TIKZ driver in a LaTeX document, use &quot;<b>\usepackage{tikz}</b>&quot; and, depending on the contents of your figure, &quot;<b>\usetikzlibrary{arrows.meta, bending}</b>&quot; and &quot;<b>\usetikzlibrary{patterns}</b>&quot; in the document preamble. Simply \input or copy the output file into the TeX-document. TIKZ files produced by <i>fig2dev</i> may be included into a plain TeX document. However, the stand-alone file produced with the <b>-P</b> option must be processed with a LaTeX-engine. In addition, font-commands may require a LaTeX engine.</p>

<dl> 
<dt><b>-b borderwidth</b></dt> 
<dd>Make blank border around figure of width <i>borderwidth</i>*(1/72) inches.  </dd> 
<dt><b>-C num</b></dt> 
<dd>Do not emit a \color-command for the color number <b>num</b>. (0 = black, 1 = blue, 2 = green - see the color chooser widget in Xfig). By default, <i>fig2dev</i> does not issue a \color-command for objects which have the color set to &quot;Default&quot; in xfig. With this option, the &quot;\color&quot;-command is also omitted for objects having the color <b>num</b>. The color of these objects, as well as of those having the color set to &quot;Default&quot;, is picked up from the including document.  </dd> 
<dt><b>-F</b></dt> 
<dd>Do not set the font family, series or shape. By default, <i>fig2dev</i> sets the font family, series, shape, font size and baselineskip. As a side effect, this requires the New Font Selection Scheme (NFSS) of LaTeX. With this option on, the text font can be set from the including document, which may be TeX or LaTeX. See also <b>-o</b> (no font size).  </dd> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>. The string <i>font</i> may be one of <i>rm</i>, <i>bf, </i><i>it</i>, <i>sf</i>, <i>tt</i>, <i>\rmfamily</i>, <i>\bfseries</i>, <i>\itshape</i>, <i>\sffamily</i>, <i>\ttfamily</i>, or one of the 35 standard PostScript font names. The default is <i>\rmfamily</i>.  </dd> 
<dt><b>-i dir</b></dt> 
<dd>Prepend the string <i>dir</i> to graphics files included in the tikz-picture. For instance, having imported &quot;image.jpg&quot; in xfig, with <b>- i '$HOME/Figures/'</b> the code &quot;\pgfimage[width=..., height=...]{$HOME/Figures/image.jpg}&quot; will be generated.  </dd> 
<dt><b>-O</b></dt> 
<dd>Do not quote characters special to TeX/LaTeX. Useful to get, e.g., an italic <i>x</i>, not $x$, if it was forgotten to set the text-flag &quot;TeX&quot; in xfig. This option effectively sets the &quot;TeX&quot; flag for all text.  </dd> 
<dt><b>-o</b></dt> 
<dd>Do not set the font size or baselineskip. Text will be rendered at the size that is in force where the tikz-code is inserted into the document, e.g., &quot;<b>\small\input fig1.tikz</b>&quot;. See also <b>-F</b> (no font properties).  </dd> 
<dt><b>-P</b></dt> 
<dd>Pagemode, generate a stand-alone LaTeX-file as <i>out-file</i>. Run <i>out-file</i> through LaTeX to generate a pdf or eps of the figure. The document produced from <i>out-file</i> will have the paper size equal to the figure's bounding box (but see the <b>-b</b> option to add a margin). The package &quot;geometry.sty&quot; is used in <i>out-file</i> to set the paper size.  </dd> 
<dt><b>-T</b></dt> 
<dd>Only use TeX fonts, even where PostScript-fonts are specified.  </dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. Write comment lines into the output file, usually naming the type of the object that is drawn.  </dd> 
<dt><b>-W</b></dt> 
<dd>Do not emit code at the beginning of the file that allows one to set the figure width or height from the including TeX document. Otherwise, e.g., &quot;<b>\newdimen\XFigwidth\XFigwidth=\linewidth</b>&quot; would scale the following figures to the line width.  </dd> 
<dt><b>-w</b></dt> 
<dd>Remove the suffix from included graphics-files. With this option on, <i>fig2dev</i> generates code that contains, e.g., &quot;<b>\pgfimage{fig1}</b>&quot; instead of &quot;<b>\pgfimage{fig1.pdf}</b>&quot;.  </dd>
</dl> <h2>TK and PTK OPTIONS (tcl/tk and Perl/tk)</h2>
<p>Arc-boxes are not supported for the tk output language, and only X bitmap pictures are supported because of the canvas limitation in tk. <br/> Picture objects are not scaled with the magnification factor for tk output. <br/> Because tk scales canvas items according to the X display resolution, polygons, lines, etc. may be scaled differently than imported pictures (bitmaps) which aren't scaled at all.</p>

<dl> 
<dt><b>-g color</b></dt> 
<dd>Use <i>color</i> for the background.  </dd> 
<dt><b>-l dummy_arg</b></dt> 
<dd>Generate figure in landscape mode. The dummy argument is ignored, but must appear on the command line for reasons of compatibility. This option will override the orientation specification in the file (for file versions 3.0 and higher).  </dd> 
<dt><b>-p dummy_arg</b></dt> 
<dd>Generate figure in portrait mode. The dummy argument is ignored, but must appear on the command line for reasons of compatibility. This option will override the orientation specification in the file (for file versions 3.0 and higher). This is the default for Fig files of version 2.1 or lower.  </dd> 
<dt><b>-P</b></dt> 
<dd>Generate canvas of full page size instead of using the bounding box of the figure's objects. The default is to use only the bounding box.  </dd> 
<dt><b>-w</b></dt> 
<dd>Wrap the figure with code in order to generate a complete perl file. That is, you can do <b>fig2dev -L ptk -w f.fig f.pl; perl f.pl</b> and a widget pops up that shows the graphics contained in f.pl. Only available for ptk output.  </dd> 
<dt><b>-z papersize</b></dt> 
<dd>Set the paper size. See the POSTSCRIPT OPTIONS for available paper sizes. This is only used when the <b>-P</b> option (use full page) is used.   </dd>
</dl> <h2>TPIC OPTIONS</h2>
<dl> 
<dt><b>-f font</b></dt> 
<dd>Set the default font used for text objects to <i>font</i>. The default is <i>rm</i>. The string <i>font</i> can be one of <i>rm</i>, <i>bf</i>, <i>it</i>, <i>sf</i>, <i>tt</i>, <i>avant</i>, <i>avantcsc</i>, <i>avantd</i>, <i>avantdi</i>, <i>avanti</i>, <i>bookd</i>, <i>bookdi</i>, <i>bookl</i>, <i>booklcsc</i>, <i>bookli</i>, <i>chanc</i>, <i>cour</i>, <i>courb</i>, <i>courbi</i>, <i>couri</i>, <i>helv</i>, <i>helvb</i>, <i>helvbi</i>, <i>helvc</i>, <i>helvcb</i>, <i>helvcbi</i>, <i>helvci</i>, <i>helvcsc</i>, <i>helvi</i>, <i>pal</i>, <i>palb</i>, <i>palbi</i>, <i>palbu</i>, <i>palc</i>, <i>palcsc</i>, <i>pali</i>, <i>palsl</i>, <i>palu</i>, <i>palx</i>, <i>times</i>, <i>timesb</i>, <i>timesbi</i>, <i>timesc</i>, <i>timescsc</i>, <i>timesi</i>, <i>timessl</i> or <i>timesx</i>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xfig/">xfig</a></b>(1), <b><a href="/docs/linux/man/1-pic/">pic</a></b>(1), <b>pic2fig</b>(1), <b><a href="/docs/linux/man/1-transfig/">transfig</a></b>(1)</p>

 <h2>BUGS and RESTRICTIONS</h2>
<p>Please send bug reports, fixes, new features etc. to: <br/> thomas.loimer@tuwien.ac.at</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991 Micah Beck <br/> Parts Copyright (c) 1985-1988 Supoj Sutantavibul <br/> Parts Copyright (c) 1989-2015 Brian V. Smith <br/> Parts Copyright (c) 2015-2018 by Thomas Loimer</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. The authors make no representations about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>THE AUTHORS DISCLAIM ALL WARRANTIES WITH REGARD TO THIS SOFTWARE, INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS, IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY SPECIAL, INDIRECT OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.</p>

 <h2>AUTHORS</h2>
<p>Micah Beck <br/> Cornell University <br/> Sept 28 1990</p>
<p>and Frank Schmuck (then of Cornell University) <br/> and Conrad Kwok (then of U.C. Davis).</p>
<p>Drivers contributed by <br/> Jose Alberto Fernandez R. (U. of Maryland) <br/> and Gary Beihl (MCC)</p>
<p>Color support, ISO-character encoding and poster support by <br/> Herbert Bauer (heb@regent.e-technik.tu-muenchen.de)</p>
<p>Modified from f2p (fig to PIC), by the author of Fig <br/> Supoj Sutanthavibul (supoj@sally.utexas.edu) <br/> University of Texas at Austin.</p>
<p>MetaFont driver by <br/> Anthony Starks (ajs@merck.com)</p>
<p>X-splines code by <br/> Carole Blanc (blanc@labri.u-bordeaux.fr) <br/> Christophe Schlick (schlick@labri.u-bordeaux.fr) <br/> The initial implementation was done by C. Feuille, S. Grobois, L. Maziere and L. Minihot as a student practice (Universite Bordeaux, France).</p>
<p>Japanese text support for LaTeX output written by T. Sato (VEF00200@niftyserve.or.jp)</p>
<p>The tk driver was written by <br/> Mike Markowski (mm@udel.edu) with a little touch-up by Brian Smith</p>
<p>The CGM driver (Computer Graphics Metafile) was written by <br/> Philippe Bekaert (Philippe.Bekaert@cs.kuleuven.ac.be)</p>
<p>The EMF driver (Enhanced Metafile) was written by <br/> Michael Schrick (m_schrick@hotmail.com)</p>
<p>The GBX (Gerber) driver was written by <br/> Edward Grace (ej.grace@imperial.ac.uk).</p>
