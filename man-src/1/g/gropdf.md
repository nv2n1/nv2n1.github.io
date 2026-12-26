---

title: "gropdf(1)"
name: "gropdf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gropdf/"
description: "gropdf – groff output driver for Portable Document Format"
---

<p>gropdf - <i>groff</i> output driver for Portable Document Format</p> <h2>Synopsis</h2>
<table> <tr> <td><code>gropdf</code></td> <td>[<b>-delsW</b>] [{<b>-f</b>|<b>--format-options</b>} <i>bit-vector</i>] [<b>-F </b><i>font-directory</i>] [<b>-I </b><i>inclusion-directory</i>] [<b>-p </b><i>paper-format</i>] [<b>--pdfver </b>{<b>1.4</b>|<b>1.7</b>}] [<b>-u </b>[<i>cmap-file</i>]] [<b>-y </b><i>foundry</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>gropdf</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>gropdf</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>gropdf</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p>The GNU <i>roff</i> PDF output driver translates the output of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) into Portable Document Format. Normally, <i>gropdf</i> is invoked by <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) when the latter is given the “<b>-T pdf</b>” option. (In this installation, <b>ps</b> is the default output device.) Use <i>groff</i>'s <b>-P</b> option to pass any options shown above to <i>gropdf</i>. If no <i>file</i> arguments are given, or if <i>file</i> is “-”, <i>gropdf</i> reads the standard input stream. It writes to the standard output stream.</p>
<p>See section “Font installation” below for a guide to installing fonts for <i>gropdf</i>.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Include debug information as comments within the PDF. Also produces an uncompressed PDF.</dd> 
<dt><b>-e</b></dt> 
<dd>Forces <i>gropdf</i> to embed <i>all</i> fonts (even the 14 base PDF fonts).</dd> 
<dt><b>--format-options </b><i>bit-vector</i></dt> 
 
<dt><b>-f </b><i>bit-vector</i></dt> 
<dd>Specify advanced options for <i>gropdf.</i> Familiarity with the <a href="https://www.pdfa-inc.org/product/iso-32000-2-pdf-2-0-bundle-sponsored-access/">ISO 32000 PDF standard</a> is helpful. The <i>bit-vector</i> argument is an integer that configures characteristics of the generated PDF. Add the following values to combine them.</dd>
</dl> <table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Meaning</td> </tr> <tr> <td><b>1</b></td> <td>Subset included Type 1 fonts.</td> </tr> <tr> <td><b>2</b></td> <td>Use more compact format for text by including space as a character. Fonts that do not include space as a glyph may conflict with this feature. .</td> </tr> <tr> <td><b>4</b></td> <td>Compress all data streams.</td> </tr> <tr> <td><b>8</b></td> <td>Don't embed font files. . (A font required by the document is not embedded; usually not useful.)</td> </tr>
</table> <dl> 
 
