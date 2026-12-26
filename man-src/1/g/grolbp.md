---

title: "grolbp(1)"
name: "grolbp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grolbp/"
description: "grolbp – groff output driver for Canon CaPSL printers"
---

<p>grolbp - <i>groff</i> output driver for Canon CaPSL printers</p> <h2>Synopsis</h2>
<table> <tr> <td><code>grolbp</code></td> <td>[<b>-l</b>] [<b>-c </b><i>num-copies</i>] [<b>-F </b><i>font-directory</i>] [<b>-o </b><i>orientation</i>] [<b>-p </b><i>paper-format</i>] [<b>-w </b><i>width</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>grolbp</code></td> <td>[<b>--copies=</b><i>num-copies</i>] [<b>--fontdir=</b><i>font-directory</i>] [<b>--landscape</b>] [<b>--linewidth=</b><i>width</i>] [<b>--orientation=</b><i>orientation</i>] [<b>--papersize=</b><i>paper-format</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>grolbp</code></td> <td><b>-h</b></td> </tr>
</table><table> <tr> <td><code>grolbp</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>grolbp</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>grolbp</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p>This GNU <i>roff</i> output driver translates the output of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) into a CaPSL and VDM format suitable for Canon LBP-4 and LBP-8 printers. Normally, <i>grolbp</i> is invoked by <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) when the latter is given the “<b>-T lbp</b>” option. (In this installation, <b>ps</b> is the default output device.) Use <i>groff</i>'s <b>-P</b> option to pass any options shown above to <i>grolbp</i>. If no <i>file</i> arguments are given, or if <i>file</i> is “-”, <i>grolbp</i> reads the standard input stream. It writes to the standard output stream.</p> <h3>Typefaces</h3>
<p>The driver supports the Dutch, Swiss, and Swiss-Narrow scalable typefaces, each in the regular, bold, italic, and bold-italic styles. Additionally, the bitmapped, monospaced Courier and Elite typefaces are available in regular, bold, and italic styles; Courier at 8 and 12 points, Elite at 8 and 10 points. The following chart summarizes the <i>groff</i> font names used to access them.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Typeface </b></td> <td style="text-align: center;"><b> Roman </b></td> <td style="text-align: center;"><b> Bold </b></td> <td style="text-align: center;"><b> Italic </b></td> <td style="text-align: center;"><b> Bold-Italic</b></td> </tr> <tr> <td>Dutch </td> <td> TR </td> <td> TB </td> <td> TI </td> <td> TBI</td> </tr> <tr> <td>Swiss </td> <td> HR </td> <td> HB </td> <td> HI </td> <td> HBI</td> </tr> <tr> <td>Swiss Narrow </td> <td> HNR </td> <td> HNB </td> <td> HNI </td> <td> HNBI</td> </tr> <tr> <td>Courier </td> <td> CR </td> <td> CB </td> <td> CI </td> </tr> <tr> <td>Elite </td> <td> ER </td> <td> EB </td> <td> EI </td> </tr>
</table> <h3>Paper format, orientation, and device description file</h3>
<p><i>grolbp</i> supports paper formats “<b>A4</b>”, “<b>letter</b>”, “<b>legal</b>”, and “<b>executive</b>”. These are matched case-insensitively. The <b>-p</b>, <b>--papersize</b> option overrides any setting in the device description file <i>DESC</i>. If neither specifies a paper format, A4 is assumed.</p>
<p>In its <i>DESC</i> file, <i>grolbp</i> (case-insensitively) recognizes an <b>orientation</b> directive accepting one mandatory argument, <b>portrait</b> or <b>landscape</b>. The first valid orientation directive encountered controls. The <b>-l</b>, <b>-o</b>, and <b>--orientation</b> command-line options override any setting in <i>DESC</i>. If none of the foregoing specify the orientation, portrait is assumed.</p> <h3>Font description files</h3>
<p>In addition to the font description file directives documented in <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5), <i>grolbp</i> recognizes <b>lbpname</b>, which maps the <i>groff</i> font name to the font name used internally by the printer. Its syntax is as follows.</p> <pre>lbpname <i>printer-font-name</i>
</pre><p><b>lbpname</b>'s argument is case-sensitive. The printer's font names are encoded as follows.</p><p>For bitmapped fonts, <i>printer-font_name</i> has the form <b>N</b>⟨<i>base-font-name</i>⟩⟨<i>font-style</i>⟩. <i>base-font-name</i> is the font name as it appears in the printer's font listings without the first letter, up to (but not including) the font size. <i>font-style</i> can be one of the letters <b>R</b>, <b>I</b>, or <b>B</b>, indicating the roman, italic, and bold styles, respectively. For instance, if the printer's “font listing A” shows “Nelite12I.ISO_USA”, the corresponding entry in the <i>groff</i> font description file is “<b>lbpname NeliteI</b>”. You may need to modify <i>grolbp</i> to add support for new bitmapped fonts, since the available font names and font sizes of bitmapped fonts (as documented above) are hard-coded into the program. <br/>
</p>
<p>For scalable fonts, <i>printer-font-name</i> is identical to the font name as it appears in the printer's “font listing A”. For instance, to select the “Swiss” font in bold-italic style, which appears in the font listing as “Swiss-BoldOblique”, “<b>lbpname Swiss-BoldOblique</b>” is the required directive, and this is what we find in the <i>groff</i> font description file <i>HBI</i> for the <b>lbp</b> device.</p> <h3>Drawing commands</h3>
<p>For compatibility with <i><a href="/docs/linux/man/1-grolj4/">grolj4</a></i>(1), an additional drawing command is available.</p>
<dl> 
<dt><b>\D'R </b><i>dh dv</i><b>'</b></dt> 
<dd>Draw a rule (solid black rectangle) with one corner at the drawing position, and the diagonally opposite corner at the drawing position +(<i>dh</i>,<i>dv</i>).</dd>
</dl> <h2>Options</h2>
<p><b>-h</b> and <b>--help</b> display a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-c</b><i> num-copies</i></dt> 
 
