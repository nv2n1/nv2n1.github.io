---
title: "groff_www(7)"
name: "groff_www"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_www/"
description: "groff_www – GNU roff macros for authoring web pages"
---

<p>groff_www - GNU <i>roff</i> macros for authoring web pages</p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -m www</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p>This manual page describes the GNU <i>www</i> macro package, which is part of the <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) document formatting system. This macro file is automatically loaded by the default <i>troffrc</i> file when the formatter (usually <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)) is called with either of the options “<b>-T html</b>” or “<b>-T xhtml</b>”. The HTML output driver <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1) is in a beta state; <i>groff</i> distributes these macros to encourage its testing.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Macro</td> <td>Meaning</td> </tr> <tr> <td><b>JOBNAME</b></td> <td>split output into multiple files</td> </tr> <tr> <td><b>HX</b></td> <td>automatic heading level cut-off</td> </tr> <tr> <td><b>BCL</b></td> <td>specify colours on a web page</td> </tr> <tr> <td><b>BGIMG</b></td> <td>specify background image</td> </tr> <tr> <td><b>URL</b></td> <td>create a URL using two parameters</td> </tr> <tr> <td><b>MTO</b></td> <td>create an HTML email address</td> </tr> <tr> <td><b>TAG</b></td> <td>generate an HTML name</td> </tr> <tr> <td><b>IMG</b></td> <td>include an image file</td> </tr> <tr> <td><b>PIMG</b></td> <td>include PNG image</td> </tr> <tr> <td><b>MPIMG</b></td> <td>place PNG on the margin and wrap text around it</td> </tr> <tr> <td><b>HnS</b></td> <td>begin heading</td> </tr> <tr> <td><b>HnE</b></td> <td>end heading</td> </tr> <tr> <td><b>LK</b></td> <td>emit automatically collected links</td> </tr> <tr> <td><b>HR</b></td> <td>produce a horizontal rule</td> </tr> <tr> <td><b>NHR</b></td> <td>suppress automatic generation of rules</td> </tr> <tr> <td><b>HTL</b></td> <td>record document title as HTML metadata only</td> </tr> <tr> <td><b>HEAD</b></td> <td>add data to &lt;head&gt; block</td> </tr> <tr> <td><b>ULS</b></td> <td>unordered list begin</td> </tr> <tr> <td><b>ULE</b></td> <td>unordered list end</td> </tr> <tr> <td><b>OLS</b></td> <td>ordered list begin</td> </tr> <tr> <td><b>OLE</b></td> <td>ordered list end</td> </tr> <tr> <td><b>DLS</b></td> <td>definition list begin</td> </tr> <tr> <td><b>DLE</b></td> <td>definition list end</td> </tr> <tr> <td><b>LI</b></td> <td>insert a list item</td> </tr> <tr> <td><b>DC</b></td> <td>generate a drop capital</td> </tr> <tr> <td><b>HTML</b></td> <td>transmit raw HTML to output driver</td> </tr> <tr> <td><b>CDS</b></td> <td>code example begin</td> </tr> <tr> <td><b>CDE</b></td> <td>code example end</td> </tr> <tr> <td><b>ALN</b></td> <td>place links on left of main text</td> </tr> <tr> <td><b>LNS</b></td> <td>start two-column table with links on the left</td> </tr> <tr> <td><b>LNE</b></td> <td>end two-column table started with <b>.LNS</b></td> </tr> <tr> <td><b>LINKSTYLE</b></td> <td>initialize default URL attributes</td> </tr>
</table> <h2>Macros</h2>
<dl> 
<dt><b>JOBNAME </b><i>file-name-stem</i></dt> 
<dd>Split output into multiple HTML files. In <i>ms</i> documents, a file is split whenever an <b>.SH</b> or “<b>.NH 1</b>” call is encountered. Its argument is the file name stem used for output files. This option is equivalent to <i>grohtml</i>'s <b>-j</b> option.</dd> 
<dt><b>HX </b><i>n</i></dt> 
<dd>Set section heading level above which <i>grohtml</i> is not to automatically generate links to <i>n.</i> For example, when used with the <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7) package, “<b>.HX 2</b>” causes <i>grohtml</i> to generate a list of links for <i>ms</i> macro calls “<b>.NH 1</b>” and “<b>.NH 2</b>” but not for “<b>.NH 3</b>”, whereas “<b>.HX 0</b>” generates no hyperlinks to section headings. Giving <i>groff</i> the option “<b>-P -l</b>” disables automatic heading linkage.</dd> 
<dt><b>BCL </b><i>foreground background active not-visited visited</i></dt> 
<dd>Configure colours used for page foreground, page background, active hypertext link, hypertext links not yet visited, and visited hypertext links.</dd> 
<dt><b>BGIMG </b><i>file</i></dt> 
<dd>Set the background image to <i>file.</i></dd> 
<dt><b>URL </b><i>url </i>[<i>link-text</i> [<i>post</i>]]</dt> 
<dd>Generate a hyperlink to <i>url</i> with optional <i>link-text</i> followed immediately by non-linked text <i>post.</i></dd>
<dd>If <i>link-text</i> is absent, <i>url</i> is formatted as the link text. Hyphenation is disabled while formatting a URL; insert explicit break points with the <b>\:</b> escape sequence.</dd></dl>
<dl> 
<dt><b>MTO </b><i>address </i>[<i>link-text</i> [<i>post</i>]]</dt> 
<dd>Generate an email hyperlink to <i>address</i> with optional <i>link-text</i> followed immediately by non-linked text <i>post.</i></dd>
<dd>If <i>link-text</i> is absent, <i>address</i> is formatted as the link text. Hyphenation is disabled while formatting a URL; insert explicit break points with the <b>\:</b> escape sequence.</dd></dl>
<dl> 
<dt><b>TAG </b><i>name</i></dt> 
<dd>Generate an anchor <i>name</i> marking its location in the document as a target for hyperlinks.</dd> 
<dt><b>IMG </b><i>file-name </i>[<b>-C</b>|<b>-L</b>|<b>-R</b>] [<i>width</i> [<i>height</i>]]</dt> 
<dd>Insert graphical image <i>file-name.</i> The optional second argument aligns the image to the center (<b>-C</b>; default), left (<b>-L</b>), or right (<b>-R</b>). The optional <i>width</i> defaults to 100 units (in the context of the HTML renderer) and the optional <i>height</i> to the same measurement as <i>width .</i></dd> 
<dt><b>PIMG </b>[<b>-C</b>|<b>-L</b>|<b>-R</b>] <i>file-name </i>[<i>width</i> [<i>height</i>]]</dt> 
<dd>Insert graphical image <i>file-name,</i> assumed to be in PNG format. Compared to <b>IMG</b>, this macro has the advantage of working with both PostScript and HTML devices since it converts <i>file-name</i> into EPS format using <i><a href="/docs/linux/man/1-pngtopnm/">pngtopnm</a></i>(1), <i><a href="/docs/linux/man/1-pnmcrop/">pnmcrop</a></i>(1), and <i><a href="/docs/linux/man/1-pnmtops/">pnmtops</a></i>(1). <i>height</i> and <i>width</i> may be given as percentages (of the line length <b>\n[.l]</b> and page length <b>\n[.p]</b>, respectively).</dd>
<dd>If the document isn't processed with “<b>-T html</b>” or “<b>-T xhtml</b>”, you must use <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)'s <b>-U</b> option.</dd></dl>
<dl> 
<dt><b>MPIMG </b>[<b>-L</b>|<b>-R</b>] [<b>-G </b><i>gap</i>] <i>file-name </i>[<i>width</i> [<i>height</i>]]</dt> 
<dd>As <b>PIMG</b>, but place the image at a margin and wrap text around it. The image is aligned the to the left (<b>-L</b>, default) or right (<b>-R</b>) margin. <b>-G</b><i> gap</i> imposes horizontal space of <i>gap</i> pixels between the picture and the text that wraps around it. The default <i>gap</i> is zero.</dd> 
<dt><b>HnS </b><i>n</i></dt> 
<dd>Begin heading at level <i>n.</i></dd> 
<dt><b>HnE</b></dt> 
<dd>End heading text.</dd> 
<dt><b>LK</b></dt> 
<dd>Direct <i>grohtml</i> to emit the list of automatically generated hyperlinks at this location.</dd> 
<dt><b>HR</b></dt> 
<dd>Generate a full-width horizontal rule when used with “<b>-T html</b>” or “<b>-T xhtml</b>”.</dd> 
<dt><b>NHR</b></dt> 
<dd>Suppress the horizontal rules at the document's top and bottom that <i>grohtml</i> emits by default.</dd> 
<dt><b>HTL</b></dt> 
<dd>Generate an HTML title only. This differs from <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7)'s <b>TL</b> macro, which generates both an HTML title and an &lt;H1&gt; heading. Use it to provide an HTML title as document metadata but not as formatted text. The title ends when vertical space (<b>.sp</b>) or a break (<b>.br</b>) is seen.</dd> 
<dt><b>HEAD</b></dt> 
<dd>Add arbitrary data to the HTML &lt;head&gt; element. Ignored if not processed with “<b>-T html</b>” or “<b>-T xhtml</b>”.</dd> 
<dt><b>HTML</b></dt> 
<dd>All text after this macro is treated as raw HTML. Ignored if not processed with “<b>-T html</b>” or “<b>-T xhtml</b>”.</dd> 
<dt><b>DC </b><i>L text</i><b> </b>[<i>color</i>]</dt> 
<dd>Format a “drop cap”—a large character <i>L</i> (usually a capital letter) at a larger size and with a lower text baseline than the following <i>text,</i> such that the cap-heights of <i>L</i> and <i>text</i> align, in the specified <i>color</i> (default: black).</dd> 
<dt><b>CDS</b></dt> 
<dd>Begin code display; a monospaced font is selected and filling is disabled.</dd> 
<dt><b>CDE</b></dt> 
<dd>End code display.</dd> 
<dt><b>ALN</b> [<i>color </i>[<i>width-percentage</i>]]</dt> 
<dd>Enable a “navigation pane” containing links to section headings, aligned to the left of running text, and configure its rendering parameters. Columnation is achieved with an HTML table. <i>color</i> indicates an HTML background color to be used in the navigation column; the default is <b>#eeeeee</b>. <i>width-percentage</i> allocates the given percentage of the navigation pane's table column; the default is <b>30</b>. Call this macro at most once, at the beginning of the document.</dd> 
<dt><b>LNS</b></dt> 
<dd>Begin text indexed by the navigation pane configured by <b>ALN</b>.</dd> 
<dt><b>LNE</b></dt> 
<dd>End text indexed by navigation pane started by <b>LNS</b>.</dd> 
<dt><b>LINKSTYLE </b><i>color </i>[<i>font-style </i>[<i>open-glyph close-glyph</i>]]</dt> 
<dd>Configure rendering of formatted hyperlink targets for devices other than <b>html</b> and <b>xhtml</b>; render targets in <i>color</i> (default: blue) using the typeface <i>font-style</i> (default: <b>CR</b>) bracketed with <i>open-glyph</i> and <i>close-glyph</i> (defaults: <b>\[la]</b> and <b>\[ra]</b>, respectively).</dd>
</dl> <h2>Section heading links</h2>
<p>By default <i>grohtml</i> generates links to all section headings and places these at the top of the HTML document. Configure this behavior with <b>HX</b> and/or <b>LK</b>.</p> <h2>Limitations of <i>grohtml</i></h2>
<p><i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) tables are rendered as PNG images.</p>
<p>All URLs currently are treated as consuming no textual space in <i>groff</i>. This could be considered as a bug since it causes some problems. To circumvent this, <i>www.tmac</i> inserts a zero-width character which expands to a harmless space (only if run with <b>-Thtml</b> or <b>-Txhtml</b>).</p>
<p>Some of the macros, like <b>ALN</b>, <b>LNS</b>, and <b>LNE</b>, are integrated only with the <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7) package.</p> <h2>Files</h2>
<p><i>/usr/share/groff/1.24.1/tmac/www.tmac</i></p> <h2>Authors</h2>
<p>The <i>www</i> macro package was written by <a href="mailto:gaius@glam.ac.uk">Gaius Mulley</a>, with additions by <a href="mailto:wl@gnu.org">Werner Lemberg</a> and <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1), <i><a href="/docs/linux/man/1-netpbm/">netpbm</a></i>(1)</p>
