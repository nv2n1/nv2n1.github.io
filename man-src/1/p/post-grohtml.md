---

title: "post-grohtml(1)"
name: "post-grohtml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-post-grohtml/"
description: "grohtml, post-grohtml, pre-grohtml – groff output driver for HTML"
---

<p>grohtml, post-grohtml, pre-grohtml - <i>groff</i> output driver for HTML</p> <h2>Synopsis</h2>
<table> <tr> <td><code>pre-grohtml</code></td> <td>[<b>-epV</b>] [<b>-a </b><i>anti-aliasing-text-bits</i>] [<b>-D </b><i>image-directory</i>] [<b>-F </b><i>font-directory</i>] [<b>-g </b><i>anti-aliasing-graphic-bits</i>] [<b>-i </b><i>resolution</i>] [<b>-I </b><i>image-stem</i>] [<b>-o </b><i>image-vertical-offset</i>] [<b>-x </b><i>html-dialect</i>] <i>troff-command</i> <i>troff-argument</i> ...</td> </tr>
</table><table> <tr> <td><code>pre-grohtml</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>pre-grohtml</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>pre-grohtml</code></td> <td><b>--version</b></td> </tr>
</table><table> <tr> <td><code>post-grohtml</code></td> <td>[<b>-bCGhlnrVy</b>] [<b>-F </b><i>font-directory</i>] [<b>-j </b><i>output-stem</i>] [<b>-k </b><i>encoding</i>] [<b>-s </b><i>base-point-size</i>] [<b>-S </b><i>heading-level</i>] [<b>-x </b><i>html-dialect</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>post-grohtml</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>post-grohtml</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>post-grohtml</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p>The GNU <i>roff</i> system's HTML support consists of a preprocessor, <i>pre-grohtml</i>, and an output driver, <i>post-grohtml</i>; together, they translate <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) documents to HTML. Because a preprocessor is (uniquely) required for this output driver, users should invoke <i>grohtml</i> via the <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) command with the <b>-Thtml</b> or <b>-Txhtml</b> options. (In this installation, <b>ps</b> is the default output device.) Use <i>groff</i>'s <b>-P</b> option to pass any options shown above to <i>grohtml</i>. If no operands are given, or if <i>file</i> is “<b>-</b>”, <i>grohtml</i> reads the standard input stream. It writes to the standard output stream.</p>
<p><i>grohtml</i> invokes <i>groff</i> twice. In the first pass, the preprocessor <i>pre-grohtml</i> renders pictures, equations, and tables as images in PostScript format using the <b>ps</b> output device. In the second pass, the output driver <i>post-grohtml</i> translates the output of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) to HTML.</p>
<p><i>grohtml</i> writes UTF-8-encoded output (but see the <b>-k</b> option) and produces HTML character references for most non-composite, non-basic Latin Unicode characters. In spite of this, <i>groff</i> may issue warnings about unknown special characters if they can't be found during the first pass. You can ignore these warnings unless the special characters appear inside a table or equation.</p> <h3>Typefaces</h3>
<p><i>grohtml</i> supports the standard four styles: <b>R</b> (roman), <b>I</b> (<i>italic</i>), <b>B</b> (<b>bold</b>), and <b>BI</b> (<b><i>bold-italic</i></b>). Fonts are grouped into families <b>T</b> and <b>C</b> having members in each style.</p> <dl> 
<dt><b>TR</b></dt> 
<dd>Times roman</dd> 
<dt><b>TI</b></dt> 
<dd>Times italic</dd> 
<dt><b>TB</b></dt> 
<dd>Times bold</dd> 
<dt><b>TBI</b></dt> 
<dd>Times bold-italic</dd> 
<dt><b>CR</b></dt> 
<dd>Courier roman</dd> 
<dt><b>CI</b></dt> 
<dd>Courier italic</dd> 
<dt><b>CB</b></dt> 
<dd>Courier bold</dd> 
<dt><b>CBI</b></dt> 
<dd>Courier bold-italic</dd>
</dl> <p>A special font, <b>S</b>, is also provided to accommodate <i>roff</i> documents that expect it to always be available.</p>
<p><i>grohtml</i> furthermore supports a naming scheme for East Asian typefaces shared with <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), and <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1).</p> <dl> 
<dt><b>CSH</b></dt> 
<dd>Simplified Chinese, Hei style</dd> 
<dt><b>CSS</b></dt> 
<dd>Simplified Chinese, Song style</dd> 
<dt><b>CTH</b></dt> 
<dd>Traditional Chinese, Hei style</dd> 
<dt><b>CTS</b></dt> 
<dd>Traditional Chinese, Song style</dd> 
<dt><b>JPG</b></dt> 
<dd>Japanese, Gothic style</dd> 
<dt><b>JPM</b></dt> 
<dd>Japanese, Mincho style</dd> 
<dt><b>KOG</b></dt> 
<dd>Korean, Gothic style</dd> 
<dt><b>KOM</b></dt> 
<dd>Korean, Mincho style</dd>
</dl> <h3>Font description files</h3>
<p>The font description files used with <i>grohtml</i> expose the same glyph repertoire in their <b>charset</b> sections. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p> <h3>Dependencies</h3>
<p><i>pre-grohtml</i> generates an image whenever an <i>eqn</i> equation, <i>tbl</i> table, or <i>pic</i> picture is encountered in the input. <i>grohtml</i> therefore may run several commands as part of its operation. These include the Netpbm tools <i>pamcut</i>, <i>pnmcrop</i>, and <i>pnmtopng</i>, as well as Ghostscript's <i>gs</i> and <i>ps2ps</i>.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-a</b><i> anti-aliasing-text-bits</i></dt> 
<dd>Number of bits of antialiasing information to be used by text when generating PNG images. The default is <b>4</b> but <b>0</b>, <b>1</b>, and <b>2</b> are also valid. Your system's version of <i>gs</i> must support the <b>-dTextAlphaBits</b> option in order to exploit antialiasing. A value of <b>0</b> stops <i>grohtml</i> from issuing antialiasing commands to <i>gs</i>.</dd> 
<dt><b>-b</b></dt> 
<dd>Initialize the background color to white.</dd> 
<dt><b>-C</b></dt> 
<dd>Suppress output of “CreationDate:” HTML comment.</dd> 
<dt><b>-D</b><i> image-directory</i></dt> 
<dd>Instruct <i>grohtml</i> to place all image files into directory <i>image-directory</i>.</dd> 
<dt><b>-e</b></dt> 
<dd>Direct <i>eqn</i> to produce MathML.</dd>
<dd>This option should not be manually specified; it is synthesized by <i>groff</i> depending on whether it was given the <b>-Thtml</b> or <b>-Txhtml</b> option.</dd></dl>
<dl> 
<dt><b>-F</b><i> font-directory</i></dt> 
<dd>Prepend directory font-directory<i>/dev</i>name to the search path for font and device description files; <i>name</i> is the name of the device, usually <b>html</b>.</dd> 
<dt><b>-g</b><i> anti-aliasing-graphic-bits</i></dt> 
<dd>Number of bits of antialiasing information to be used by graphics when generating PNG images. The default is <b>4</b> but <b>0</b>, <b>1</b>, and <b>2</b> are also valid. Your system's version of <i>gs</i> must support the <b>-dGraphicAlphaBits</b> option in order to exploit antialiasing. A value of <b>0</b> stops <i>grohtml</i> from issuing antialiasing commands to <i>gs</i>.</dd> 
<dt><b>-G</b></dt> 
<dd>Suppress output of “Creator:” HTML comment.</dd> 
<dt><b>-h</b></dt> 
<dd>Generate section headings by using HTML <b>B</b> elements and increasing the font size, rather than HTML <b>H</b> elements.</dd> 
<dt><b>-i</b><i> resolution</i></dt> 
<dd>Set the image resolution in pixels per inch; the default is <b>100</b>.</dd> 
<dt><b>-I</b><i> image-stem</i></dt> 
<dd>Determine the image file name stem. If omitted, <i>grohtml</i> uses <i>grohtml-</i>XXXXX (where <i>XXXXX</i> is the process ID). A dash is appended to the stem to separate it from the following image number.</dd> 
<dt><b>-j</b><i> output-stem</i></dt> 
<dd>Instruct <i>grohtml</i> to split the HTML output into multiple files. Output is written to a new file at each section heading (but see option <b>-S</b> below) named <i>output-stem-</i>n<i>.html</i>.</dd> 
<dt><b>-k</b><i> encoding</i></dt> 
<dd>Select the character encoding used in the generated document, affecting the declared encoding in the preamble and the form of character entity references. Valid values are “ASCII” and “UTF-8”. The default is “UTF-8”.</dd> 
<dt><b>-l</b></dt> 
<dd>Turn off the production of automatic section links at the top of the document.</dd> 
<dt><b>-n</b></dt> 
<dd>Generate simple heading anchors whenever a section/number heading is found. Without the option the anchor value is the textual heading. This can cause problems when a heading contains a “?” on older versions of some browsers. This feature is automatically enabled if a heading contains an image.</dd> 
<dt><b>-o</b><i> image-vertical-offset</i></dt> 
<dd>Specify the vertical offset of images in points.</dd> 
<dt><b>-p</b></dt> 
<dd>Display page rendering progress to the standard error stream. <i>grohtml</i> displays a page number only when an image is required.</dd> 
<dt><b>-r</b></dt> 
<dd>Turn off the automatic header and footer line (HTML rule).</dd> 
<dt><b>-s</b><i> base-type-size</i></dt> 
<dd>Set the document's base type size in points. When this size is used in the source, it corresponds to the HTML base type size. Every increase of two points in the source will produce a “<b>big</b>” element, and conversely when a decrease of two points is seen, a “<b>small</b>” element is emitted.</dd> 
<dt><b>-S</b><i> heading-level</i></dt> 
<dd>When splitting HTML output (see option <b>-j</b> above), split at each nested heading level defined by <i>heading-level</i>, or higher). The default is <b>1</b>.</dd> 
<dt><b>-V</b></dt> 
<dd>Create an XHTML or HTML validator button at the bottom of each page of the document.</dd> 
<dt><b>-x</b><i> html-dialect</i></dt> 
<dd>Select HTML dialect. Currently, <i>html-dialect</i> should be either the digit <b>4</b> or the letter <b>x</b>, which indicates whether <i>grohtml</i> should generate HTML 4 or XHTML, respectively.</dd>
<dd>This option should not be manually specified; it is synthesized by <i>groff</i> depending on whether it was given the <b>-Thtml</b> or <b>-Txhtml</b> option.</dd></dl>
<dl> 
<dt><b>-y</b></dt> 
<dd>Produce a right-aligned <i>groff</i> signature at the end of the document (only if <b>-V</b> is also specified).</dd>
</dl> <h2>Exit status</h2>
<p><i>pre-grohtml</i> and <i>post-grohtml</i> each exit with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_FONT_PATH</i></dt> 
<dd>lists directories in which to search for <i>devhtml</i>, <i>grohtml</i>'s directory of device and font description files. See <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd> 
<dt><i>SOURCE_DATE_EPOCH</i></dt> 
<dd>A timestamp (expressed as seconds since the Unix epoch) to use as the output creation timestamp in place of the current time. The time is converted to human-readable form using <i><a href="/docs/linux/man/3-gmtime/">gmtime</a></i>(3) and <i><a href="/docs/linux/man/3-asctime/">asctime</a></i>(3), and recorded in an HTML comment.</dd> 
<dt><i>TZ</i></dt> 
<dd>The time zone to use when converting the current time to human-readable form; see <i><a href="/docs/linux/man/3-tzset/">tzset</a></i>(3). If <i>SOURCE_DATE_EPOCH</i> is used, it is always converted to human-readable form using UTC.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devhtml/DESC</i></dt> 
<dd>describes the <b>html</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devhtml/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>html</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/html.tmac</i></dt> 
<dd>defines font mappings, special characters, and colors for use with the <b>html</b> output device. It is automatically loaded by <i>troffrc</i> when either of the <b>html</b> or <b>xhtml</b> output devices is selected.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/html-end.tmac</i></dt> 
<dd>finalizes setup of the <b>html</b> output device. It is automatically loaded by <i>troffrc-end</i> when either of the <b>html</b> or <b>xhtml</b> output devices is selected.</dd>
</dl>
<p><i>grohtml</i> uses temporary files. See <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) for details about where such files are created.</p> <h2>Bugs</h2>
<p><i>grohtml</i> is still beta code.</p>
<p><i>grohtml</i> does not truly support hyphenation, but you can fool it into hyphenating long input lines, which can appear in HTML output with a hyphenated word followed by a space but no line break.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</p>