<dd>The default feature combination is 7. To mimic what <i>gropdf</i> from <i>groff</i> 1.23 produced, specify “6” to turn off subsetting.</dd>
</dl>
<dl> 
<dt><b>-F</b><i> dir</i></dt> 
<dd>Prepend directory <i>dir</i>/dev<i>name</i> to the search path for font, and device description files; <i>name</i> is the name of the device, usually <b>pdf</b>.</dd> 
<dt><b>-I </b><i>dir</i></dt> 
<dd>Search the directory <i>dir</i> for files named in <b>\X'pdf: pdfpic'</b> device extension commands. <b>-I</b> may be specified more than once; each <i>dir</i> is searched in the given order. To search the current working directory before others, add “<b>-I .</b>” at the desired place; it is otherwise searched last.</dd> 
<dt><b>-l</b></dt> 
<dd>Orient the document in landscape format.</dd> 
<dt><b>-p</b><i> paper-format</i></dt> 
<dd>Set the physical dimensions of the output medium. This overrides the <b>papersize</b>, <b>paperlength</b>, and <b>paperwidth</b> directives in the <i>DESC</i> file; it accepts the same arguments as the <b>papersize</b> directive. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5) for details.</dd> 
<dt><b>--pdfver </b>{<b>1.4</b>|<b>1.7</b>}</dt> 
<dd>PDF version 1.7 introduced a more compact object format; this is now the default. If you require the original format (as produced by <i>gropdf</i> 1.23) set the version to <b>1.4</b>.</dd> 
<dt><b>-s</b></dt> 
<dd>Append a comment line to end of PDF showing statistics, i.e. number of pages in document. Ghostscript's <b>ps2pdf</b> complains about this line if it is included, but works anyway.</dd> 
<dt><b>-u</b> [<i>cmap-file</i>]</dt> 
<dd><i>gropdf</i> normally includes a ToUnicode CMap with any font created using <i>text.enc</i> as the encoding file, this makes it easier to search for words which contain ligatures. You can include your own CMap by specifying a <i>cmap-file</i> or have no CMap at all by omitting the argument.</dd> 
<dt><b>-W</b></dt> 
<dd>Exit with failure status if any warnings are issued.</dd> 
<dt><b>-y</b><i> foundry</i></dt> 
<dd>Set the foundry to use for selecting fonts of the same name.</dd>
</dl> <h2>Usage</h2>
<p><i>gropdf</i>'s input must be in the format produced by <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and described in <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5). Further, its device and font description files must meet certain requirements. The device <b>resolution</b> must be an integer multiple of 72 times <b>sizescale</b>. By default, <i>gropdf</i> uses a <b>resolution</b> of 72000 and a <b>sizescale</b> of 1000. A valid paper format is mandatory; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5). While the PDF standard allows several font file formats (like TrueType), at present <i>gropdf</i> accepts only the same Type 1 Adobe PostScript format as <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1). Fewer Type 1 fonts are supported natively in PDF documents than the standard 35 fonts supported by <i>grops</i> and PostScript printers, but all are available since <i>gropdf</i> automatically embeds any that aren't specified by the PDF standard.</p>
<p><i>gropdf</i> supports <i>foundries</i> that permit multiple providers to supply the same <i>groff</i> font names. <i>groff</i>'s compilation process attempts to locate Type 1 fonts on the system, populates a <i>Foundry</i> file with their locations, and generates font description files corresponding to them. Font description files can also be added after installation. Each such file must contain a directive</p>
<p><b>internalname </b><i>psname</i></p><p>that maps the <i>groff</i> font name (such as “TR”) to a PostScript name (such as “Times-Roman”). Lines starting with <b>#</b> and blank lines are ignored. The code for each character given in the font file must correspond to the code in the default encoding for the font. This code can be used with the <b>\N</b> escape sequence in <i>troff</i> to select the character even if it lacks a special character name. Every character in the font description must exist in the font file, and the widths given in the description must match those used in the font file. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p><p><i>gropdf</i> can automatically <i>embed</i> any downloadable fonts necessary to print the document. Any fonts thus required must be listed in the file <i>/usr/share/groff/1.24.1/font/devpdf/download</i>, which should comprise lines of the form</p>
<p><i>foundry font file-name</i></p><p>where <i>foundry</i> is the foundry name, or blank for the default foundry; <i>font</i> is the PostScript name of the font, and <i>file-name</i> is the name of the PFA or PFB font file, and can be a pathname (can contain slashes). Any lines beginning with <b>#</b> and blank lines are ignored; fields must be separated by tabs (spaces are <b>not</b> allowed); if <i>file-name</i> is not a pathname, it is sought using the same mechanism as that used for font metric files. The <i>download</i> file itself is also sought using this mechanism. Foundry names are usually a single character (such as ‘U’ for the URW foundry) or empty for the default foundry. This default uses the same fonts as <i>Ghostscript</i> uses when it embeds fonts in a PDF file.</p><p>The default stroke and fill colors are black.</p> <h3>Typefaces</h3>
<p>Styles called <b>R</b>, <b>I</b>, <b>B</b>, and <b>BI</b> mounted at font positions 1 to 4. Text fonts are grouped into families <b>A</b>, <b>BM</b>, <b>C</b>, <b>H</b>, <b>HN</b>, <b>N</b>, <b>P</b>, and <b>T</b>, each having members in each of these styles.</p> <dl> 
<dt><b>AR</b></dt> 
<dd> <p>AvantGarde-Book</p>  </dd> 
<dt><b>AI</b></dt> 
<dd> <p>AvantGarde-BookOblique</p>  </dd> 
<dt><b>AB</b></dt> 
<dd> <p>AvantGarde-Demi</p>  </dd> 
<dt><b>ABI</b></dt> 
<dd> <p>AvantGarde-DemiOblique</p>  </dd> 
<dt><b>BMR</b></dt> 
<dd> <p>Bookman-Light</p>  </dd> 
<dt><b>BMI</b></dt> 
<dd> <p>Bookman-LightItalic</p>  </dd> 
<dt><b>BMB</b></dt> 
<dd> <p>Bookman-Demi</p>  </dd> 
<dt><b>BMBI</b></dt> 
<dd> <p>Bookman-DemiItalic</p>  </dd> 
<dt><b>CR</b></dt> 
<dd> <p>Courier</p>  </dd> 
<dt><b>CI</b></dt> 
<dd> <p>Courier-Oblique</p>  </dd> 
<dt><b>CB</b></dt> 
<dd> <p>Courier-Bold</p>  </dd> 
<dt><b>CBI</b></dt> 
<dd> <p>Courier-BoldOblique</p>  </dd> 
<dt><b>HR</b></dt> 
<dd> <p>Helvetica</p>  </dd> 
<dt><b>HI</b></dt> 
<dd> <p>Helvetica-Oblique</p>  </dd> 
<dt><b>HB</b></dt> 
<dd> <p>Helvetica-Bold</p>  </dd> 
<dt><b>HBI</b></dt> 
<dd> <p>Helvetica-BoldOblique</p>  </dd> 
<dt><b>HNR</b></dt> 
<dd> <p>Helvetica-Narrow</p>  </dd> 
<dt><b>HNI</b></dt> 
<dd> <p>Helvetica-Narrow-Oblique</p>  </dd> 
<dt><b>HNB</b></dt> 
<dd> <p>Helvetica-Narrow-Bold</p>  </dd> 
<dt><b>HNBI</b></dt> 
<dd> <p>Helvetica-Narrow-BoldOblique</p>  </dd> 
<dt><b>NR</b></dt> 
<dd> <p>NewCenturySchlbk-Roman</p>  </dd> 
<dt><b>NI</b></dt> 
<dd> <p>NewCenturySchlbk-Italic</p>  </dd> 
<dt><b>NB</b></dt> 
<dd> <p>NewCenturySchlbk-Bold</p>  </dd> 
<dt><b>NBI</b></dt> 
<dd> <p>NewCenturySchlbk-BoldItalic</p>  </dd> 
<dt><b>PR</b></dt> 
<dd> <p>Palatino-Roman</p>  </dd> 
<dt><b>PI</b></dt> 
<dd> <p>Palatino-Italic</p>  </dd> 
<dt><b>PB</b></dt> 
<dd> <p>Palatino-Bold</p>  </dd> 
<dt><b>PBI</b></dt> 
<dd> <p>Palatino-BoldItalic</p>  </dd> 
<dt><b>TR</b></dt> 
<dd> <p>Times-Roman</p>  </dd> 
<dt><b>TI</b></dt> 
<dd> <p>Times-Italic</p>  </dd> 
<dt><b>TB</b></dt> 
<dd> <p>Times-Bold</p>  </dd> 
<dt><b>TBI</b></dt> 
<dd> <p>Times-BoldItalic</p>  </dd>
</dl><p>Another text font is not a member of a family.</p> <dl> 
<dt><b>ZCMI</b></dt> 
<dd> <p>ZapfChancery-MediumItalic</p>  </dd>
</dl> <p>Special fonts include <b>S</b>, the PostScript Symbol font; <b>SS</b>, a subset of <b>S</b> with slanted lowercase Greek letters; <b>EURO</b>, which offers a Euro glyph in several styles for use with old devices lacking it; and <b>ZD</b>, Zapf Dingbats. In contrast to <i>grops</i>, <i>gropdf</i> does not require a reversed variant of it (<b>ZDR</b>); the “hand pointing left” glyph (<b>\[lh]</b>) is available nevertheless, since <i>pdf.tmac</i> defines it using the <b>\X'pdf: xrev'</b> device extension command (see below). Some glyphs in these fonts are unnamed and must be accessed as indexed characters, using the <b>\N</b> escape sequence.</p>
<p>The fonts corresponding to <b>EURO</b> and <b>SS</b> are unknown to the PDF standard; <i>groff</i> therefore provides their AFM files (font metrics) and PFA or PFB files so that they can be used with other software and embedded in PDF output.</p> <h3>Feature service levels and URW font support</h3>
<p>The traditional PostScript Type 1 fonts are limited in their glyph repertoire, and the original versions from the Adobe foundry are not free software. Historically, because their presence was mandated by the PostScript standard, one could expect to find support for them in any conforming device or software PostScript renderer. PostScript (“Level 1”) initially standardized 14 typefaces: Times, Helvetica, and Courier each in four styles (which <i>groff</i> groups into “families”); a symbol font; and a dingbats font. PostScript Level 2 increased the number to 35, adding the families Avant Garde, Bookman, Helvetica Narrow, New Century Schoolbook, and Palatino; and a text font in one style, Zapf Chancery medium italic. A document could be small because it did not need to embed font resources unless it had unusual (for the time) glyph or typeface requirements. This situation carried over into the early years of PostScript's successor page description language, PDF. Nowadays, it is common to embed fonts in PDFs, and authorities widely recommend this practice, which increases the reliability of document rendering, and many free software fonts are available with much greater glyph coverage than Adobe's Type 1 fonts for PostScript.</p>
<p><i>gropdf</i> attempts to work in variety of scenarios, and delivers better results when configured with supporting digital font files (for embedding) and font metrics files describing those fonts to the formatter.</p>
<dl> 
<dt>•</dt> 
<dd><i>Full service</i> is available when <i>gropdf</i> can locate all 35 fonts of the PostScript Level 2 standard on the file system along with their corresponding font metrics (AFM) files. The Adobe-compatible unnamed (default) foundry supports up to 256 glyphs in each typeface. Fonts from the URW foundry (“U”) are compatible extensions of the Adobe fonts with extended glyph coverage, including support for Cyrillic script. <i>groff</i>'s build process uses <i><a href="/docs/linux/man/1-afmtodit/">afmtodit</a></i>(1) to generate font description files from the URW foundry's AFM files; see section “Files” below.</dd> 
<dt>•</dt> 
<dd><i>Intermediate service</i> is available when <i>gropdf</i> can locate all 35 fonts of the PostScript Level 2 standard but not their corresponding font metrics (AFM) files. <i>groff</i>'s build process copies the font description files from those for the <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1) driver, reusing them for <i>gropdf</i>; this reduces glyph coverage to 256 glyphs maximum from each face, and the “U” foundry is unavailable.</dd> 
<dt>•</dt> 
<dd><i>Basic service</i> results when <i>gropdf</i> cannot locate all 35 fonts of the PostScript Level 2 standard. Only the base 14 fonts of the PDF standard are available, and only in the sense that the formatter can use their metrics (copied from <i>grops</i> font descriptions as described above). Use of the <b>-e</b> option to embed fonts in the generated PDF results in an error.</dd>
</dl> <h3>Device extension commands</h3>
<p><i>gropdf</i> supports many device extensions, accessed with the <i>groff</i> request <b>device</b> or <i>roff</i> <b>\X</b> escape sequence. First, it understands many of the device extensions supported by <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1).</p>
<dl> 
<dt><b>\X'ps: invis'</b></dt> 
<dd>Suppress output.</dd> 
<dt><b>\X'ps: endinvis'</b></dt> 
<dd>Stop suppressing output.</dd> 
<dt><b>\X'ps: exec gsave currentpoint 2 copy translate </b><i>n </i><b>rotate neg exch neg exch translate'</b></dt> 
<dd>where <i>n</i> is the angle of rotation. This is to support the <b>align</b> command in <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1).</dd> 
<dt><b>\X'ps: exec grestore'</b></dt> 
<dd>Used by <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1) to restore state after rotation.</dd> 
<dt><b>\X'ps: exec </b><i>n </i><b>setlinejoin'</b></dt> 
<dd>where <i>n</i> can be one of the following values.</dd>
<dd>0 = Miter join <br/> 1 = Round join <br/> 2 = Bevel join</dd></dl>
<dl> 
<dt><b>\X'ps: exec </b><i>n </i><b>setlinecap'</b></dt> 
<dd>where <i>n</i> can be one of the following values.</dd>
<dd>0 = Butt cap <br/> 1 = Round cap, and <br/> 2 = Projecting square cap</dd></dl>
<p><i>gropdf</i> also supports a subset of the commands introduced in <i>gpresent</i>'s <i>present.tmac</i>.</p> <dl> 
<dt><b>PAUSE</b></dt> 
 
