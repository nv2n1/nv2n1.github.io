---

title: "hpftodit(1)"
name: "hpftodit"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpftodit/"
description: "hpftodit – create font description files for use with groff and grolj4"
---

<p>hpftodit - create font description files for use with <i>groff</i> and <i>grolj4</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>hpftodit</code></td> <td>[<b>-aqs</b>] [<b>-i </b><i>n</i>] <i>tfm-file</i> <i>map-file</i> <i>font-description</i></td> </tr>
</table><table> <tr> <td><code>hpftodit</code></td> <td><b>-d</b> <i>tfm-file</i> [<i>map-file</i>]</td> </tr>
</table><table> <tr> <td><code>hpftodit</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>hpftodit</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>hpftodit</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>hpftodit</i> creates a font description file for use with a Hewlett-Packard LaserJet 4-series (or newer) printer and the <i><a href="/docs/linux/man/1-grolj4/">grolj4</a></i>(1) output driver of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), using data from an HP tagged font metric (TFM) file. <i>tfm-file</i> is the name of the font's TFM file; Intellifont and TrueType TFM files are supported, but symbol set TFM files are not. <i>map-file</i> is a file giving the <i>groff</i> special character identifiers for glyphs in the font; this file should consist of a sequence of lines of the form</p> <pre><i>m u c1 c2 </i>... [#<i> comment</i>]
</pre><p>where <i>m</i> is a decimal integer giving the glyph's MSL (Master Symbol List) number, <i>u</i> is a hexadecimal integer giving its Unicode character code, and <i>c1</i>, <i>c2</i>, ... are its <i>groff</i> glyph names (see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) for a list). The values can be separated by any number of spaces and/or tabs. The Unicode value must use uppercase hexadecimal digits A–F, and must lack a leading “<b>0x</b>”, “<b>u</b>”, or “<b>U+</b>”. Unicode values corresponding to composite glyphs are decomposed; that is “<b>u00C0</b>” becomes “<b>u0041_0300</b>”. A glyph without a <i>groff</i> special character identifier may be named <b>u</b><i>XXXX</i> if the glyph corresponds to a Unicode value, or as an unnamed glyph “<b>---</b>”. If the given Unicode value is in the Private Use Area (PUA) (0xE000–0xF8FF), the glyph is included as an unnamed glyph. Refer to <i>groff_diff</i>(1) for additional information about unnamed glyphs and how to access them.</p><p>Blank lines and lines beginning with “<b>#</b>” are ignored. A “<b>#</b>” following one or more <i>groff</i> names begins a comment. Because “<b>#</b>” is a valid <i>groff</i> name, it must appear first in a list of <i>groff</i> names if a comment is included, as in</p> <pre>3   0023   #   # number sign
</pre><p>or</p><pre>3   0023   # sh   # number sign
</pre><p>whereas in</p><pre>3   0023   sh #   # number sign
</pre><p>the first “<b>#</b>” is interpreted as the beginning of the comment.</p><p><i>hpftodit</i> writes output to <i>font-description,</i> a file named for the intended <i>groff</i> font name; if this operand is “<b>-</b>”, <i>hpftodit</i> writes to the standard output stream. The <b>-i</b> option directs <i>hpftodit</i> to automatically generate an italic correction, a left italic correction, and a subscript correction for each glyph. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Include glyphs in the TFM file that are not included in <i>map-file</i>. A glyph with corresponding Unicode value is given the name u<i>XXXX</i>; a glyph without a Unicode value is included as an unnamed glyph “---”. A glyph with a Unicode value in the Private Use Area (0xE000–0xF8FF) is also included as an unnamed glyph.</dd>
<dd>This option provides a simple means of adding Unicode-named and unnamed glyphs to a font without including them in the map file, but it affords little control over which glyphs are placed in a regular font and which are placed in a special font. The presence or absence of the <b>-s</b> option has some effect on which glyphs are included: without it, only the “text” symbol sets are searched for matching glyphs; with it, only the “mathematical” symbol sets are searched. Nonetheless, restricting the symbol sets searched isn't very selective—many glyphs are placed in both regular and special fonts. Normally, <b>-a</b> should be used only as a last resort.</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>Dump information about the TFM file to the standard output stream; use this to ensure that a TFM file is a proper match for a font, and that its contents are suitable. The information includes the values of important TFM tags and a listing (by MSL number for Intellifont TFM files or by Unicode value for TrueType TFM files) of the glyphs included in the TFM file. The unit of measure “DU” for some tags indicates design units; there are 8782 design units per em for Intellifont fonts, and 2048 design units per em for TrueType fonts. Note that the accessibility of a glyph depends on its inclusion in a symbol set; some TFM files list many glyphs but only a few symbol sets.</dd>
<dd>The glyph listing includes the glyph index within the TFM file, the MSL or Unicode value, and the symbol set and character code that will be used to print the glyph. If <i>map-file</i> is given, <i>groff</i> names are given for matching glyphs. If only the glyph index and MSL or Unicode value are given, the glyph does not appear in any supported symbol set and cannot be printed.</dd> 
 
