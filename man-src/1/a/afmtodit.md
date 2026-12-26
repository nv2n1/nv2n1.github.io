---

title: "afmtodit(1)"
name: "afmtodit"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afmtodit/"
description: "afmtodit – adapt Adobe Font Metrics files for groff PostScript and PDF output"
---

<p>afmtodit - adapt Adobe Font Metrics files for <i>groff</i> PostScript and PDF output</p> <h2>Synopsis</h2>
<table> <tr> <td><code>afmtodit</code></td> <td>[<b>-ckmnqsx</b>] [<b>-a </b><i>slant</i>] [<b>-d </b><i>device-description-file</i>] [<b>-e </b><i>encoding-file</i>] [<b>-f </b><i>internal-name</i>] [<b>-i </b><i>italic-correction-factor</i>] [<b>-o </b><i>output-file</i>] [<b>-w </b><i>space-width</i>] <i>afm-file</i> <i>map-file</i> <i>font-description-file</i></td> </tr>
</table><table> <tr> <td><code>afmtodit</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>afmtodit</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>afmtodit</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>afmtodit</i> generates a font description file for use with <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)'s <b>ps</b> and <b>pdf</b> output devices from an Adobe Font Metric file, <i>afm-file</i>. <i>map-file</i> associates a <i>groff</i> ordinary or special character name with a PostScript glyph name. Output is written in <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5) format to <i>font-description-file,</i> a file named for the intended <i>groff</i> font name (but see the <b>-o</b> option).</p>
<p><i>map-file</i> should contain a sequence of lines of the form</p> <pre><i>ps-glyph groff-char</i>
</pre><p>where <i>ps-glyph</i> is the PostScript glyph name and <i>groff-char</i> is a <i>groff</i> ordinary (if of unit length) or special (if longer) character identifier. The same <i>ps-glyph</i> can occur multiple times in the file; each <i>groff-char</i> must occur at most once. Lines starting with “#” and blank lines are ignored. If the file isn't found in the current directory, it is sought in the <i>devps/generate</i> subdirectory of the default font directory.</p><p>If a PostScript glyph is not mentioned in <i>map-file</i>, and a <i>groff</i> character name can't be deduced using the Adobe Glyph List (AGL, built into <i>afmtodit</i>), then <i>afmtodit</i> puts the PostScript glyph into the <i>groff</i> font description file as an unnamed glyph which can only be accessed by the “\N” escape sequence in a <i>roff</i> document. In particular, this is true for glyph variants named in the form “<i>foo</i>.<i>bar</i>”; all glyph names containing one or more periods are mapped to unnamed entities. Unless <b>-e</b> is specified, the encoding defined in the AFM file (i.e., entries with non-negative codes) is used. Refer to section “Using Symbols” in <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual, or <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7), which describe how <i>groff</i> character identifiers are constructed.</p>
<p>Glyphs not encoded in the AFM file (i.e., entries indexed as “-1”) are still available in <i>groff</i>; they get glyph index values greater than 255 (or greater than the biggest code used in the AFM file in the unlikely case that it is greater than 255) in the <i>groff</i> font description file. Unencoded glyph indices don't have a specific order; it is best to access them only via special character identifiers.</p>
<p>If the font file proper (not just its metrics) is available, listing it in the files <i>/usr/share/groff/1.24.1/font/devps/download</i> and <i>/usr/share/groff/1.24.1/font/devpdf/download</i> enables it to be embedded in the output produced by <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1) and <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), respectively.</p>
<p>If the <b>-i</b> option is used, <i>afmtodit</i> automatically generates an italic correction, a left italic correction, and a subscript correction for each glyph (the significance of these is explained in <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)); they can be specified for individual glyphs by adding to the <i>afm-file</i> lines of the form:</p> <pre>italicCorrection<i> ps-glyph n</i>
leftItalicCorrection<i> ps-glyph n</i>
subscriptCorrection<i> ps-glyph n</i>
</pre><p>where <i>ps-glyph</i> is the PostScript glyph name, and <i>n</i> is the desired value of the corresponding parameter in thousandths of an em. Such parameters are normally needed only for italic (or oblique) fonts.</p><p>The <b>-s</b> option should be given if the font is “special”, meaning that <i>groff</i> should search it whenever a glyph is not found in the current font. To enable this search, <i>font-description-file</i> can be listed as an argument to the <b>fonts</b> directive in the output device's <i>DESC</i> file; alternatively, a document can designate it with the <b>special</b> request. If the font is not special, there is no need to do either, since <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) will automatically mount it when it is first used. <br/>
</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-a </b><i>slant</i></dt> 
<dd>Use <i>slant</i> as the slant (“angle”) parameter in the font description file; this is used by <i>groff</i> in the positioning of accents. By default <i>afmtodit</i> uses the negative of the <b>ItalicAngle</b> specified in the AFM file; with true italic fonts it is sometimes desirable to use a slant that is less than this. If you find that an italic font places accents over base glyphs too far to the right, use <b>-a</b> to give it a smaller slant.</dd> 
<dt><b>-c</b></dt> 
<dd>Include comments in the font description file identifying the PostScript font.</dd> 
<dt><b>-d </b><i>device-description-file</i></dt> 
<dd>The device description file is <i>desc-file</i> rather than the default <i>DESC</i>. If not found in the current directory, the <i>devps</i> subdirectory of the default font directory is searched (this is true for both the default device description file and a file given with option <b>-d</b>).</dd> 
<dt><b>-e </b><i>encoding-file</i></dt> 
<dd>The PostScript font should be reencoded to use the encoding described in <i>enc-file</i>. The format of <i>enc-file</i> is described in <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1). If not found in the current directory, the <i>devps</i> subdirectory of the default font directory is searched.</dd> 
<dt><b>-f </b><i>internal-name</i></dt> 
<dd>The internal name of the <i>groff</i> font is set to <i>name</i>.</dd> 
<dt><b>-i </b><i>italic-correction-factor</i></dt> 
<dd>Generate an italic correction for each glyph so that its width plus its italic correction is equal to <i>italic-correction-factor</i> thousandths of an em plus the amount by which the right edge of the glyph's bounding box is to the right of its origin. If this would result in a negative italic correction, use a zero italic correction instead.</dd>
<dd>Also generate a subscript correction equal to the product of the tangent of the slant of the font and four fifths of the x-height of the font. If this would result in a subscript correction greater than the italic correction, use a subscript correction equal to the italic correction instead.</dd> 
 