<dt><b>BLOCKS</b></dt> 
 
<dt><b>BLOCKE</b></dt> 

</dl> <p>These allow you to create presentation PDFs. Many of the other commands are already available in other macro packages.</p>
<p>These commands are implemented with <i>groff</i> X commands:-</p>
<dl> 
<dt><b>\X'ps: exec %%%%PAUSE'</b></dt> 
<dd>The section before this is treated as a block and is introduced using the current <b>BLOCK</b> transition setting (see “<b>\X'pdf: transition'</b>” below). Equivalently, <b>.pdfpause</b> is available as a macro.</dd> 
<dt><b>\X'ps: exec %%%%BEGINONCE'</b></dt> 
<dd>Any text following this command (up to %%%%ENDONCE) is shown only once, the next %%%%PAUSE will remove it. If producing a non-presentation PDF, i.e. ignoring the pauses, see <i>GROPDF_NOSLIDE</i> below, this text is ignored.</dd> 
<dt><b>\X'ps: exec %%%%ENDONCE'</b></dt> 
<dd>This terminates the block defined by %%%%BEGINONCE. This pair of commands is what implements the .BLOCKS Once/.BLOCKE commands in <i>present.tmac</i>.</dd>
</dl>
<p>The <i>mom</i> macro package already integrates these extensions, so you can build slides with <i>mom</i>.</p>
<p>If you use <i>present.tmac</i> with <i>gropdf</i> there is no need to run the program <i>presentps</i>(1) since the output will already be a presentation PDF.</p>
<p>All other <b>ps:</b> tags are silently ignored.</p>
<p><i>gropdf</i> also recognizes a device extension used by the DVI driver.</p>
<dl> 
<dt><b>\X'papersize=</b><i>width</i><b>,</b><i>length</i><b>'</b></dt> 
<dd>Set the page dimensions in centimeters to <i>width</i> by <i>length.</i> If the <b>-l</b> option was specified, these dimensions are swapped. Changes to the paper dimensions should occur prior to the first page, or during page ejection before starting a subsequent one.</dd>
<dd><i>Caution:</i> the ordering of dimensions differs from that used by <i>papersize.tmac</i> and <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)'s “<b>-d paper</b>” option.</dd></dl>
<dl> 
<dt><b>\X'pdf: markstart </b><i>/ANN-definition</i><b>'</b></dt> 
 