<dd>With the <b>-d</b> option, <i>map-file</i> is optional, and <i>output-font</i> is ignored if given.</dd></dl>
<dl> 
<dt><b>-i </b><i>n</i></dt> 
<dd>Generate an italic correction for each glyph so that its width plus its italic correction is equal to <i>n</i> thousandths of an em plus the amount by which the right edge of the glyphs's bounding box is to the right of its origin. The minimum value <i>hpftodit</i> will write is zero.</dd>
<dd>Also generate a subscript correction equal to the product of the tangent of the slant of the font and four fifths of the x-height of the font. If a subscript correction greater than the italic correction would result, use a subscript correction equal to the italic correction instead.</dd> 
 
<dd>Also generate a left italic correction for each glyph equal to <i>n</i> thousandths of an em plus the amount by which the left edge of the glyphs's bounding box is to the left of its origin. The left italic correction may be negative.</dd> 
 
<dd>This option normally is needed only with italic or oblique fonts; a value of 50 (0.05 em) usually is a reasonable choice.</dd></dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>Suppress warnings about glyphs in the map file that were not found in the TFM file. Warnings never are given for unnamed glyphs or by glyphs named by their Unicode values. This option is useful when sending the output of <i>hpftodit</i> to the standard output stream.</dd> 
<dt><b>-s</b></dt> 
<dd>Add the <b>special</b> directive to the font description file, affecting the order in which HP symbol sets are searched for each glyph. Without this option, the “text” sets are searched before the “mathematical” symbol sets. With it, the search order is reversed.</dd>
</dl> <h2>Exit status</h2>
<p><i>hpftodit</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/DESC</i></dt> 
<dd>describes the <b>lj4</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>lj4</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/Makefile</i></dt> 
<dd>is a <i><a href="/docs/linux/man/1-make/">make</a></i>(1) script that uses <i><a href="/docs/linux/man/1-hpftodit/">hpftodit</a></i>(1) to prepare the <i>groff</i> font description files above from HP TFM data; it can be used to regenerate them in the event the TFM files are updated.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/special.awk</i></dt> 
<dd>is an <i><a href="/docs/linux/man/1-awk/">awk</a></i>(1) script that corrects the Intellifont-based height metrics for several glyphs in the <b>S</b> (special) font for TrueType CG Times used in the HP LaserJet 4000 and later.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/special.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/symbol.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/text.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devlj4/generate/wingdings.map</i></dt> 
<dd>map MSL indices and HP Unicode PUA assignments to <i>groff</i> special character identifiers.</dd>
</dl> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i>groff_diff</i>(1), <i><a href="/docs/linux/man/1-grolj4/">grolj4</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</p>