<dt><b>--copies=</b><i>num-copies</i></dt> 
<dd>Produce <i>num-copies</i> copies of each page.</dd> 
<dt><b>-F</b><i> font-directory</i></dt> 
 
<dt><b>--fontdir=</b><i>font-directory</i></dt> 
<dd>Prepend directory font-directory<i>/dev</i>name to the search path for font and device description files; <i>name</i> is the name of the device, usually <b>lbp</b>.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--landscape</b></dt> 
<dd>Format the document in landscape orientation.</dd> 
<dt><b>-o</b><i> orientation</i></dt> 
 
<dt><b>--orientation=</b><i>orientation</i></dt> 
<dd>Format the document in the given <i>orientation</i>, which must be “<b>portrait</b>” or “<b>landscape</b>”.</dd> 
<dt><b>-p</b><i> paper-format</i></dt> 
 
<dt><b>--papersize=</b><i>paper-format</i></dt> 
<dd>Set the paper format to <i>paper-format</i>, which must be a valid paper format as described above.</dd> 
<dt><b>-w</b><i> width</i></dt> 
 
<dt><b>--linewidth=</b><i>width</i></dt> 
<dd>Set the default line thickness to <i>width</i> thousandths of an em; the default is <b>40</b> (0.04 em).</dd>
</dl> <h2>Exit status</h2>
<p><i>grolbp</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_FONT_PATH</i></dt> 
<dd>lists directories in which to seek the selected output device's directory of device and font description files. See <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devlbp/DESC</i></dt> 
<dd>describes the <b>lbp</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlbp/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>lbp</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/lbp.tmac</i></dt> 
<dd>defines macros for use with the <b>lbp</b> output device. It is automatically loaded by <i>troffrc</i> when the <b>lbp</b> output device is selected.</dd>
</dl> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5), <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