<dt><b>\X'pdf: markend'</b></dt> 
<dd>Macros that support PDF features use these extension commands internally to bracket <i>hotspot</i> text (a hyperlink). User documents should call the <b>.pdfhref</b> macro instead. Their application is found in other macro packages (like <i><a href="/docs/linux/man/7-groff_man/">groff_man</a></i>(7) or <i><a href="/docs/linux/man/7-groff_mdoc/">groff_mdoc</a></i>(7)) that call <b>.pdfhref</b> with a <b>-S</b> argument, then indicate the end of hotspot text with <b>\X'pdf: markend'\m[\*[pdf:curcol]]</b>.</dd> 
<dt><b>\X'pdf: xrev'</b></dt> 
<dd>Toggle the reversal of glyph direction. This feature works by reversing all following text. Each separate letter is also mirrored. One application is the reversal of glyphs in the Zapf Dingbats font. To restore the normal glyph orientation, repeat the command.</dd>
</dl>
<p><i>gropdf</i> supports several more device extensions using the <b>pdf:</b> tag. The following have counterpart <i>convenience macros</i> that take the same arguments and behave equivalently.</p>
<dl> 
<dt><b>.pdfbackground </b><i>cmd left top right bottom weight</i></dt> 
 
<dt><b>.pdfbackground off</b></dt> 
 
<dt><b>.pdfbackground footnote </b><i>bottom</i></dt> 
 
<dt><b>\X'pdf: background </b><i>cmd left top right bottom weight</i><b>'</b></dt> 
 
<dt><b>\X'pdf: background off'</b></dt> 
 
<dt><b>\X'pdf: background footnote </b><i>bottom</i><b>'</b></dt> 
<dd>Produce a background rectangle on the page.</dd>
</dl> <dl> 
<dt><i>cmd</i></dt> 
<dd>is the command, which can be any of “<b>page</b>|<b>fill</b>|<b>box</b>” in combination. Thus, “<b>pagefill</b>” would draw a rectangle which covers the whole current page size (in which case the rest of the parameters can be omitted because the box dimensions are taken from the current media size). “<b>boxfill</b>”, on the other hand, requires the given dimensions to place the box. Including “<b>fill</b>” in the command paints the rectangle with the current fill colour (as with <b>\M[]</b>) and including “<b>box</b>” gives the rectangle a border in the current stroke colour (as with <b>\m[]</b>).</dd>
<dd><i>cmd</i> may also be “<b>off</b>” on its own, which terminates drawing the current box. If you have specified a page colour with “<b>pagefill</b>”, it is always the first box in the stack, and if you specify it again, it replaces the first entry. Be aware that the “<b>pagefill</b>” box renders the page opaque, so tools that “watermark” PDF pages are unlikely to be successful. To return the background to transparent, issue an “<b>off</b>” command with no other boxes open.</dd> 
 
<dd>Finally, <i>cmd</i> may be “<b>footnote</b>” followed by a new value for <i>bottom</i>, which is used for all open boxes on the current page. This is to allow room for footnote areas that grow while a page is processed (to accommodate multiple footnotes, for instance). (If the value is negative, it is used as an offset from the bottom of the page.)</dd></dl>
<dl> 
<dt><i>left</i></dt> 
 
<dt><i>top</i></dt> 
 
<dt><i>right</i></dt> 
 
<dt><i>bottom</i></dt> 
<dd>are the coordinates of the box. The <i>top</i> and <i>bottom</i> coordinates are the minimum and maximum for the box, since the actual start of the box is <i>groff</i>'s drawing position when you issue the command, and the bottom of the box is the point where you turn the box “<b>off</b>”. The top and bottom coordinates are used only if the box drawing extends onto the next page; ordinarily, they would be set to the header and footer margins.</dd> 
<dt><i>weight</i></dt> 
<dd>provides the line width for the border if “<b>box</b>” is included in the command.</dd>
</dl>
<p>An <i>sboxes</i> macro file is also available; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</p><dl> 
<dt><b>.pdfmarksuspend</b></dt> 
 
<dt><b>.pdfmarkrestart</b></dt> 
 
<dt><b>\X'pdf: marksuspend'</b></dt> 
 
<dt><b>\X'pdf: markrestart'</b></dt> 
<dd>If you use a page location trap to produce a header or footer, or otherwise interrupt a document's text, you need to use these commands if a PDF <i>hotspot</i> crosses a trap boundary; otherwise any text output by the trap will be marked as part of the hotspot. To prevent this error, place these device extension escape sequences or their corresponding convenience macros <b>.pdfmarksuspend</b> and <b>.pdfmarkrestart</b> at the start and end of the trap macro, respectively.</dd> 
<dt><b>.pdfpagename </b><i>name</i></dt> 
 
