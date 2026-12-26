---

title: "grolj4(1)"
name: "grolj4"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grolj4/"
description: "grolj4 – groff output driver for HP LaserJet 4 and compatible printers"
---

<p>grolj4 - <i>groff</i> output driver for HP LaserJet 4 and compatible printers</p> <h2>Synopsis</h2>
<table> <tr> <td><code>grolj4</code></td> <td>[<b>-l</b>] [<b>-c </b><i>num-copies</i>] [<b>-d</b> [<i>n</i>]] [<b>-F </b><i>font-directory</i>] [<b>-p </b><i>paper-format</i>] [<b>-w </b><i>line-width</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>grolj4</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>grolj4</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>grolj4</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p>This GNU <i>roff</i> output driver translates the output of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) into a PCL5 format suitable for a Hewlett-Packard LaserJet 4 printer. Normally, <i>grolj4</i> is invoked by <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) when the latter is given the “<b>-T lj4</b>” option. (In this installation, <b>ps</b> is the default output device.) Use <i>groff</i>'s <b>-P</b> option to pass any options shown above to <i>grolj4</i>. If no <i>file</i> arguments are given, or if <i>file</i> is “-”, <i>grolj4</i> reads the standard input stream. It writes to the standard output stream.</p> <h3>Typefaces</h3>
<p><i>grolj4</i> supports the standard four styles: <b>R</b> (roman), <b>I</b> (<i>italic</i>), <b>B</b> (<b>bold</b>), and <b>BI</b> (<b><i>bold-italic</i></b>). Fonts are grouped into families <b>A</b>, <b>C</b>, <b>G</b>, <b>O</b>, <b>T</b>, <b>TN</b>, <b>U</b>, and <b>UC</b> having members in each style. For the convenience of a consistent font repertoire in <i>groff</i>, <i>lj4.tmac</i> (see section “Files” below) uses <b>ftr</b> requests to remap <b>H</b> (“Helvetica”) font names to the <b>U</b> names shown below.</p> <dl> 
<dt><b>AB</b></dt> 
<dd> <p>Arial Bold</p>  </dd> 
<dt><b>ABI</b></dt> 
<dd> <p>Arial Bold Italic</p>  </dd> 
<dt><b>AI</b></dt> 
<dd> <p>Arial Italic</p>  </dd> 
<dt><b>AR</b></dt> 
<dd> <p>Arial Roman</p>  </dd> 
<dt><b>CB</b></dt> 
<dd> <p>Courier Bold</p>  </dd> 
<dt><b>CBI</b></dt> 
<dd> <p>Courier Bold Italic</p>  </dd> 
<dt><b>CI</b></dt> 
<dd> <p>Courier Italic</p>  </dd> 
<dt><b>CR</b></dt> 
<dd> <p>Courier Roman</p>  </dd> 
<dt><b>GB</b></dt> 
<dd> <p>Garamond Halbfett</p>  </dd> 
<dt><b>GBI</b></dt> 
<dd> <p>Garamond Kursiv Halbfett</p>  </dd> 
<dt><b>GI</b></dt> 
<dd> <p>Garamond Kursiv</p>  </dd> 
<dt><b>GR</b></dt> 
<dd> <p>Garamond Antiqua</p>  </dd> 
<dt><b>OB</b></dt> 
<dd> <p>CG Omega Bold</p>  </dd> 
<dt><b>OBI</b></dt> 
<dd> <p>CG Omega Bold Italic</p>  </dd> 
<dt><b>OI</b></dt> 
<dd> <p>CG Omega Italic</p>  </dd> 
<dt><b>OR</b></dt> 
<dd> <p>CG Omega Roman</p> </dd> 
<dt><b>OB</b></dt> 
<dd> <p>CG Omega Bold</p>  </dd> 
<dt><b>OBI</b></dt> 
<dd> <p>CG Omega Bold Italic</p>  </dd> 
<dt><b>OI</b></dt> 
<dd> <p>CG Omega Italic</p>  </dd> 
<dt><b>OR</b></dt> 
<dd> <p>CG Omega Roman</p>  </dd> 
<dt><b>TB</b></dt> 
<dd> <p>CG Times Bold</p>  </dd> 
<dt><b>TBI</b></dt> 
<dd> <p>CG Times Bold Italic</p>  </dd> 
<dt><b>TI</b></dt> 
<dd> <p>CG Times Italic</p>  </dd> 
<dt><b>TR</b></dt> 
<dd> <p>CG Times Roman</p>  </dd> 
<dt><b>TNRB</b></dt> 
<dd> <p>M Times Bold</p>  </dd> 
<dt><b>TNRBI</b></dt> 
<dd> <p>M Times Bold Italic</p>  </dd> 
<dt><b>TNRI</b></dt> 
<dd> <p>M Times Italic</p>  </dd> 
<dt><b>TNRR</b></dt> 
<dd> <p>M Times Roman</p>  </dd> 
<dt><b>UB</b></dt> 
<dd> <p>Univers Bold</p>  </dd> 
<dt><b>UBI</b></dt> 
<dd> <p>Univers Bold Italic</p>  </dd> 
<dt><b>UI</b></dt> 
<dd> <p>Univers Medium Italic</p>  </dd> 
<dt><b>UR</b></dt> 
<dd> <p>Univers Medium</p>  </dd> 
<dt><b>UCB</b></dt> 
<dd> <p>Univers Condensed Bold</p>  </dd> 
<dt><b>UCBI</b></dt> 
<dd> <p>Univers Condensed Bold Italic</p>  </dd> 
<dt><b>UCI</b></dt> 
<dd> <p>Univers Condensed Medium Italic</p>  </dd> 
<dt><b>UCR</b></dt> 
<dd> <p>Univers Condensed Medium</p>  </dd>
</dl> <p>The following fonts are not members of a family.</p> <dl> 
<dt><b>ALBB</b></dt> 
<dd> <p>Albertus Extra Bold</p>  </dd> 
<dt><b>ALBR</b></dt> 
<dd> <p>Albertus Medium</p>  </dd> 
<dt><b>AOB</b></dt> 
<dd> <p>Antique Olive Bold</p> </dd> 
<dt><b>AOI</b></dt> 
<dd> <p>Antique Olive Italic</p> </dd> 
<dt><b>AOR</b></dt> 
<dd> <p>Antique Olive Roman</p> </dd> 
<dt><b>CLARENDON</b></dt> 
<dd> <p>Clarendon</p> </dd> 
<dt><b>CORONET</b></dt> 
<dd> <p>Coronet</p> </dd> 
<dt><b>LGB</b></dt> 
<dd> <p>Letter Gothic Bold</p> </dd> 
<dt><b>LGI</b></dt> 
<dd> <p>Letter Gothic Italic</p> </dd> 
<dt><b>LGR</b></dt> 
<dd> <p>Letter Gothic Roman</p> </dd> 
<dt><b>MARIGOLD</b></dt> 
<dd> <p>Marigold</p> </dd>
</dl> <p>The special font is <b>S</b> (PostScript Symbol); <b>SYMBOL</b> (M Symbol), and <b>WINGDINGS</b> (Wingdings) are also available but not mounted by default.</p> <h3>Paper format and device description file</h3>
<p><i>grolj4</i> supports paper formats “<b>A4</b>”, “<b>B5</b>”, “<b>C5</b>”, “<b>com10</b>”, “<b>DL</b>”, “<b>executive</b>”, “<b>legal</b>”, “<b>letter</b>”, and “<b>monarch</b>”. These are matched case-insensitively. The <b>-p</b> option overrides any setting in the device description file <i>DESC</i>. If neither specifies a paper format, “letter” is assumed.</p> <h3>Font description files</h3>
<p><i>grolj4</i> recognizes four font description file directives in addition to those documented in <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p>
<dl> 
<dt><b>pclweight </b><i>n</i></dt> 
<dd>Set the stroke weight to <i>n</i>, an integer in the range -7 to +7; the default is 0.</dd> 
<dt><b>pclstyle </b><i>n</i></dt> 
<dd>Set the style to <i>n</i>, an integer in the range 0 to 32767; the default is 0.</dd> 
<dt><b>pclproportional </b><i>n</i></dt> 
<dd>Set the proportional spacing Boolean flag to <i>n</i>, which can be either 0 or 1; the default is 0.</dd> 
<dt><b>pcltypeface </b><i>n</i></dt> 
<dd>Set the typeface family to <i>n</i>, an integer in the range 0 to 65535; the default is 0.</dd>
</dl> <h3>Drawing commands</h3>
<p>An additional drawing command is recognized as an extension to those documented in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</p>
<dl> 
<dt><b>\D'R </b><i>dh dv</i><b>'</b></dt> 
<dd>Draw a rule (solid black rectangle) with one corner at the drawing position, and the diagonally opposite corner at the drawing position +(<i>dh</i>,<i>dv</i>), at which the drawing position will be afterward. This generates a PCL fill rectangle command, and so will work on printers that do not support HP-GL/2, unlike the other <b>\D</b> commands.</dd>
</dl> <h3>Fonts</h3>
<p>Nominally, HP LaserJet 4-series and newer printers have the same internal fonts. 45 fonts are scalable from 0.25 to 999.75 points in 0.25-point increments. A Lineprinter font is available only at 8.5 points.</p>
<p>The LaserJet font files included with <i>groff</i> assume that all printers since the LaserJet 4 are identical. There are some differences between fonts in the earlier and more recent printers, however. The LaserJet 4 printer used Agfa Intellifont technology for 35 of the internal scalable fonts; the remaining 10 scalable fonts were TrueType. Beginning with the LaserJet 4000-series printers introduced in 1997, all scalable internal fonts have been TrueType. The number of printable glyphs differs slightly between Intellifont and TrueType fonts (generally, the TrueType fonts include more glyphs), and there are some minor differences in glyph metrics. Differences among printer models are described in the <i>PCL 5 Comparison Guide</i> and the <i>PCL 5 Comparison Guide Addendum</i> (for printers introduced since approximately 2001).</p>
<p>LaserJet printers reference a glyph by a combination of a 256-glyph symbol set and an index within that symbol set. Many glyphs appear in more than one symbol set; all combinations of symbol set and index that reference the same glyph are equivalent. For each glyph, <i><a href="/docs/linux/man/1-hpftodit/">hpftodit</a></i>(1) searches a list of symbol sets, and selects the first set that contains the glyph. The printing code generated by <i>hpftodit</i> is an integer that encodes a numerical value for the symbol set in the high byte(s), and the index in the low byte. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5) for a complete description of the font file format; symbol sets are described in greater detail in the <i>PCL 5 Printer Language Technical Reference Manual</i>.</p>
<p>Two of the scalable fonts, Symbol and Wingdings, are bound to 256-glyph symbol sets; the remaining scalable fonts, as well as the Lineprinter font, support numerous symbol sets, sufficient to enable printing of more than 600 glyphs.</p>
<p>The metrics generated by <i>hpftodit</i> assume that the <i>DESC</i> file contains values of 1200 for <i>res</i> and 6350 for <i>unitwidth</i>, or any combination (e.g., 2400 and 3175) for which <i>res</i> × <i>unitwidth</i> = 7620000. Although HP PCL 5 LaserJet printers support an internal resolution of 7200 units per inch, they use a 16-bit signed integer for positioning; if <b>devlj4</b> is to support U.S. ledger paper (11 in × 17 in; in = inch), the maximum usable resolution is 32767 ÷ 17, or 1927 units per inch, which rounds down to 1200 units per inch. If the largest required paper dimension is less (e.g., 8.5 in × 11 in, or A5), a greater <i>res</i> (and lesser <i>unitwidth</i>) can be specified.</p>
<p>Font metrics for Intellifont fonts were provided by Tagged Font Metric (TFM) files originally developed by Agfa/Compugraphic. The TFM files provided for these fonts supported 600+ glyphs and contained extensive lists of kerning pairs.</p>
<p>To accommodate developers who had become accustomed to TFM files, HP also provided TFM files for the 10 TrueType fonts included in the LaserJet 4. The TFM files for TrueType fonts generally included less information than the Intellifont TFMs, supporting fewer glyphs, and in most cases, providing no kerning information. By the time the LaserJet 4000 printer was introduced, most developers had migrated to other means of obtaining font metrics, and support for new TFM files was very limited. The TFM files provided for the TrueType fonts in the LaserJet 4000 support only the ISO Latin-2 (8859-2) symbol set, and include no kerning information; consequently, they are of little value for any but the most rudimentary documents.</p>
<p>Because the Intellifont TFM files contain considerably more information, they generally are preferable to the TrueType TFM files even for use with the TrueType fonts in the newer printers. The metrics for the TrueType fonts are very close, though not identical, to those for the earlier Intellifont fonts of the same names. Although most output using the Intellifont metrics with the newer printers is quite acceptable, a few glyphs may fail to print as expected. The differences in glyph metrics may be particularly noticeable with composite parentheses, brackets, and braces used by <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1). A script, located in <i>/usr/share/groff/1.24.1/font/devlj4/generate</i>, can be used to adjust the metrics for these glyphs in the special font “S” for use with printers that have all TrueType fonts.</p>
<p>At the time HP last supported TFM files, only version 1.0 of the Unicode standard was available. Consequently, many glyphs lacking assigned code points were assigned by HP to the Private Use Area (PUA). Later versions of the Unicode standard included code points outside the PUA for many of these glyphs. The HP-supplied TrueType TFM files use the PUA assignments; TFM files generated from more recent TrueType font files require the later Unicode values to access the same glyphs. Consequently, two different mapping files may be required: one for the HP-supplied TFM files, and one for more recent TFM files.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-c </b><i>num-copies</i></dt> 
<dd>Format <i>num-copies</i> copies of each page.</dd> 
<dt><b>-d</b> [<i>n</i>]</dt> 
<dd>Use duplex mode <i>n</i>: 1 is long-side binding (default), and 2 is short-side binding.</dd> 
<dt><b>-F</b><i> font-directory</i></dt> 
<dd>Prepend directory <i>font-directory</i>/dev<i>name</i> to the search path for font and device description files; <i>name</i> is the name of the device, usually <b>lj4</b>.</dd> 
<dt><b>-l</b></dt> 
<dd>Format the document in landscape orientation.</dd> 
<dt><b>-p</b><i> paper-format</i></dt> 
<dd>Set the paper format to <i>paper-format</i>, which must be a valid paper format as described above.</dd> 
<dt><b>-w</b><i> line-width</i></dt> 
<dd>Set the default line thickness to <i>line-width</i> thousandths of an em; the default is <b>40</b> (0.04 em).</dd>
</dl> <h2>Exit status</h2>
<p><i>grolj4</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Environment</h2>
<dl> 
<dt><i>GROFF_FONT_PATH</i></dt> 
<dd>lists directories in which to seek the selected output device's directory of device and font description files. See <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/DESC</i></dt> 
<dd>describes the <b>lj4</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>lj4</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/tmac/lj4.tmac</i></dt> 
<dd>defines macros for use with the <b>lj4</b> output device. It is automatically loaded by <i>troffrc</i> when the <b>lj4</b> output device is selected.</dd>
</dl> <h2>Bugs</h2>
<p>Small dots.</p> <h2>See also</h2>
<p><a href="http://www.hp.com/ctg/Manual/bpl13210.pdf"><i>HP PCL/PJL Reference:</i> <i>PCL 5 Printer Language Technical Reference Manual,</i> <i>Part I</i></a></p>
<p><i><a href="/docs/linux/man/1-hpftodit/">hpftodit</a></i>(1), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5), <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
