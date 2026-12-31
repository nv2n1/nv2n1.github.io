---

title: "plot(1)"
name: "plot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plot/"
description: "plot – translate GNU metafiles to other graphics formats"
---

<p>plot – translate GNU metafiles to other graphics formats</p> <h2>SYNOPSIS</h2>
<pre><code>plot [ options ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>plot</b> translates files in GNU metafile format to other graphics formats, or displays them on an X Window System display. GNU metafile format is a device-independent format for the storage of graphic data. It is the default output format of the programs <b>graph</b>(1), <b>pic2plot</b>(1), <b><a href="/docs/linux/man/1-tek2plot/">tek2plot</a></b>(1), and <b><a href="/docs/linux/man/1-plotfont/">plotfont</a></b>(1), and is further documented in <b>plot</b>(5), since it is an enhanced version of the traditional <b>plot</b>(5) format found on non-GNU systems. It can also be produced by the GNU libplot 2-D graphics export library (see <b>plot</b>(3)).</p>
<p>The output format is specified with the <b>-T</b> option. The possible output formats and display types are the same as those supported by <b>graph</b>(1), <b><a href="/docs/linux/man/1-plotfont/">plotfont</a></b>(1), <b>pic2plot</b>(1), and <b><a href="/docs/linux/man/1-tek2plot/">tek2plot</a></b>(1). If an output file is produced, it is written to standard output.</p>
<p>Options and file names may be interspersed on the command line, but the options are processed before the file names are read. If <b>--</b> is seen, it is interpreted as the end of the options. If no file names are specified, or the file name <b>-</b> is encountered, the standard input is read.</p> <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-T</b><i> type</i></dt> 
<dd></dd> 
<dt><b>--output-format</b><i> type</i></dt> 
<dd>Select <i>type</i> as the output format. It may be &quot;X&quot;, &quot;png&quot;, &quot;pnm&quot;, &quot;gif&quot;, &quot;svg&quot;, &quot;ai&quot;, &quot;ps&quot;, &quot;cgm&quot;, &quot;fig&quot;, &quot;pcl&quot;, &quot;hpgl&quot;, &quot;regis&quot;, &quot;tek&quot;, or &quot;meta&quot; (the default). These refer respectively to the X Window System, PNG (Portable Network Graphics) format, portable anymap format (PBM/PGM/PPM), a pseudo-GIF format that does not use LZW encoding, the new XML-based Scalable Vector Graphics format, the format used by Adobe Illustrator, Postscript or Encapsulated Postscript (EPS) that can be edited with <b>idraw</b>(1), CGM format (by default, confirming to the WebCGM profile), the format used by the <b><a href="/docs/linux/man/1-xfig/">xfig</a></b>(1) drawing editor, the Hewlett-Packard PCL 5 printer language, the Hewlett-Packard Graphics Language, ReGIS graphics format (which can be displayed by the <b>dxterm</b>(1) terminal emulator or by a VT330 or VT340 terminal), Tektronix format (which can be displayed by the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) terminal emulator), and device-independent GNU metafile format itself. Unless <i>type</i> is &quot;X&quot;, an output file is produced and written to standard output.</dd>
<dd>Omitting the <b>-T</b> option is equivalent to specifying <b>-T meta</b>. Translating from metafile format to itself is occasionally useful, since there are two versions of metafile format (see the <b>-O</b> option below).</dd> 
 