<dt><b>\X'pdf: pagename </b><i>name</i><b>'</b></dt> 
<dd>Assign the current page a <i>name</i>. All documents bear two default names, ‘<b>top</b>’ and ‘<b>bottom</b>’.</dd> 
<dt><b>.pdfpagenumbering </b><i>type prefix start</i></dt> 
 
<dt><b>\X'pdf: pagenumbering </b><i>type prefix start</i><b>'</b></dt> 

</dl>
<p>Control the page numbering shown in a PDF reader's outline (which also contains bookmarks). Normally, the page number associated with each bookmark is its sequence number in the file, but this might not match the desired numbering scheme. A document may bear a cover sheet (which has no page number); front matter (possibly including a table of contents) that uses lowercase roman numerals; the main matter, which uses arabic numerals; and back matter, which may include appendices that are each prefixed with a letter and independently numbered. Place this command prior to breaking the page to which the new numbering scheme is to apply. It then persists until changed again.</p><dl> 
<dt><i>type</i></dt> 
<dd>specifies the numbering system to use. It should be one of “<b>Decimal</b>”, “<b>Roman</b>”, “<b>roman</b>”, “<b>Alpha</b>”, or “<b>alpha</b>”. This parameter may be abbreviated to the first letter, whose lettercase determines that used for the numbers where applicable. The ordering used by the alphabetic numbering systems is A-Z ... AA-AZ ... ZA-ZZ. <i>type</i> can also be “<b>.</b>”, which selects no numbering system; you may still provide a <i>prefix.</i></dd> 
<dt><i>prefix</i></dt> 
<dd>specifies text to precede the page number. For example, to number the pages of an appendix “A-1”, “A-2”, and so forth, use a <i>prefix</i> of “<b>A-</b>” and a <i>type</i> of “<b>Decimal</b>”.</dd> 
<dt><i>start</i></dt> 
<dd>determines the page number. It defaults to 1.</dd>
</dl> <dl> 
<dt><b>.pdfpic </b><i>file alignment width height line-length</i></dt> 
 
<dt><b>\X'pdf: pdfpic </b><i>file </i><i>alignment width height line-length</i><b>'</b></dt> 
<dd>Place an image from file <i>file</i> of desired <i>width</i> and <i>height</i> (if <i>height</i> is missing or zero then it is scaled proportionally). If <i>alignment</i> is <b>-L</b> the drawing is left-aligned. If it is <b>-C</b> or <b>-R</b> a <i>line-length</i> greater than the width of the drawing is required as well. If <i>width</i> is specified as zero then the width is scaled in proportion to the height. If both <i>width</i> and <i>height</i> are non-zero the image is scaled to ‘best fit’.</dd>
<dd>The availability of other software on the system, such as <i>PerlMagick</i>, influences the types of image files <i>gropdf</i> can embed in its output.</dd> 
 
<dd> <table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b></b></td> <td style="text-align: center;"><i></i>none</td> <td style="text-align: center;"><i><a href="/docs/linux/man/1-file/">file</a></i>(1)</td> <td style="text-align: center;"><i><a href="/docs/linux/man/1-identify/">identify</a></i>(1)</td> <td style="text-align: center;"><i>Image::Magick</i>(3pm)</td> </tr> <tr> <td><i>.pdf</i></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i>.jpg</i></td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i>.jp2</i></td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><i></i>other</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✗</td> <td style="text-align: center;">✓</td> </tr> </table> </dd> 
 
<dd>See <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5) for a description of the <b>PDFPIC</b> macro, which provides a convenient high-level interface for inclusion of various graphic file formats.</dd></dl>
<dl> 
<dt><b>.pdfswitchtopage </b><i>when name</i></dt> 
 
<dt><b>\X'pdf: switchtopage </b><i>when name</i><b>'</b></dt> 
<dd>Normally each new page is appended to the end of the document, this command allows following pages to be inserted at a <i>‘named’</i> position within the document (see pagename command above). <i>‘when’</i> can be either ‘<i>after</i>’ or ‘<i>before</i>’. If it is omitted it defaults to ‘<i>before</i>’. It should be used at the end of the page before you want the switch to happen. This allows pages such as a TOC to be moved to elsewhere in the document, but more esoteric uses are possible.</dd> 
<dt><b>.pdftransition </b><i>scope mode duration dimension motion direction scale bool</i></dt> 
 
<dt><b>\X'pdf: transition </b><i>scope </i><i>mode duration dimension motion direction scale bool</i><b>'</b></dt> 
<dd>Configure the style of page transitions, as used in “slides” (or “foils”). <i>scope</i> can be either <b>SLIDE</b> or <b>BLOCK</b>. <b>SLIDE</b> applies the transition when a new slide is introduced to the screen; <b>BLOCK</b> applies it to the individual blocks making up the slide.</dd>
<dd><i>mode</i> is the transition type between slides:-</dd><dd><b>Split</b> - Two lines sweep across the screen, revealing the new page. The lines may be either horizontal or vertical and may move inward from the edges of the page or outward from the center, as specified by the <i>dimension</i> and <i>motion</i> entries, respectively. <br/> <b>Blinds</b> - Multiple lines, evenly spaced across the screen, synchronously sweep in the same direction to reveal the new page. The lines may be either horizontal or vertical, as specified by the <i>dimension</i> entry. Horizontal lines move downward; vertical lines move to the right. <br/> <b>Box</b> - A rectangular box sweeps inward from the edges of the page or outward from the center, as specified by the <i>motion</i> entry, revealing the new page. <br/> <b>Wipe</b> - A single line sweeps across the screen from one edge to the other in the direction specified by the <i>direction</i> entry, revealing the new page. <br/> <b>Dissolve</b> - The old page dissolves gradually to reveal the new one. <br/> <b>Glitter</b> - As Dissolve, except that the effect sweeps across the page in a wide band moving from one side of the screen to the other in the direction specified by the <i>direction</i> entry. <br/> <b>R</b> - The new page simply replaces the old one with no special transition effect; the <i>direction</i> entry shall be ignored. <br/> <b>Fly</b> - (PDF 1.5) Changes are flown out or in (as specified by <i>motion</i>), in the direction specified by <i>direction</i>, to or from a location that is offscreen except when <i>direction</i> is <b>None</b>. <br/> <b>Push</b> - (PDF 1.5) The old page slides off the screen while the new page slides in, pushing the old page out in the direction specified by <i>direction</i>. <br/> <b>Cover</b> - (PDF 1.5) The new page slides on to the screen in the direction specified by <i>direction</i>, covering the old page. <br/> <b>Uncover</b> - (PDF 1.5) The old page slides off the screen in the direction specified by <i>direction</i>, uncovering the new page in the direction specified by <i>direction</i>. <br/> <b>Fade</b> - (PDF 1.5) The new page gradually becomes visible through the old one.</dd>
<dd><i>duration</i> is the length of the transition in seconds (default 1).</dd> 
 