<dd>Also generate a left italic correction for each glyph equal to <i>italic-correction-factor</i> thousandths of an em plus the amount by which the left edge of the glyph's bounding box is to the left of its origin. The left italic correction may be negative unless option <b>-m</b> is given.</dd> 
 
<dd>This option is normally needed only with italic (or oblique) fonts. The font description files distributed with <i>groff</i> were created using an option of <b>-i50</b> for italic fonts.</dd></dl>
<dl> 
<dt><b>-o </b><i>output-file</i></dt> 
<dd>Write to <i>output-file</i> instead of <i>font-description-file.</i></dd> 
<dt><b>-k</b></dt> 
<dd>Omit any kerning data from the <i>groff</i> font; use only for monospaced (constant-width) fonts.</dd> 
<dt><b>-m</b></dt> 
<dd>Prevent negative left italic correction values. Font description files for roman styles distributed with <i>groff</i> were created with “<b>-i0 -m</b>” to improve spacing with <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1).</dd> 
<dt><b>-n</b></dt> 
<dd>Don't output a “<b>ligatures</b>” command for this font; use with monospaced (constant-width) fonts.</dd> 
<dt><b>-q</b></dt> 
<dd>Quieten duplicate mapping warnings; see section “Diagnostics” below.</dd> 
<dt><b>-s</b></dt> 
<dd>Add the “<b>special</b>” directive to the font description file.</dd> 
<dt><b>-w </b><i>space-width</i></dt> 
<dd>Use <i>space-width</i> as the width of inter-word spaces.</dd> 
<dt><b>-x</b></dt> 
<dd>Don't use the built-in Adobe Glyph List.</dd>
</dl> <h2>Exit status</h2>
<p><i>afmtodit</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devps/DESC</i></dt> 
<dd>describes the <b>ps</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devps/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>ps</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devps/download</i></dt> 
<dd>lists fonts available for embedding within the PostScript document (or download to the device).</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devps/generate/dingbats.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devps/generate/dingbats-reversed.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devps/generate/slanted-symbol.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devps/generate/symbol.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devps/generate/text.map</i></dt> 
<dd>map names in the Adobe Glyph List to <i>groff</i> special character identifiers for Zapf Dingbats (<b>ZD</b>), reversed Zapf Dingbats (<b>ZDR</b>), slanted symbol (<b>SS</b>), symbol (<b>S</b>), and text fonts, respectively. These <i>map-file</i>s produce the font description files provided with <i>groff</i> for the <i>grops</i> output driver.</dd>
</dl> <h2>Diagnostics</h2>
<dl> 
<dt>AGL name '<i>x</i>' already mapped to groff name '<i>y</i>'; ignoring AGL name 'uni<i>XXXX</i>'</dt> 
<dd>You can disregard these if they're in the form shown, where the ignored AGL name contains four hexadecimal digits <i>XXXX</i>. The Adobe Glyph List (AGL) has its own names for glyphs; they are often different from <i>groff</i>'s special character names. <i>afmtodit</i> is constructing a mapping from <i>groff</i> special character names to AGL names; this can be a one-to-one or many-to-one mapping, but one-to-many will not work, so <i>afmtodit</i> discards the excess mappings. For example, if <i>x</i> is <b>Delta</b>, <i>y</i> is <b>*D</b>, and <i>XXXX</i> is <b>0394</b>, <i>afmtodit</i> is telling you that the <i>groff</i> font description that it is writing cannot map the <i>groff</i> special character <b>\[*D]</b> to AGL glyphs <b>Delta</b> and <b>uni0394</b> at the same time.</dd>
<dd>If you get a message like this but are unhappy with which mapping is ignored, a remedy is to craft an alternative <i>map-file</i> and re-run <i>afmtodit</i> using it.</dd> 
 
<dd>When the <b>-q</b> option is used, these messages are suppressed in favor of a count of how many would have been emitted were the option not present.</dd></dl> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. Section “Using Symbols” may be of particular note. You can browse it interactively with “info '(groff)Using Symbols'”.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</p>