<dd>A listing of the fonts available in any specified output format may be obtained with the <b>--help-fonts</b> option (see below). If a requested font is unavailable, a default font will be substituted. The default font is &quot;Helvetica&quot; for &quot;X&quot;, &quot;svg&quot;, &quot;ai&quot;, &quot;ps&quot;, &quot;cgm&quot;, and &quot;fig&quot;, &quot;Univers&quot; for &quot;pcl&quot;, and &quot;HersheySerif&quot; for &quot;png&quot;, &quot;pnm&quot;, &quot;gif&quot;, &quot;hpgl&quot;, &quot;regis&quot;, &quot;tek&quot;, and &quot;meta&quot;.</dd></dl>
<dl> 
<dt><b>-p</b><i> n</i></dt> 
<dd></dd> 
<dt><b>--page-number</b><i> n</i></dt> 
<dd>Output only page number <i>n</i>, within the metafile or sequence of metafiles that is being translated.</dd>
<dd>Metafiles may consist of one or more pages, numbered beginning with 1. Also, each page may contain multiple `frames'. <b>plot -T X</b>, <b>plot -T regis</b>, and <b>plot -T tek</b>, which plot in real time, will separate successive frames by screen erasures. <b>plot -T png</b>, <b>plot -T pnm</b>, <b>plot -T gif</b>, <b>plot -T svg</b>, <b>plot -T ai</b>, <b>plot -T ps</b>, <b>plot -T cgm</b>, <b>plot -T fig</b>, <b>plot -T pcl</b>, and <b>plot -T hpgl</b>, which do not plot in real time, will output only the last frame of any multi-frame page.</dd> 
 
<dd>The default behavior, if <b>-p</b> is not used, is to output all pages. For example, <b>plot -T X</b> displays each page in its own X window. If the <b>-T png</b>, <b>-T pnm</b>, <b>-T gif</b>, <b>-T ai</b>, or <b>-T fig</b> option is used, the default behavior is to output only the first nonempty page, since files in those output formats contain only a single page of graphics.</dd> 
 
<dd>Metafiles produced by <b>graph</b>(1) and <b><a href="/docs/linux/man/1-plotfont/">plotfont</a></b>(1) contain only a single page (page #1), which consists of two frames: an empty frame to clear the display, and a second frame that contains the graphics.</dd></dl>
<dl> 
<dt><b>-s</b></dt> 
<dd></dd> 
<dt><b>--merge-pages</b></dt> 
<dd>Merge all displayed pages into a single page, and also merge all `frames'.</dd>
<dd>This option is useful when merging together single-page plots from different sources. For example, it can be used to merge together plots obtained from separate invocations of <b>graph</b>(1).</dd></dl>
<dl> 
<dt><b>--bitmap-size</b><i> bitmap_size</i></dt> 
<dd>Set the size of the graphics display in which the plot will be drawn, in terms of pixels, to be <i>bitmap_size</i>. The default is &quot;570x570&quot;. This is relevant only to <b>plot -T X</b>, <b>plot -T png</b>, <b>plot -T pnm</b>, and <b>plot -T gif</b>, all of which produce bitmaps. If you choose a rectangular (non-square) window size, the fonts in the plot will be scaled anisotropically, i.e., by different factors in the horizontal and vertical directions. For <b>plot -T X</b>, this requires an X11R6 display. Any font that cannot be scaled in this way will be replaced by a default scalable font, such as the vector font &quot;HersheySerif&quot;.</dd>
<dd>The environment variable <b>BITMAPSIZE </b> can equally well be used to specify the window size. For backward compatibility, the X resource <b>Xplot.geometry</b> may be used instead.</dd></dl>
<dl> 
<dt><b>--emulate-color</b><i> option</i></dt> 
<dd>If <i>option</i> is <i>yes</i>, replace each color in the output by an appropriate shade of gray. This is seldom useful, except when using <b>plot -T pcl</b> to prepare output for a PCL 5 device. (Many monochrome PCL 5 devices, such as monochrome LaserJets, do a poor job of emulating color on their own.) You may equally well request color emulation by setting the environment variable <b>EMULATE_COLOR </b> to &quot;yes&quot;.</dd> 
<dt><b>--max-line-length</b><i> max_line_length</i></dt> 
<dd>Set the maximum number of points that a polygonal line may contain, before it is flushed out, to be <i>max_line_length</i>. If this flushing occurs, the polygonal line will be split into two or more sub-lines, though the splitting should not be noticeable. The default value of <i>max_line_length</i> is 500.</dd>
<dd>The reason for splitting long polygonal lines is that some display devices (e.g., old Postscript printers and pen HP-GL plotters) have limited buffer sizes. The environment variable <b>MAX_LINE_LENGTH </b> can also be used to specify the maximum line length.</dd></dl>
<dl> 
<dt><b>--page-size</b><i> pagesize</i></dt> 
<dd>Set the size of the page on which the plot will be positioned. This is relevant only to <b>plot -T svg</b>, <b>plot -T ai</b>, <b>plot -T ps</b>, <b>plot -T cgm</b>, <b>plot -T fig</b>, <b>plot -T pcl</b>, and <b>plot -T hpgl</b>. The default is &quot;letter&quot;, which means an 8.5 inch by 11 inch page. Any ISO page size in the range &quot;a0&quot;...&quot;a4&quot; or ANSI page size in the range &quot;a&quot;...&quot;e&quot; may be specified (&quot;letter&quot; is an alias for &quot;a&quot; and &quot;tabloid&quot; is an alias for &quot;b&quot;). &quot;legal&quot; and &quot;ledger&quot; are recognized page sizes also. The environment variable <b>PAGESIZE </b> can equally well be used to specify the page size.</dd>
<dd>The graphics display in which the plot is drawn will, by default, be a square region that occupies nearly the full width of the specified page. An alternative size for the graphics display can be specified. For example, the page size could be specified as &quot;letter,xsize=4in,ysize=6in&quot;, or &quot;a4,xsize=5.0cm,ysize=100mm&quot;. For all of the above except <b>plot -T hpgl</b>, the graphics display will, by default, be centered on the page. For all of the above except <b>plot -T svg</b> and <b>plot -T cgm</b>, the graphics display may be repositioned manually, by specifying the location of its lower left corner, relative to the lower left corner of the page. For example, the page size could be specified as &quot;letter,xorigin=2in,yorigin=3in&quot;, or &quot;a4,xorigin=0.5cm,yorigin=0.5cm&quot;. It is also possible to specify an offset vector. For example, the page size could be specified as &quot;letter,xoffset=1in&quot;, or &quot;letter,xoffset=1in,yoffset=1.2in&quot;, or &quot;a4,yoffset=-1cm&quot;. In SVG format and WebCGM format it is possible to specify the size of the graphics display, but not its position.</dd></dl>
<dl> 
<dt><b>--rotation</b><i> angle</i></dt> 
<dd>Rotate the graphics display by <i>angle</i> degrees. Recognized values are &quot;0&quot;, &quot;90&quot;, &quot;180&quot;, and &quot;270&quot;. &quot;no&quot; and &quot;yes&quot; are equivalent to &quot;0&quot; and &quot;90&quot;, respectively. The environment variable <b>ROTATION </b> can also be used to specify a rotation angle.</dd>
</dl> <h3>Parameter Initialization Options</h3>
<p>The following options set the initial values of drawing parameters. However, all of these may be overridden by directives in a metafile. In fact, these options are useful primarily when plotting old metafiles in the traditional (pre-GNU) <b>plot</b>(5) format, which did not support such directives.</p>
<dl> 
<dt><b>--bg-color</b><i> name</i></dt> 
<dd>Set the color initially used for the background to be <i>name</i>. This is relevant only to <b>plot -T X</b>, <b>plot -T png</b>, <b>plot -T pnm</b>, <b>plot -T gif</b>, <b>plot -T svg</b>, <b>plot -T cgm</b>, and <b>plot -T regis</b>. An unrecognized name sets the color to the default, which is &quot;white&quot;. The environment variable <b>BG_COLOR </b> can equally well be used to specify the background color.</dd>
<dd>If the <b>-T png</b> or <b>-T gif</b> option is used, a transparent PNG file or a transparent pseudo-GIF, respectively, may be produced by setting the <b>TRANSPARENT_COLOR </b> environment variable to the name of the background color. If the <b>-T svg</b> or <b>-T cgm</b> option is used, an output file without a background may be produced by setting the background color to &quot;none&quot;.</dd></dl>
<dl> 
<dt><b>-f</b><i> size</i></dt> 
<dd></dd> 
<dt><b>--font-size</b><i> size</i></dt> 
<dd>Set the size of the font initially used for rendering text, as a fraction of the width of the graphics display, to be <i>size</i>. The default is 0.0525.</dd> 
<dt><b>-F</b><i> name</i></dt> 
<dd></dd> 
<dt><b>--font-name</b><i> name</i></dt> 
<dd>Set the font initially used for text to be <i>name</i>. Font names are case-insensitive. If the specified font is not available, the default font will be used. Which fonts are available, and the default font, depend on which <b>-T</b> option is specified (see above). A list of available fonts can be obtained with the <b>--help-fonts</b> option (see below).</dd> 
<dt><b>-W</b><i> line_width</i></dt> 
<dd></dd> 
<dt><b>--line-width</b><i> line_width</i></dt> 
<dd>Set the initial width of lines, as a fraction of the width of the display, to be <i>line_width</i>. A negative value means that a default value should be used. This value is format-dependent. The interpretation of zero line width is also format-dependent (in some output formats, a zero-width line is the thinnest line that can be drawn; in others, a zero-width line is invisible).</dd> 
<dt><b>--pen-color</b><i> name</i></dt> 
<dd>Set the initial pen color to be <i>name</i>. An unrecognized name sets the pen color to the default, which is &quot;black&quot;.</dd>
</dl> <h3>Options for Metafile Output</h3>
<p>The following option is relevant only if the <b>-T</b> option is omitted or if <b>-T meta</b> is used. In this case the output of <b>plot</b>, like the input, will be in GNU graphics metafile format.</p>
<dl> 
<dt><b>-O</b></dt> 
<dd></dd> 
<dt><b>--portable-output</b></dt> 
<dd>Output the portable (human-readable) version of GNU metafile format, rather than the binary version (the default). The format of the binary version is machine-dependent.</dd>
</dl> <h3>Options for Backward Compatibility</h3>
<p>By default, <b>plot</b> assumes that its input file(s) are in either the binary version or the portable version of GNU metafile format. You may specify that the input is, instead, in the traditional Unix (pre-GNU) graphics metafile format, which is documented in <b>plot</b>(5). The traditional graphics metafile format was produced by pre-GNU versions of <b>graph</b>(1).</p>
<dl> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--high-byte-first-input</b></dt> 
<dd>Input file(s) are assumed to be in the binary, `high byte first' version of traditional metafile format. This variant is uncommon.</dd> 
<dt><b>-l</b></dt> 
<dd></dd> 
<dt><b>--low-byte-first-input</b></dt> 
<dd>Input file(s) are assumed to be in the binary, `low byte first' version of traditional metafile format. This variant is the most common.</dd> 
<dt><b>-A</b></dt> 
<dd></dd> 
<dt><b>--ascii-input</b></dt> 
<dd>Input file(s) are assumed to be in the <small>ASCII</small> (human-readable) variant of traditional metafile format. On some older Unix systems, this variant was produced by <b>plottoa</b>(1).</dd>
</dl> <h3>Informational Options</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a list of command-line options, and exit.</dd> 
<dt><b>--help-fonts</b></dt> 
<dd>Print a table of available fonts, and exit. The table will depend on which output format is specified with the <b>-T</b> option. <b>plot -T X</b>, <b>plot -T svg</b>, <b>plot -T ai</b>, <b>plot -T ps</b>, <b>plot -T cgm</b>, and <b>plot -T fig</b> each support the 35 standard Postscript fonts. <b>plot -T svg</b>, <b>plot -T pcl</b>, and <b>plot -T hpgl</b> support the 45 standard PCL 5 fonts, and the latter two support a number of Hewlett-Packard vector fonts. All seven support a set of 22 Hershey vector fonts, as do <b>plot -T png</b>, <b>plot -T pnm</b>, <b>plot -T gif</b>, <b>plot -T regis</b>, and <b>plot -T tek</b>. <b>plot</b> without a <b>-T</b> option in principle supports any of these fonts, since its output must be translated to other formats by a further invocation of <b>plot</b>.</dd>
<dd>The <b><a href="/docs/linux/man/1-plotfont/">plotfont</a></b>(1) utility may be used to obtain a character map of any supported font.</dd></dl>
<dl> 
<dt><b>--list-fonts</b></dt> 
<dd>Like <b>--help-fonts</b>, but lists the fonts in a single column to facilitate piping to other programs. If no output format is specified with the <b>-T</b> option, the full set of supported fonts is listed.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>plot</b> and the plotting utilities package, and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The environment variables <b>BITMAPSIZE, </b> <b>PAGESIZE, </b> <b>BG_COLOR, </b> <b>EMULATE_COLOR, </b> <b>MAX_LINE_LENGTH </b> and <b>ROTATION </b> serve as backups for the options <b>--bitmap-size</b>, <b>--page-size</b>, <b>--bg-color</b>, <b>--emulate-color</b>, <b>--max-line-length</b>, and <b>--rotation</b>, respectively. The remaining environment variables are specific to individual output formats.</p>
<p><b>plot -T X</b>, which pops up a window on an X Window System display and draws graphics in it, checks the <b>DISPLAY </b> environment variable. Its value determines the display that will be used.</p>
<p><b>plot -T png</b> and <b>plot -T gif</b>, which produce output in PNG format and pseudo-GIF format respectively, are affected by the <b>INTERLACE </b> environment variable. If its value is &quot;yes&quot;, the output will be interlaced. Also, if the <b>TRANSPARENT_COLOR </b> environment variable is set to the name of a color, that color will be treated as transparent in the output.</p>
<p><b>plot -T pnm</b>, which produces output in portable anymap (PBM/PGM/PPM) format, is affected by the <b>PNM_PORTABLE </b> environment variable. If its value is &quot;yes&quot;, the output will be in a human-readable format rather than binary (the default).</p>
<p><b>plot -T cgm</b>, which produces output in CGM (Computer Graphics Metafile) format, is affected by the <b>CGM_MAX_VERSION </b> and <b>CGM_ENCODING </b> environment variables. By default, it produces a binary-encoded version of CGM version 3 format. For backward compatibility, the version number may be reduced by setting <b>CGM_MAX_VERSION </b> to &quot;2&quot; or &quot;1&quot;. Irrespective of version, the output CGM file will use the human-readable clear text encoding if <b>CGM_ENCODING </b> is set to &quot;clear_text&quot;. However, only binary-encoded CGM files conform to the WebCGM profile.</p>
<p><b>plot -T pcl</b>, which produces PCL 5 output for Hewlett-Packard printers and plotters, is affected by the environment variable <b>PCL_ASSIGN_COLORS. </b> It should be set to &quot;yes&quot; when producing PCL 5 output for a color printer or other color device. This will ensure accurate color reproduction by giving the output device complete freedom in assigning colors, internally, to its &quot;logical pens&quot;. If it is &quot;no&quot; then the device will use a fixed set of colored pens, and will emulate other colors by shading. The default is &quot;no&quot; because monochrome PCL 5 devices, which are much more common than colored ones, must use shading to emulate color.</p>
<p><b>plot -T hpgl</b>, which produces Hewlett-Packard Graphics Language output, is affected by several environment variables. The most important is <b>HPGL_VERSION, </b> which may be set to &quot;1&quot;, &quot;1.5&quot;, or &quot;2&quot; (the default). &quot;1&quot; means that the output should be generic HP-GL, &quot;1.5&quot; means that the output should be suitable for the HP7550A graphics plotter and the HP758x, HP7595A and HP7596A drafting plotters (HP-GL with some HP-GL/2 extensions), and &quot;2&quot; means that the output should be modern HP-GL/2. If the version is &quot;1&quot; or &quot;1.5&quot; then the only available fonts will be vector fonts, and all lines will be drawn with a default width (the <b>-W</b> option will not work). Additionally, if the version is &quot;1&quot; then the filling of arbitrary curves with solid color will not be supported (circles and rectangles aligned with the coordinate axes may be filled, though).</p>
<p>The position of the <b>plot -T hpgl</b> graphics display on the page can be rotated 90 degrees counterclockwise by setting the <b>HPGL_ROTATE </b> environment variable to &quot;yes&quot;. This is not the same as the rotation obtained with the <b>--rotation</b> option, since it both rotates the graphics display and repositions its lower left corner toward another corner of the page. Besides &quot;no&quot; and &quot;yes&quot;, recognized values for <b>HPGL_ROTATE </b> are &quot;0&quot;, &quot;90&quot;, &quot;180&quot;, and &quot;270&quot;. &quot;no&quot; and &quot;yes&quot; are equivalent to &quot;0&quot; and &quot;90&quot;, respectively. &quot;180&quot; and &quot;270&quot; are supported only if <b>HPGL_VERSION </b> is &quot;2&quot; (the default).</p>
<p>By default, <b>plot -T hpgl</b> will draw with a fixed set of pens. Which pens are present may be specified by setting the <b>HPGL_PENS </b> environment variable. If <b>HPGL_VERSION </b> is &quot;1&quot;, the default value of <b>HPGL_PENS </b> is &quot;1=black&quot;; if <b>HPGL_VERSION </b> is &quot;1.5&quot; or &quot;2&quot;, the default value of <b>HPGL_PENS </b> is &quot;1=black:2=red:3=green:4=yellow:5=blue:6=magenta:7=cyan&quot;. The format should be self-explanatory. By setting <b>HPGL_PENS </b> you may specify a color for any pen in the range #1...#31. All color names recognized by the X Window System may be used. Pen #1 must always be present, though it need not be black. Any other pen in the range #1...#31 may be omitted.</p>
<p>If <b>HPGL_VERSION </b> is &quot;2&quot; then <b>plot -T hpgl</b> will also be affected by the environment variable <b>HPGL_ASSIGN_COLORS. </b> If its value is &quot;yes&quot;, then <b>plot -T hpgl</b> will not be restricted to the palette specified in <b>HPGL_PENS: </b> it will assign colors to &quot;logical pens&quot; in the range #1...#31, as needed. The default value is &quot;no&quot; because other than color LaserJet printers and DesignJet plotters, not many HP-GL/2 devices allow the assignment of colors to logical pens.</p>
<p>Opaque filling and the drawing of visible white lines are supported only if <b>HPGL_VERSION </b> is &quot;2&quot; and the environment variable <b>HPGL_OPAQUE_MODE </b> is &quot;yes&quot; (the default). If its value is &quot;no&quot; then white lines (if any), which are normally drawn with pen #0, will not be drawn. This feature is to accommodate older HP-GL/2 devices. HP-GL/2 pen plotters, for example, do not support opacity or the use of pen #0 to draw visible white lines. Some older HP-GL/2 devices may, in fact, malfunction if asked to draw opaque objects.</p>
<p><b>plot -T tek</b>, which produces output for a Tektronix terminal or emulator, checks the <b>TERM </b> environment variable. If the value of <b>TERM </b> is a string beginning with &quot;xterm&quot;, &quot;nxterm&quot;, or &quot;kterm&quot;, it is taken as a sign that <b>plot</b> is running in an X Window System VT100 terminal emulator: a copy of <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1), <b>nxterm</b>(1), or <b>kterm</b>(1). Before drawing graphics, <b>plot -T tek</b> will emit an escape sequence that causes the terminal emulator's auxiliary Tektronix window, which is normally hidden, to pop up. After the graphics are drawn, an escape sequence that returns control to the original VT100 window will be emitted. The Tektronix window will remain on the screen.</p>
<p>If the value of <b>TERM </b> is a string beginning with &quot;kermit&quot;, &quot;ansi.sys&quot;, or &quot;nansi.sys&quot;, it is taken as a sign that <b>plot</b> is running in the VT100 terminal emulator provided by the MS-DOS version of <b><a href="/docs/linux/man/1-kermit/">kermit</a></b>(1). Before drawing graphics, <b>plot -T tek</b> will emit an escape sequence that switches the terminal emulator to Tektronix mode. Also, some of the Tektronix control codes emitted by <b>plot -T tek</b> will be <b>kermit</b>-specific. There will be a limited amount of color support, which is not normally the case (the 16 `ansi.sys' colors will be supported). After drawing graphics, <b>plot -T tek</b> will emit an escape sequence that returns the emulator to VT100 mode. The key sequence `ALT minus' can be employed manually within <b>kermit</b> to switch between the two modes.</p> <h2>SEE ALSO</h2>
<p><b>graph</b>(1), <b>pic2plot</b>(1), <b><a href="/docs/linux/man/1-tek2plot/">tek2plot</a></b>(1), <b><a href="/docs/linux/man/1-plotfont/">plotfont</a></b>(1), <b>plot</b>(3), <b>plot</b>(5), and &quot;The GNU Plotting Utilities Manual&quot;.</p> <h2>AUTHORS</h2>
<p><b>plot</b> was written by Robert S. Maier (<b>rsm@math.arizona.edu</b>).</p> <h2>BUGS</h2>
<p>Email bug reports to <b>bug-gnu-utils@gnu.org</b>.</p>