<dd><i>dimension</i> (Optional; <b>Split</b> and <b>Blinds</b> transition styles only) The dimension in which the specified transition effect shall occur: <b>H</b> Horizontal, or <b>V</b> Vertical.</dd> 
 
<dd><i>motion</i> (Optional; <b>Split</b>, <b>Box</b> and <b>Fly</b> transition styles only) The direction of motion for the specified transition effect: <b>I</b> Inward from the edges of the page, or <b>O</b> Outward from the center of the page.</dd> 
 
<dd><i>direction</i> (Optional; <b>Wipe</b>, <b>Glitter</b>, <b>Fly</b>, <b>Cover</b>, <b>Uncover</b> and <b>Push</b> transition styles only) The direction in which the specified transition effect shall moves, expressed in degrees counterclockwise starting from a left-to-right direction. If the value is a number, it shall be one of: <b>0</b> = Left to right, <b>90</b> = Bottom to top (Wipe only), <b>180</b> = Right to left (Wipe only), <b>270</b> = Top to bottom, <b>315</b> = Top-left to bottom-right (Glitter only) The value can be <b>None</b>, which is relevant only for the <b>Fly</b> transition when the value of <i>scale</i> is not 1.0.</dd> 
 
<dd><i>scale</i> (Optional; PDF 1.5; <b>Fly</b> transition style only) The starting or ending scale at which the changes shall be drawn. If <i>motion</i> specifies an inward transition, the scale of the changes drawn shall progress from <i>scale</i> to 1.0 over the course of the transition. If <i>motion</i> specifies an outward transition, the scale of the changes drawn shall progress from 1.0 to <i>scale</i> over the course of the transition</dd> 
 
<dd><i>bool</i> (Optional; PDF 1.5; <b>Fly</b> transition style only) If <b>true</b>, the area that shall be flown in is rectangular and opaque.</dd> 
 
<dd>Any of the parameters may be replaced with a &quot;.&quot; which signifies the parameter retains its previous value, also any trailing missing parameters are ignored.</dd> 
 
<dd><b>Note:</b> not all PDF Readers support any or all these transitions.</dd></dl> <h3>Macros</h3>
<p><i>gropdf</i>'s support macros in <i>pdf.tmac</i> define the convenience macros described above. Some features have no direct device extension escape sequence counterpart.</p>
<dl> 
<dt><b>.pdfbookmark </b>[<b>-T </b><i>tag-name</i>] <i>level text</i></dt> 
<dd>Mark the nearest page location as a bookmark, and optionally a named destination as well. <i>Bookmarks</i> populate the outline pane of the reader. They are organized into a hierarchical tree; each level of the tree is numbered, starting at 1, and named as <i>text</i> in the outline. <i>Named destinations</i> permit hyperlink-style navigation within the document. Specifying <b>-T</b> followed by <i>tag-name</i> creates a named destination making the page location eligible as a target named by “<b>.pdfhref L</b> ...”.</dd> 
<dt><b>.pdfhref L</b> <b>-D </b><i>dest </i>[<b>-S</b>]<b> </b>[<b>-P</b> <i>prefix-text</i>] </dt> 
<dd>[<b>-A</b> <i>suffix-text</i>] [<i>link-text</i>] Create a hotspot link to <i>dest,</i> (the <i>tag-name</i>) which a “<b>.pdfbookmark</b> ...” or “<b>.pdfhref M</b> ...” call elsewhere in the document should define. (If the document employs forward references, it must be processed twice; see <i><a href="/docs/linux/man/1-pdfmom/">pdfmom</a></i>(1).) If <i>link-text</i> is omitted the text associated with <i>dest</i>, when it was created, is formatted as the link text. The <b>-P</b> and <b>-A</b> arguments format their successors as text before and after the link text, respectively, without intervening space. Specifying <b>-S</b> prevents <b>pdfhref</b> from “closing” the hotspot, requiring the document (or macro package wrapping <b>pdfhref</b>) to do so itself with “<b>\X'pdf: markend'\m[\*[pdf:curcol]]</b>”.</dd> 
<dt><b>.pdfhref M</b> [<b>-E</b>] [<b>-N</b> <i>tag-name</i>] <i>dest</i></dt> 
<dd>Mark the nearest page location as a destination named (the first word of) <i>dest,</i> which should be unique within a document. Specifying <b>-T</b> followed by <i>tag-name</i> overrides this default. Specifying <b>-E</b> formats <i>dest</i> as text in the document as well.</dd> 
<dt><b>.pdfhref W</b> <b>-D </b><i>uri </i>[<b>-S</b>]<b> </b>[<b>-P</b> <i>prefix-text</i>] </dt> 
<dd>[<b>-A</b> <i>suffix-text</i>] <i>link-text</i> Create a hotspot link to <i>uri,</i> a World Wide Web Universal Resource Identifier (URI). The <b>-P</b> and <b>-A</b> arguments format their successors as text before and after the link text, respectively, without intervening space. Specifying <b>-S</b> prevents <b>pdfhref</b> from “closing” the hotspot, requiring the document (or macro package wrapping <b>pdfhref</b>) to do so itself with “<b>\X'pdf: markend'\m[\*[pdf:curcol]]</b>”.</dd> 
<dt><b>.pdfinfo /</b><i>field content</i><b> </b>...</dt> 
<dd>Define PDF metadata. <i>field</i> may be one of <b>Title</b>, <b>Author</b>, <b>Subject</b>, <b>Keywords</b>, or another datum supported by the PDF standard or your reader. <i>field</i> must be prefixed with a slash.</dd> 
<dt><b>.pdfnote </b>[<b>-T </b><i>title</i>] <i>text</i></dt> 
<dd>Create an annotation in the document. Reader support for this feature varies. Some place an icon at the current position on the page; hovering over the icon reveals any <i>title</i>, while clicking on the icon pops up a window containing <i>text</i>.</dd>
</dl> <h3>Parameters</h3>
<p>The following parameters, shown as <i>roff</i> control lines, affect the operation of <i>gropdf</i>.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center;"><b>Parameter</b></td> <td style="text-align: center;"><b>Purpose</b></td> <td style="text-align: center;"><b>Default</b></td> </tr> <tr> <td>.nr PDFNOTE.WIDTH</td> <td>Set width of annotation icon.</td> <td>1c</td> </tr> <tr> <td>.nr PDFNOTE.HEIGHT</td> <td>Set height of annotation icon.</td> <td>1c</td> </tr> <tr> <td>.ds PDFNOTE.COLOR</td> <td>Set RGB color of annotation icon (RGB)</td> <td>1.00 1.00 0.00</td> </tr> <tr> <td>.ds PDFNOTE.OPACITY</td> <td>Set opacity of annotation icon (decimal value in [0, 1]).</td> <td>0.6</td> </tr> <tr> <td>.nr PDFOUTLINE.FOLDLEVEL</td> <td>Set depth of visible bookmark hierarchy.</td> <td>10000</td> </tr> <tr> <td>.nr PDFHREF.VIEW.LEADING</td> <td>Set position adjustment when clicking bookmark or internal hotspot.</td> <td>5p</td> </tr> <tr> <td>.nr PDFHREF.LEADING</td> <td>Configure size of increased clickable area around a hotspot.</td> <td>2.0p</td> </tr> <tr> <td>.ds PDFHREF.BORDER</td> <td>Configure the border width around a hotspot by specifying two zeroes followed by the desired width in points. . Do not use a scaling unit.</td> <td>0 0 0</td> </tr> <tr> <td>.ds PDFHREF.COLOR</td> <td>Set RGB color of link text.</td> <td>0.00 0.35 0.60</td> </tr>
</table>
<p>In the foregoing, you can also spell “COLOR” in string names as “COLOUR”.</p> <h3>Importing PDF graphics</h3>
<p>If you are importing an image as a PDF file, it must be a single page and the drawing must just fit inside the media size of the PDF file. In <i><a href="/docs/linux/man/1-inkscape/">inkscape</a></i>(1) or <i><a href="/docs/linux/man/1-gimp/">gimp</a></i>(1), for example, make sure the canvas size just fits the image.</p>
<p>The PDF parser <i>gropdf</i> implements has not been rigorously tested with all applications that produce PDF. If you find a single-page PDF which fails to import properly, try processing it with the <i>pdftk</i>(1) program.</p> <pre>pdftk 
<i>existing-file </i>
output 
<i>new-file</i>
</pre><p>You may find that <i>new-file</i> imports successfully.</p><h3>TrueType and other font formats</h3>
<p><i>gropdf</i> does not yet support any font formats besides Adobe Type 1 (PFA or PFB).</p> <h2>Font installation</h2>
<p>For your convenience, <i>groff</i> offers <i>install-font.bash</i>, a shell script that interactively assists the configuration of fonts for use with the GNU <i>troff</i> formatter and the <i>gropdf</i> output driver. See section “Files” below.</p>
<p>The following is a step-by-step font installation guide for <i>gropdf.</i></p>
<dl> 
<dt>•</dt> 
<dd>Convert your font to something <i>groff</i> understands. This is a PostScript Type 1 font in PFA or PFB format, together with an AFM file. A PFA file begins as follows.</dd>
</dl> <pre>%!PS-AdobeFont-1.0:
</pre>
<p>A PFB file contains this string as well, preceded by some non-printing bytes. In the following steps, we will consider the use of CTAN's <a href="https://ctan.org/tex-archive/fonts/brushscr">BrushScriptX-Italic</a> font in PFA format.</p>
<dl> 
<dt>•</dt> 
<dd>Convert the AFM file to a <i>groff</i> font description file with the <i><a href="/docs/linux/man/1-afmtodit/">afmtodit</a></i>(1) program. For instance,</dd>
</dl> <pre>$ 
<b>afmtodit BrushScriptX-Italic.afm text.map BSI</b>
</pre>
<p>converts the Adobe Font Metric file <i>BrushScriptX-Italic.afm</i> to the <i>groff</i> font description file <i>BSI</i>.</p>
<dl> 
 
<dd>If you have a font family which provides regular upright (roman), bold, italic, and bold-italic styles, (where “italic” may be “oblique” or “slanted”), we recommend using <b>R</b>, <b>B</b>, <b>I</b>, and <b>BI</b>, respectively, as suffixes to the <i>groff</i> font family name to enable <i>groff</i>'s font family and style selection features. An example is <i>groff</i>'s built-in support for Times: the font family name is abbreviated as <b>T</b>, and the <i>groff</i> font names are therefore <b>TR</b>, <b>TB</b>, <b>TI</b>, and <b>TBI</b>. In our example, however, the BrushScriptX font is available in a single style only, italic.</dd> 
<dt>•</dt> 
<dd>Install the <i>groff</i> font description file(s) in a <i>devpdf</i> subdirectory in the search path that <i>groff</i> uses for device and font file descriptions. See the <i>GROFF_FONT_PATH</i> entry in section “Environment” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) for the current value of the font search path. While <i>groff</i> doesn't directly use AFM files, it is a good idea to store them alongside its font description files.</dd> 
<dt>•</dt> 
<dd>Register fonts in the <i>devpdf/download</i> file so they can be located for embedding in PDF files <i>gropdf</i> generates. Only the first <i>download</i> file encountered in the font search path is read. If in doubt, copy the default <i>download</i> file (see section “Files” below) to the first directory in the font search path and add your fonts there. The PostScript font name used by <i>gropdf</i> is stored in the <b>internalname</b> field in the <i>groff</i> font description file. (This name does not necessarily resemble the font's file name.) If the font in our example had originated from a foundry named <b>Z</b>, we would add the following line to <i>download</i>.</dd>
</dl> <pre>Z→BrushScriptX-Italic→BrushScriptX-Italic.pfa
</pre>
<p>A tab character, depicted as →, separates the fields. The default foundry has no name: its field is empty and entries corresponding to it start with a tab character, as will the one in our example.</p>
<dl> 
<dt>•</dt> 
<dd>Test the selection and embedding of the new font.</dd>
</dl> <pre>printf &quot;\\f[BSI]Hello, world!\n&quot; | groff -T pdf -P -e &gt;hello.pdf
see hello.pdf
</pre> <h2>Exit status</h2>
<dl> 
<dt>0</dt> 
<dd><i>gropdf</i> successfully produced a PDF document.</dd> 
<dt>1</dt> 
<dd><i>gropdf</i> experienced a critical error, or warnings were emitted and the <b>-W</b> option was specified.</dd> 
<dt>2</dt> 
<dd><i>gropdf</i> could not interpret its command-line arguments.</dd>
</dl> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_FONT_PATH</i></dt> 
<dd>A list of directories in which to seek the selected output device's directory of device and font description files. If, in the <i>download</i> file, the font file has been specified with a full path, no directories are searched. See <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd> 
<dt><i>GROPDF_NOSLIDE</i></dt> 
<dd>If set and evaluates to a true value (to Perl), <i>gropdf</i> ignores commands specific to presentation PDFs, producing a normal PDF instead.</dd> 
<dt><i>GROPDF_OPTIONS</i></dt> 
<dd><i>gropdf</i> interprets the contents of this environment variable as a space-separated list of command-line options. Explicit command-line options override any settings from this environment variable.</dd> 
<dt><i>SOURCE_DATE_EPOCH</i></dt> 
<dd>A timestamp (expressed as seconds since the Unix epoch) to use as the output creation timestamp in place of the current time. The time is converted to human-readable form using Perl's <i>gmtime()</i> function and recorded in a PDF comment.</dd> 
<dt><i>TZ</i></dt> 
<dd>The time zone to use when converting the current time to human-readable form; see <i><a href="/docs/linux/man/3-tzset/">tzset</a></i>(3). If <i>SOURCE_DATE_EPOCH</i> is used, it is always converted to human-readable form using UTC.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/DESC</i></dt> 
<dd>describes the <b>pdf</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>pdf</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/U-</i>F</dt> 
<dd>describes the font from the URW foundry (versus the Adobe default) known as <i>F</i> on device <b>pdf</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/download</i></dt> 
<dd>lists fonts available for embedding within the PDF document (by analogy to the <b>ps</b> device's downloadable font support).</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/Foundry</i></dt> 
<dd>is a data file used by the <i>groff</i> build system to locate PostScript Type 1 fonts.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/symbolsl.afm</i></dt> 
<dd>provides metrics for the slanted symbol font known to <i>groff</i> as <b>SS</b>. These data facilitate use of the font with non-<i>groff</i> software.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/symbolsl.pfb</i></dt> 
<dd>supplies the slanted symbol font known to <i>groff</i> as <b>SS</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/enc/text.enc</i></dt> 
<dd>describes the encoding scheme used by most PostScript Type 1 fonts; the <b>encoding</b> directive of font description files for the <b>pdf</b> device refers to it.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devpdf/generate/symbolsl.sfd</i></dt> 
<dd>is the source form of the <i>symbolsl.pfb</i> font, in spline font database (SFD) format.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/pdf.tmac</i></dt> 
<dd>defines macros for use with the <b>pdf</b> output device. It is automatically loaded by <i>troffrc</i> when the <b>pdf</b> output device is selected.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/pdfpic.tmac</i></dt> 
<dd>defines the <b>PDFPIC</b> macro for embedding images in a document; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5). It is automatically loaded by <i>troffrc.</i></dd> 
<dt><i>/usr/share/doc/groff-base/examples/install-font.bash</i></dt> 
<dd>This script, contributed by <i>mom</i> macro package author Peter Schaffter and long available at his web site, assists with making TrueType (<i>.ttf</i>), OpenType (<i>.otf</i>), and PostScript Type 1 (<i>.pfa</i>, <i>.pfb</i>) fonts available to <i>groff</i>.</dd>
<dd>Change to its directory and run “<b>bash install-font.bash -H</b>” for a man page-like description of its features and operation.</dd></dl> <h2>Authors</h2>
<p><i>gropdf</i> was written and is maintained by <a href="mailto:deri@chuzzlewit.myzen.co.uk">Deri James</a>.</p> <h2>See also</h2>
<dl> 
<dt><i>/usr/share/doc/groff-base/sboxes/msboxes.ms</i></dt> 
 
<dt><i>/usr/share/doc/groff-base/sboxes/msboxes.pdf</i></dt> 
<dd>“Using PDF boxes with <i>groff</i> and the <i>ms</i> macros”, by Deri James.</dd> 
<dt><i>present.tmac</i></dt> 
<dd>is part of <a href="https://bob.diertens.org/corner/useful/gpresent/"><i>gpresent</i></a>, a software package by Bob Diertens that works with <i>groff</i> to produce presentations (“foils”, or “slide decks”).</dd>
</dl>
<p><i><a href="/docs/linux/man/1-afmtodit/">afmtodit</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5), <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)</p>
