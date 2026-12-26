---

title: "groff_diff(7)"
name: "groff_diff"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_diff/"
description: "groff_diff – differences between GNU roff and AT&T troff"
---

<p>groff_diff - differences between GNU <i>roff</i> and AT&amp;T <i>troff</i></p> <h2>Description</h2>
<p>The GNU <i>roff</i> text processing system, <i>groff</i>, is a reimplementation and extension of AT&amp;T <i>troff</i>, the typesetting system originating in Unix systems of the 1970s. <i>groff</i> removes many arbitrary limitations and adds features, both to the input language and to the page description language output by the <i>troff</i> formatter. We also note here differences arising from <i>groff</i>'s implementation of AT&amp;T <i>troff</i> features. The following discussion assumes familiarity with those features; see <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) for background. GNU <i>troff</i> can operate in a manner that increases support for documents written for AT&amp;T <i>troff</i>; see section “Compatibility mode” below.</p> <h2>Language</h2>
<p>GNU <i>troff</i> features identifiers of arbitrary length; supports color output, non-integral type sizes, user-defined characters, and automatic hyphenation in languages other than English; adds more conditional expression operators; recognizes additional scaling units and arithmetic operators; enables general file I/O (in “unsafe mode” only); and exposes more formatter state.</p> <h3>Long names</h3>
<p>GNU <i>troff</i> introduces many new requests; with three exceptions (<b>cp</b>, <b>do</b>, <b>rj</b>), they have names longer than two characters. The names of registers, fonts, strings/macros/diversions, environments, special characters, character classes, streams, hyphenation language codes, and colors can be of any length. Anywhere AT&amp;T <i>troff</i> supports a parameterized escape sequence that uses an opening parenthesis “(” to introduce a two-character argument, <i>groff</i> supports a square-bracketed form “[]” where the argument within can be of arbitrary length.</p> <h3>Font families, abstract styles, and translation</h3>
<p>GNU <i>troff</i> can group text typefaces into <i>families.</i> For example, <i>groff</i> ships with support for families containing each of the styles “<b>R</b>”, “<b>I</b>”, “<b>B</b>”, and “<b>BI</b>” (roman [upright], bold, italic [slanted], and bold-italic). So that a document need not be coupled to a specific font family, an output device can associate a style in the abstract sense with a mounting position. Thus the default family can combine with a style dynamically, producing a <i>resolved font name.</i> A document can <i>translate,</i> or remap, font names with the <b>ftr</b> request.</p>
<p>Applying the requests <b>cs</b>, <b>bd</b>, <b>tkf</b>, <b>uf</b>, or <b>fspecial</b> to an abstract style affects the member of the default family corresponding to that style. The default family can be set with the <b>fam</b> request or <b>-f</b> command-line option. The <b>styles</b> directive in the output device's <i>DESC</i> file controls which mounting positions (if any) are initially associated with abstract styles rather than fonts, and the <b>sty</b> request can update this association.</p> <h3>Colors</h3>
<p><i>groff</i> supports color output with a variety of color spaces and up to 16 bits per channel. Some devices, particularly terminals, may be more limited. When color support is enabled, two colors are current at any given time: the <i>stroke color,</i> with which glyphs, rules (lines), and geometric figures are drawn, and the <i>fill color,</i> which paints the interior of filled geometric figures. The <b>color</b>, <b>defcolor</b>, <b>gcolor</b>, and <b>fcolor</b> requests; <b>\m</b> and <b>\M</b> escape sequences; and <b>.color</b>, <b>.m</b>, and <b>.M</b> registers exercise color support.</p> <h3>Hyphenation</h3>
<p>GNU <i>troff</i> uses a hyphenation algorithm and language-specific pattern files (based on TeX's) to decide which words can be hyphenated and where. AT&amp;T <i>troff</i>'s hyphenation system (“suftab”) was specific to English.</p>
<p>New requests permit finer control over hyphenation breaking; hyphenation of a word might be suppressed due to a limit on consecutive hyphenated lines (<b>hlm</b>), a minimum line length threshold (<b>hym</b>), or because the line can instead be adjusted with additional inter-word space (<b>hys</b>). The <b>hla</b> request selects a hyphenation language, whereas <b>hpf</b> and <b>hpfa</b> respectively load and append to the language's hyphenation patterns. If no hyphenation language is set or no patterns are loaded, GNU <i>troff</i> does not perform automatic hyphenation.</p>
<p>For automatic hyphenation to work, the formatter must know which letters are equivalent. For example, the letter “E” behaves like “e”; only the latter typically appears in hyphenation pattern files. GNU <i>troff</i> expects characters that participate in automatic hyphenation to be assigned <i>hyphenation codes</i> that define these equivalence classes. At startup, GNU <i>troff</i> assigns hyphenation codes to the letters “a”–“z”, applies the same codes to “A”–“Z” in one-to-one correspondence, and assigns a code of zero to all other characters. <br/>
</p>
<p>The <b>hcode</b> request enables application of hyphenation codes to characters outside the Unicode basic Latin set; without doing so, words containing such letters won't hyphenate properly even if the corresponding hyphenation patterns contain them. Localization files for the input character set and language configure hyphenation codes; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</p>
<p>GNU <i>troff</i>'s <b>\:</b> escape sequence works like <b>\%</b> but produces no hyphen if the word breaks at that location.</p> <h3>Fractional type sizes and new scaling units</h3>
<p>When configuring the type size, AT&amp;T <i>troff</i> ignored scaling units and interpreted all measurements in points. Combined with integer arithmetic, this design choice made it impossible to support, for instance, ten-and-a-half-point type. In GNU <i>troff</i> an output device can select a scaling factor that subdivides a point into “scaled points”. A type size expressed in scaled points can thus represent a non-integral size in points.</p>
<p>A <i>scaled point,</i> scaling unit <b>s</b>, is equal to 1/<i>sizescale</i> points, where the device description file, <i>DESC</i>, specifies <i>sizescale</i> and otherwise defaults to 1; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5). GNU <i>troff</i> also defines the <i>typographical point,</i> scaling unit <b>z</b>, which explicitly specifies a type size of potentially non-integral measure. The program multiplies typographical points by <i>sizescale</i> and converts the value to an integer. Arguments GNU <i>troff</i> interprets in <b>z</b> units by default comprise those to the escape sequences <b>\H</b> and <b>\s</b>, to the request <b>ps</b>, the third argument to the <b>cs</b> request, and the second and fourth arguments to the <b>tkf</b> request. In GNU <i>troff</i>, the register <b>\n[.s]</b> interpolates the type size in typographical points (<b>z</b>), whereas the register <b>\n[.ps]</b> interpolates it in scaled points (<b>s</b>). “<b>\n[.ps]s</b>”, “<b>\n[.s]z</b>”, and “<b>1m</b>” are co-equal by definition.</p>
<p>For example, if <i>sizescale</i> is 1000, then a scaled point is one thousandth of a point. Consequently, “<b>.ps 10.5</b>” is synonymous with “<b>.ps 10.5z</b>”; both set the type size to 10,500 scaled points or 10.5 typographical points.</p>
<p>It makes no sense to use the “<b>z</b>” scaling unit in a numeric expression whose default scaling unit is neither “<b>u</b>” nor “<b>z</b>”, so GNU <i>troff</i> disallows this. Similarly, it is nonsensical to use scaling units other than “<b>p</b>”, “<b>s</b>”, “<b>z</b>”, or “<b>u</b>”, in a numeric expression whose default scaling unit is “<b>z</b>”, and so GNU <i>troff</i> disallows those as well. <br/>
</p>
<p>Output devices may be limited in the type sizes they can employ. The <b>.s</b> and <b>.ps</b> registers represent the type size selected by the formatter as it understands a device's capability. the read-only registers <b>.psr</b> and (string-valued) <b>.sr</b> interpolate the last <i>requested</i> in scaled points and in points as a decimal fraction, respectively. Like the actual current and previous type size, the requested ones are properties of an environment.</p>
<p>For example, if a document requests a type size of 10.95 points, and the nearest size permitted by a <b>sizes</b> request (or by the <b>sizes</b> or <b>sizescale</b> directives in the device's <i>DESC</i> file) is 11 points, <i>groff</i> uses the latter value.</p>
<p>A further two new measurement units available in <i>groff</i> are “<b>M</b>”, which indicates hundredths of an em, and “<b>f</b>”, which multiplies by 65,536. The latter provides convenient fractions for color definitions with the <b>defcolor</b> request. For example, 0.5f equals 32768u.</p> <h3>Special fonts</h3>
<p>GNU <i>troff</i>'s “<b>special</b>” and <b>fspecial</b> requests permit a document to supplement the set of fonts the device configures for glyph search without having to use the <b>fp</b> request to manipulate the list of mounting positions, which can be tedious—by default, GNU <i>troff</i> mounts 40 fonts at startup when using the <b>ps</b> device.</p> <h3>Numeric expressions</h3>
<p>GNU <i>troff</i> permits spaces in a numeric expression within parentheses, and offers three new operators.</p>
<dl> 
<dt><i>e1</i><b>&gt;?</b><i>e2</i></dt> 
<dd>Interpolate the greater of expressions <i>e1</i> and <i>e2</i>.</dd> 
<dt><i>e1</i><b>&lt;?</b><i>e2</i></dt> 
<dd>Interpolate the lesser of expressions <i>e1</i> and <i>e2</i>.</dd> 
<dt><b>(</b><i>c</i><b>;</b><i>e</i><b>)</b></dt> 
<dd>Interpolate expression <i>e</i> using <i>c</i> as the default scaling unit, ignoring scaling units in <i>e</i> if <i>c</i> is empty.</dd>
</dl>
<p>Arithmetic in GNU <i>troff</i> saturates instead of wrapping.</p> <h3>Conditional expressions</h3>
<p>More conditions can be tested with the “<b>if</b>” and <b>ie</b> requests, as well as the new “<b>while</b>” request.</p>
<dl> 
<dt><b>c </b><i>chr</i></dt> 
<dd>True if a character <i>chr</i> is available; <i>chr</i> is an ordinary, special, or indexed character, whether defined by a font description file or a request.</dd> 
<dt><b>d </b><i>nam</i></dt> 
<dd>True if a string, macro, diversion, or request <i>nam</i> is defined.</dd> 
<dt><b>F </b><i>fnt</i></dt> 
<dd>True if a font <i>fnt</i> is available; <i>fnt</i> can be an abstract style or a font name. <i>fnt</i> is handled as if it were an argument to the <b>ft</b> request (that is, the default family is combined with an abstract style and font translation is applied), but <i>fnt</i> cannot be a mounting position, and no font is mounted.</dd> 
<dt><b>m </b><i>col</i></dt> 
<dd>True if a color <i>col</i> is defined.</dd> 
<dt><b>r </b><i>reg</i></dt> 
<dd>True if a register <i>reg</i> is defined.</dd> 
<dt><b>S </b><i>sty</i></dt> 
<dd>True if an abstract style <i>sty</i> is registered. Font translations apply.</dd> 
<dt><b>v</b></dt> 
<dd>Always false. This condition exists for compatibility with certain other <i>troff</i> implementations. (We refer to <i>vtroff</i>, a translator that converted the C/A/T command stream produced by early-vintage AT&amp;T <i>troff</i> to a form suitable for Versatec and Benson-Varian plotters.)</dd>
</dl> <h3>Drawing commands</h3>
<p>GNU <i>troff</i> extends the <b>\D</b> escape sequence with drawing commands to create filled circles and ellipses, and polygons. Stroked (outlined) objects are drawn with the stroke color and filled (solid) ones shaded with the fill color. These are independent properties; if you want a filled, stroked figure, you must draw the same figure twice using each command. A filled figure is smaller than a stroked one using the same parameters because the former is drawn only within its defined area, whereas strokes have a line thickness, set with another new drawing command.</p> <h3>Notational conventions</h3>
<p>In the request and escape sequence descriptions below, GNU <i>troff</i> reads arguments named <i>character-sequence,</i> <i>command,</i> <i>contents,</i> <i>file,</i> and <i>message</i> in copy mode until the end of the input line. A <i>character-sequence</i> comprises one or more ordinary, special, or indexed characters; spaces; or escape sequences that interpolate only these. We name the remaining arguments for clarity; they are also <i>character-sequences.</i> A neutral double quote ‘<b>&quot;</b>’ can optionally prefix a <i>character-sequence;</i> the formatter discards one if present, permitting initial embedded spaces in the argument.</p>
<p><i>input</i> refers to arbitrary character sequences (up to a newline or delimiter) that GNU <i>troff</i> fully interprets, in contrast to copy mode.</p> <h3>Escape sequences</h3>
<p><i>groff</i> introduces several new escape sequences, extends the syntax of the AT&amp;T <i>troff</i> escape sequences <b>\D</b>, <b>\f</b>, <b>\k</b>, <b>\n</b>, <b>\s</b>, <b>\$</b>, and <b>\*</b>, and alters the behavior of <b>\X</b>. The following list collates escape sequences alphabetically at first, and then by symbol roughly in Unicode code point order. Neutral apostrophes <b>'</b> illustrate escape sequences with a user-selectable delimiter. Many others are available; see subsection “Miscellaneous” and section “Compatibility Mode” below.</p>
<dl> 
<dt><b>\A'</b><i>input</i><b>'</b></dt> 
<dd>Interpolate 1 if <i>input</i> is a valid identifier, and 0 otherwise. Because GNU <i>troff</i> ignores any input character with an invalid code when reading it, invalid identifiers are empty or contain spaces, tabs, newlines, or escape sequences that interpolate something other than a sequence of ordinary characters. You can employ <b>\A</b> to validate a macro argument before using it to construct another escape sequence or identifier.</dd> 
<dt><b>\B'</b><i>input</i><b>'</b></dt> 
<dd>Interpolate 1 if <i>input</i> is a valid numeric expression, and 0 otherwise. You might use <b>\B</b> along with the “<b>if</b>” request to filter out invalid macro arguments.</dd> 
<dt><b>\D'C </b><i>d</i><b>'</b></dt> 
<dd>Draw filled circle of diameter <i>d</i> with its leftmost point at the drawing position.</dd> 
<dt><b>\D'E </b><i>h v</i><b>'</b></dt> 
<dd>Draw filled ellipse of axis lengths <i>h</i> and <i>v</i>, with its leftmost point at the drawing position.</dd> 
<dt><b>\D'p </b><i>h1 v1</i><b> </b>... <i>hn vn</i><b>'</b></dt> 
<dd>Draw polygon with vertices at the drawing position and each point in sequence. GNU <i>troff</i> closes the polygon by drawing a line from (<i>hn</i>, <i>vn</i>) back to the initial drawing position; DWB and Heirloom <i>troff</i>s do not. Afterward, the drawing position is left at (<i>hn</i>, <i>vn</i>).</dd> 
<dt><b>\D'P </b><i>h1 v1</i><b> </b>... <i>hn vn</i><b>'</b></dt> 
<dd>As <b>\D'p'</b>, but the polygon is filled. <i>groff</i> does not specify how the output device must fill concave or self-intersecting polygons.</dd> 
<dt><b>\D't </b><i>n</i><b>'</b></dt> 
<dd>Set line thickness of geometric objects to <i>n</i> basic units. A zero <i>n</i> selects the minimum supported thickness. A negative <i>n</i> (the default) selects a thickness proportional to the type size.</dd> 
<dt><b>\E</b></dt> 
<dd>Embed an escape character that is not interpreted in copy mode (compare with <b>\a</b> and <b>\t</b>). You can use it to ease the writing of nested macro definitions. It is also convenient to define strings containing escape sequences that need to work when used in copy mode (for example, as macro arguments), or that will be interpolated at varying macro nesting depths.</dd> 
<dt><b>\f[</b><i>fnt</i><b>]</b></dt> 
<dd>Select typeface <i>fnt</i>, which may be a mounting position, abstract style, or font name. <b>\f[]</b>, <b>\f[P]</b>, and <b>\fP</b> are synonyms; we recommend the first.</dd> 
<dt><b>\F</b><i>f</i></dt> 
 
<dt><b>\F(</b><i>fm</i></dt> 
 
<dt><b>\F[</b><i>fml</i><b>]</b></dt> 
<dd>Select default font family. <b>\F[]</b> makes the previous font family the default. <b>\FP</b> is unlike <b>\fP</b>; it selects font family “P” as the default. See the <b>fam</b> request below.</dd> 
<dt><b>\k(</b><i>rg</i></dt> 
 
<dt><b>\k[</b><i>reg</i><b>]</b></dt> 
<dd>Store the horizontal drawing position, relative to that corresponding to the start of the input line (ignoring page offset and indentation), in two-character register name <i>rg</i> or arbitrary register name <i>reg</i>.</dd> 
<dt><b>\m</b><i>c</i></dt> 
 
<dt><b>\m(</b><i>cl</i></dt> 
 
<dt><b>\m[</b><i>col</i><b>]</b></dt> 
<dd>Set stroke color to <i>col</i>. <b>\m[]</b> restores the previous stroke color, or the default if there is none.</dd> 
<dt><b>\M</b><i>c</i></dt> 
 
<dt><b>\M(</b><i>cl</i></dt> 
 
<dt><b>\M[</b><i>col</i><b>]</b></dt> 
<dd>Set fill color to <i>col</i>. <b>\M[]</b> restores the previous fill color, or the default if there is none.</dd> 
<dt><b>\n[</b><i>reg</i><b>]</b></dt> 
<dd>Interpolate register <i>reg</i>.</dd> 
<dt><b>\O</b><i>n</i></dt> 
 
<dt><b>\O[</b><i>n</i><b>]</b></dt> 
<dd>Suppress <i>troff</i> output of glyphs and geometric objects. The sequences <b>\O2</b>, <b>\O3</b>, <b>\O4</b>, and <b>\O5</b> are intended for internal use by <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1).</dd>
</dl> <dl> 
<dt><b>\O0</b></dt> 
 
<dt><b>\O1</b></dt> 
<dd>Disable and enable, respectively, the emission of glyphs and geometric objects to the output driver, provided that this sequence occurs at the outermost suppression level (see <b>\O3</b> and <b>\O4</b>). Horizontal motions corresponding to non-overstruck glyph widths still occur. These sequences also reset the registers <b>opminx</b>, <b>opminy</b>, <b>opmaxx</b>, and <b>opmaxy</b> to -1. These four registers mark the top left and bottom right hand corners of a box encompassing all written or drawn output.</dd> 
<dt><b>\O2</b></dt> 
<dd>At the outermost suppression level, enable emission of glyphs and geometric objects, and write to the standard error stream the page number and values of the four aforementioned registers encompassing glyphs written since the last interpolation of a <b>\O</b> sequence, as well as the page offset, line length, image file name (if any), horizontal and vertical device motion quanta, and input file name. Numeric values are in basic units.</dd> 
<dt><b>\O3</b></dt> 
 
<dt><b>\O4</b></dt> 
<dd>Begin and end a nested suppression level, respectively. <i>grohtml</i> uses this mechanism to create images of output preprocessed with <i>pic</i>, <i>eqn</i>, and <i>tbl</i>. At startup, <i>troff</i> is at the outermost suppression level. <i>pre-grohtml</i> generates these sequences when processing the document, using <i>troff</i> with the <b>ps</b> output device, Ghostscript, and the PNM tools to produce images in PNG format. These sequences start a new page if the device is not <b>html</b> or <b>xhtml</b>, to reduce the number of images crossing a page boundary.</dd> 
<dt><b>\O5[</b><i>Pfile</i><b>]</b></dt> 
<dd>At the outermost suppression level, write the name <i>file</i> to the standard error stream at position <i>P</i>, which must be one of <b>l</b>, <b>r</b>, <b>c</b>, or <b>i</b>, corresponding to left, right, centered, and inline alignments within the document, respectively. <i>file</i> is a name associated with the production of the next image.</dd>
</dl> <dl> 
<dt><b>\R'</b><i>name ±n</i><b>'</b></dt> 
<dd>Synonymous with “<b>.nr</b> <i>name ±n</i>”.</dd> 
<dt><b>\s[0]</b></dt> 
 
<dt><b>\s'0'</b></dt> 
<dd>Restore the previous type size; no operation if there is none.</dd> 
<dt><b>\s[</b><i>±n</i><b>]</b></dt> 
 
<dt><b>\s</b><i>±</i><b>[</b><i>n</i><b>]</b></dt> 
 
<dt><b>\s'</b><i>±n</i><b>'</b></dt> 
 
<dt><b>\s</b><i>±</i><b>'</b><i>n</i><b>'</b></dt> 
<dd>Set the type size to, or increment or decrement it by, <i>n</i> typographical points.</dd> 
<dt><b>\V</b><i>e</i></dt> 
 
<dt><b>\V(</b><i>ev</i></dt> 
 
<dt><b>\V[</b><i>env</i><b>]</b></dt> 
<dd>Interpolate contents of the system environment variable <i>env</i> (one-character name <i>e</i>, two-character name <i>ev)</i> as returned by <i><a href="/docs/linux/man/3-getenv/">getenv</a></i>(3). <b>\V</b> is interpreted even in copy mode.</dd> 
<dt><b>\X'</b><i>character-sequence</i><b>'</b></dt> 
<dd>Unlike AT&amp;T <i>troff</i>, GNU <i>troff</i> performs some limited processing of the sequence of ordinary characters, special characters, and spaces in <i>character-sequence</i>. <p>The formatter's special character repertoire is unknown to output drivers outside of glyphs named in a device's fonts, and even then they may not possess complete coverage of the names documented in <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7). Further, escape sequences that produce horizontal or vertical motions, hyphenation breaks, or that are dummy characters may appear in strings or be converted to nodes, particularly in diversions. When they occur in a device extension command, they produce warnings in category “<b>char</b>”. These are not representable when interpolated directly into device-independent output, as might be done when writing out tag names for PDF bookmarks, which can appear in a viewer's navigation pane. This is also the case for a small number of special characters, such as <b>\[ru]</b>, the baseline rule, that lack a Unicode definition.</p> <p>So that any Unicode code point can be represented in device extension commands, for example in an author's name in document metadata or as a usefully named bookmark or hyperlink anchor, GNU <i>troff</i> transforms its argument to represent characters outside the Unicode Basic Latin range as Unicode code points expressed in <i>groff</i>'s notation for these, “<b>\[u</b><i>XXXX</i><b>]</b>”; see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7). For these transformations, the formatter ignores character translations and definitions.</p> <p>GNU <i>troff</i> converts several ordinary characters that typeset as non-basic Latin code points to code points outside that range so that they are used consistently whether they are formatted as glyphs or used in a device extension command argument. These ordinary characters are “<b>'</b>”, “<b>-</b>”, “<b>^</b>”, “<b>`</b>”, and “<b>~</b>”; others are written as-is. Thus, “<b>'</b>” transforms to “<b>\[u2019]</b>”.</p> <p>Contrariwise, GNU <i>troff</i> translates special characters that typeset as Unicode basic Latin characters to basic Latin characters accordingly. Thus, “<b>\[ga]</b>” transforms to “<b>`</b>”, “<b>\[Do]</b>” to “<b>$</b>”, and so on.</p> </dd> 
<dt><b>\Y</b><i>m</i></dt> 
 
<dt><b>\Y(</b><i>ma</i></dt> 
 
<dt><b>\Y[</b><i>mac</i><b>]</b></dt> 
<dd>Interpolate a macro or string as a device extension command. As <b>\X'\*[</b><i>mac</i><b>]'</b>, except that GNU <i>troff</i> does not interpret the contents of <i>mac</i>; further, <i>mac</i> can be a macro and thus contain newlines, unlike the argument to <b>\X .</b> This inclusion of newlines requires an extension to the AT&amp;T <i>troff</i> device-independent page description language, and their presence confuses drivers that do not know about it (see subsection “Device control commands” of <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)).</dd> 
<dt><b>\Z'</b><i>input</i><b>'</b></dt> 
<dd>Save the drawing position, format <i>input</i>, then restore it. GNU <i>troff</i> ignores tabs and leaders in <i>input</i> with an error diagnostic.</dd> 
<dt><b>\#</b></dt> 
<dd>Read everything up to and including the next newline in copy mode and discard it. <b>\#</b> is like <b>\&quot;</b>, except that <b>\&quot;</b> does not ignore a newline; the latter therefore cannot be used by itself for a whole-line comment—it leaves a blank line on the input stream.</dd> 
<dt><b>\$0</b></dt> 
<dd>Interpolate the name by which the macro being interpreted was called. In GNU <i>troff</i> this name can vary; see the <b>als</b> request.</dd> 
<dt><b>\$(</b><i>nn</i></dt> 
 
<dt><b>\$[</b><i>nnn</i><b>]</b></dt> 
<dd>In a macro or string definition, interpolate the <i>nn</i>th or <i>nnn</i>th argument. In GNU <i>troff</i>, macros and strings can have an unlimited number of arguments.</dd> 
<dt><b>\$*</b></dt> 
<dd>In a macro or string definition, interpolate the catenation of all arguments, separated by spaces.</dd> 
<dt><b>\$@</b></dt> 
<dd>In a macro or string definition, interpolate the catenation of all arguments, with each surrounded by double quotes and separated by spaces.</dd> 
<dt><b>\$^</b></dt> 
<dd>In a macro or string definition, interpolate the catenation of all arguments constructed in a form suitable for passage to the <b>ds</b> request.</dd> 
<dt><b>\)</b></dt> 
<dd>Interpolate a <i>transparent</i> dummy character—one that is ignored by end-of-sentence detection. It behaves as <b>\&amp;</b>, except that <b>\&amp;</b> is treated as letters and numerals normally are after “.”, “?”, and “!”; <b>\&amp;</b> cancels end-of-sentence detection, and <b>\)</b> does not.</dd> 
<dt><b>\*[</b><i>string </i>[<i>arg</i> ...]<b>]</b></dt> 
<dd>Interpolate <i>string,</i> passing it <i>arg</i> ... as arguments.</dd> 
<dt><b>\/</b></dt> 
<dd>Apply an <i>italic correction</i>: modify the spacing of the preceding glyph so that the distance between it and the following glyph is correct if the latter is of upright shape. For example, if an italic “f” is followed immediately by a roman right parenthesis, then in many fonts the top right portion of the “f” overlaps the top of the right parenthesis, which is ugly. Inserting <b>\/</b> between them avoids this problem. Consider using <b>\/</b> whenever a slanted glyph is immediately followed by an upright glyph without any intervening space.</dd> 
<dt><b>\,</b></dt> 
<dd>Apply a <i>left italic correction</i>: modify the spacing of the following glyph so that the distance between it and the preceding glyph is correct if the latter is of upright shape. For example, if a roman left parenthesis is immediately followed by an italic “f”, then in many fonts the bottom left portion of the “f” overlaps the bottom of the left parenthesis, which is ugly. Inserting <b>\,</b> between them avoids this problem. Consider using <b>\,</b> whenever an upright glyph is followed immediately by a slanted glyph without any intervening space.</dd> 
<dt><b>\:</b></dt> 
<dd>Insert a non-printing break point. That is, a word can break there, but the soft hyphen character does not mark the break point if it does (in contrast to “<b>\%</b>”). The remainder of the word is subject to hyphenation as normal.</dd> 
<dt><b>\?</b><i>character-sequence</i><b>\?</b></dt> 
<dd>Suppress formatting of <i>character-sequence.</i> This feature has two applications.</dd>
<dd>Surround operands to the output comparison operator with <b>\?</b> to compare them by character rather than as formatted output. Since GNU <i>troff</i> reads comparands protected with <b>\?</b> in copy mode, they need not even be valid <i>groff</i> syntax. The escape character is still lexically recognized, however, and consumes the next character.</dd> 
 
<dd>When used in a diversion, <b>\?</b> transparently embeds input, read in copy mode, until its own next occurrence on the input line. Use <b>\!</b> if you want to embed newlines in a diversion. Unlike <b>\!</b>, <b>\?</b> is interpreted even in copy mode, and a <i>character-sequence</i> in the top-level diversion is not sent to device-independent output.</dd></dl>
<dl> 
<dt><b>\[</b><i>char</i><b>]</b></dt> 
<dd>Typeset the special character <i>char</i>. See <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7).</dd> 
<dt><b>\[</b><i>base-char combining-component </i><b></b>...<b>]</b></dt> 
<dd>Typeset a composite glyph consisting of <i>base-char</i> overlaid with one or more <i>combining-component</i>s. For example, “<b>\[A ho]</b>” is a capital letter “A” with a “hook accent” (ogonek). See the <b>composite</b> request below; <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual, for details of composite glyph name construction; and <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7) for a list of components used in composite glyph names.</dd> 
<dt><b>\~</b></dt> 
<dd>Insert an adjustable, unbreakable space. As with ordinary spaces, GNU <i>troff</i> discards any sequence of these at the end of an output line if a break occurs.</dd>
</dl> <h3>Restricted requests</h3>
<p>To mitigate risks from untrusted input documents, GNU <i>troff</i> disables the <b>cf</b>, <b>pi</b>, and <b>sy</b> requests by default. Its <b>-U</b> option enables “unsafe mode”, restoring their function (and enabling additional <i>groff</i> extension requests, “<b>open</b>”, <b>opena</b>, and <b>pso</b>).</p> <h3>Altered requests</h3>
<dl> 
<dt><b>.bd </b><i>special-font font</i></dt> 
<dd>Stop emboldening <i>special-font</i> when <i>font</i> is selected. <i>special-font</i> must be a font name, not a mounting position.</dd> 
<dt><b>.cf </b>[<b>&quot;</b>]<i>file</i></dt> 
<dd>Break and copy the contents of <i>file</i> as “throughput” to GNU <i>troff</i>'s output. If a diversion is in use, GNU <i>troff</i> performs the copy only when the diversion is emitted. In AT&amp;T <i>troff</i>, the contents of <i>file</i> are immediately copied to the output regardless of whether a diversion is being written to; this behavior is so anomalous that it must be considered a bug.</dd>
<dd>GNU <i>troff</i> removes a leading neutral double quote ‘<b>&quot;</b>’ from the argument, permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode. If <i>file</i> does not exist or is not readable, a warning in category “<b>file</b>” is emitted and the request has no other effect.</dd></dl>
<dl> 
<dt><b>.de </b><i>name </i>[<i>end-name</i>]</dt> 
 
<dt><b>.am </b><i>name </i>[<i>end-name</i>]</dt> 
 
<dt><b>.ds </b><i>name </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
 
<dt><b>.as </b><i>name </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>In compatibility mode, these requests behave as <b>de1</b>, <b>am1</b>, <b>ds1</b>, and <b>as1</b>, respectively: GNU <i>troff</i> inserts a <i>compatibility save</i> token at the beginning of the macro, string, or appendment thereto as applicable and a <i>compatibility restore</i> token at its end, enabling compatibility mode during its interpolation. Thus they work as expected even if the interpolation context disables compatibility mode.</dd> 
<dt><b>.hy </b><i>n</i></dt> 
<dd>New values 16 and 32 are available; the former enables hyphenation before the last character in a word, and the latter enables hyphenation after the first character in a word. If invoked without an argument, the mode configured by the <b>hydefault</b> request is selected.</dd> 
<dt><b>.lf </b><i>input-line-number </i>[[<b>&quot;</b>]<i>file-identifier</i>]</dt> 
<dd>In GNU <i>troff</i> the first argument becomes the input line number of the <i>next</i> line the formatter reads. It also removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>file-identifier,</i> permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode.</dd> 
<dt><b>.nx </b>[[<b>&quot;</b>]<i>file</i>]</dt> 
<dd>GNU <i>troff</i> removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>file</i>, permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode.</dd> 
<dt><b>.pi </b>[<b>&quot;</b>]<i>command</i></dt> 
<dd>GNU <i>troff</i> strips a leading neutral double quote from the argument, permitting initial embedded spaces in it.</dd> 
<dt><b>.pm </b><i>name </i>...</dt> 
<dd>GNU <i>troff</i> reports, to the standard error stream, the JSON-encoded name and contents of each macro, string, or diversion <i>name</i>.</dd> 
<dt><b>.so </b>[<b>&quot;</b>]<i>file</i></dt> 
<dd>GNU <i>troff</i> removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>file</i>, permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode. GNU <i>troff</i> searches for <i>file</i> in any directories specified by <b>-I</b> command-line options, followed by the current working directory. If <i>file</i> does not exist or is not readable, GNU <i>troff</i> emits a warning in category “<b>file</b>”.</dd> 
<dt><b>.ss </b><i>word-space-size </i>[<i>additional-sentence-space-size</i>]</dt> 
<dd>A second argument sets the amount of additional space separating sentences on the same output line. If omitted, this amount is set to <i>word-space-size</i>. Both arguments are in twelfths of current font's space width (typically one-fourth to one-third em for Western scripts; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)). The default for both parameters is 12. Negative values are erroneous.</dd> 
<dt><b>.sy </b>[<b>&quot;</b>]<i>command</i></dt> 
<dd>GNU <i>troff</i> strips a leading neutral double quote from the argument, permitting initial embedded spaces in it.</dd> 
<dt><b>.ta </b>[[<i>n1 n2 </i>... <i>nn</i> ]<b>T</b> <i>r1 r2 </i>... <i>rn</i>]</dt> 
<dd>GNU <i>troff</i> supports an extended syntax to specify repeating tab stops after the “<b>T</b>” mark. These values are always taken as relative distances from the previous tab stop. This is the idiomatic way to specify tab stops at equal intervals in <i>groff</i>. GNU <i>troff</i>'s startup value is “<b>T 0.5i</b>”.</dd>
<dd>The syntax summary above instructs <i>groff</i> to set tabs at positions <i>n1</i>, <i>n2</i>, ..., <i>nn</i>, then at <i>nn</i>+<i>r1</i>, <i>nn</i>+<i>r2</i>, ..., <i>nn</i>+<i>rn</i>, then at <i>nn</i>+<i>rn</i>+<i>r1</i>, <i>nn</i>+<i>rn</i>+<i>r2</i>, ..., <i>nn</i>+<i>rn</i>+<i>rn</i>, and so on.</dd></dl> <h3>New requests</h3>
<p>Several GNU <i>troff</i> requests work like AT&amp;T <i>troff</i>'s “<b>as</b>” and <b>ds</b> requests, accepting an optional leading neutral double quote, notated ‘[<b>&quot;</b>]’, in an argument that the formatter reads in copy mode to the end of the input line, permitting inclusion of leading spaces.</p>
<dl> 
<dt><b>.aln </b><i>new-register existing-register</i></dt> 
<dd>Create alias (additional name) <i>new-register</i> of <i>existing-register</i>, causing the names to refer to the same stored object. If <i>existing-register</i> is undefined, the formatter ignores the request. GNU <i>troff</i> produces a warning in category “<b>reg</b>”. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) regarding the enablement and suppression of warnings. To remove a register alias, invoke <b>rr</b> on its name. A register's contents do not become inaccessible until it has no more names.</dd> 
<dt><b>.als </b><i>new-name existing-name</i></dt> 
<dd>Create alias (additional name) <i>new-name</i> of request, string, macro, or diversion <i>existing-name</i>, causing the names to refer to the same stored object. If <i>existing-name</i> is undefined, the formatter ignores the request. GNU <i>troff</i> produces a warning in category “<b>mac</b>”. If <i>new-name</i> already exists, its contents are lost unless already aliased. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) regarding the enablement and suppression of warnings. To remove an alias, invoke <b>rm</b> on its name. The object itself is not destroyed until it has no more names.</dd>
<dd>When a request, macro, string, or diversion is aliased, redefinitions and appendments “write through” alias names. To replace an alias with a separately defined object, remove its name first.</dd></dl>
<dl> 
<dt><b>.am1 </b><i>name </i>[<i>end-name</i>]</dt> 
<dd>As “<b>am</b>”, but GNU <i>troff</i> disables compatibility mode while interpreting the appendment to <i>name:</i> it inserts a <i>compatibility save</i> token at the beginning of the appendment, and a <i>compatibility restore</i> token at its end. The requests “<b>am</b>”, <b>am1</b>, <b>de</b>, and <b>de1</b> can thus be intermixed freely since the compatibility save/restore tokens affect only the parts of the macro populated by <b>am1</b> and <b>de1</b>.</dd> 
<dt><b>.ami </b><i>name </i>[<i>end-name</i>]</dt> 
<dd>Append to macro indirectly. See <b>dei</b> below.</dd> 
<dt><b>.ami1 </b><i>name </i>[<i>end-name</i>]</dt> 
<dd>As <b>ami</b>, but GNU <i>troff</i> disables compatibility mode while interpreting the appendment to the macro named by the contents of string <i>name;</i> see <b>am1</b> above.</dd> 
<dt><b>.as1 </b><i>name </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>As “<b>as</b>”, but GNU <i>troff</i> disables compatibility mode while interpreting the appendment to the string <i>name:</i> it inserts a <i>compatibility save</i> token at the beginning of the appendment, and a <i>compatibility restore</i> token at its end. The requests “<b>as</b>”, <b>as1</b>, <b>ds</b>, and <b>ds1</b> can thus be intermixed freely since the compatibility save/restore tokens affect only the portions of the string populated by <b>as1</b> and <b>ds1</b>.</dd> 
<dt><b>.asciify </b><i>div</i></dt> 
<dd><i>Unformat</i> the diversion <i>div</i> in a way such that Unicode basic Latin (US-ASCII) characters, characters translated with the <b>trin</b> request, space characters, and some escape sequences that were formatted in the diversion <i>div</i> are treated like ordinary input characters when <i>div</i> is interpolated. Doing so can be useful in conjunction with the <b>writem</b> request.</dd>
<dd>When transforming a glyph node back into an input sequence that demands expression as a special character escape sequence, GNU <i>troff</i> uses the default escape character.</dd> 
 
<dd><b>asciify</b> cannot return all nodes in a diversion to their source equivalents: those produced by indexed characters (<b>\N</b>), for example, remain nodes, so the result cannot be guaranteed to be a character sequence as a macro or string is. Give the diversion name as an argument to the <b>pm</b> request to inspect its contents and node list. Glyph parameters such as the type face and size are not preserved; use “<b>unformat</b>” to achieve that.</dd></dl>
<dl> 
<dt><b>.backtrace</b></dt> 
<dd>Write backtrace of input stack to the standard error stream. See the <b>-b</b> option of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</dd> 
<dt><b>.blm </b>[<i>name</i>]</dt> 
<dd>Set a blank line macro (trap). If a blank line macro is thus defined, <i>groff</i> executes <i>name</i> when a blank line is encountered in the input, instead of the usual behavior. A line consisting only of spaces is also treated as blank and subject to this trap. If no argument is supplied, the default blank line behavior is (re-)established.</dd> 
<dt><b>.box </b>[<i>name</i>]</dt> 
 
<dt><b>.boxa </b>[<i>name</i>]</dt> 
<dd>Divert (or append) output to <i>name,</i> similarly to the <b>di</b> and <b>da</b> requests, respectively. Any pending output line is <i>not</i> included in the diversion. Without an argument, stop diverting output; any pending output line inside the diversion is discarded.</dd> 
<dt><b>.break</b></dt> 
<dd>Exit a “<b>while</b>” loop. Do not confuse this request with a typographical break or the <b>br</b> request. See “<b>continue</b>”.</dd> 
<dt><b>.brp</b></dt> 
<dd>Break and force adjustment of the output line per the current adjustment mode. Like <b>br</b>, it does nothing if invoked with the no-break control character.</dd> 
<dt><b>.cflags </b><i>n c</i><b></b>...</dt> 
<dd>Assign properties encoded by non-negative integer <i>n</i> to each character or class <i>c</i>. Spaces need not separate <i>c</i> arguments.</dd>
<dd><i>n</i> is the sum of any of the following. Some combinations are nonsensical, such as “<b>33</b>” (1 + 32).</dd></dl> <dl> 
<dt>1</dt> 
<dd>Recognize the character as ending a sentence if followed by a newline or two spaces. Initially, characters “<b>.?!</b>” have this property.</dd> 
<dt>2</dt> 
<dd>Enable breaks before the character. A line is not broken at a character with this property unless the characters on each side both have non-zero hyphenation codes. This exception can be overridden by adding 64. Initially, no characters have this property.</dd> 
<dt>4</dt> 
<dd>Enable breaks after the character. A line is not broken at a character with this property unless the characters on each side both have non-zero hyphenation codes. This exception can be overridden by adding 64. Initially, characters “<b>-\[hy]\[em]</b>” have this property.</dd> 
<dt>8</dt> 
<dd>Mark the glyph associated with this character as overlapping other instances of itself horizontally. Initially, characters “<b>\[ul]\[rn]\[ru]\[radicalex]\[sqrtex]</b>” have this property.</dd> 
<dt>16</dt> 
<dd>Mark the glyph associated with this character as overlapping other instances of itself vertically. Initially, the character “<b>\[br]</b>” has this property.</dd> 
<dt>32</dt> 
<dd>Mark the character as transparent for the purpose of end-of-sentence recognition. In other words, an end-of-sentence character followed by any number of characters with this property is treated as the end of a sentence if followed by a newline or two spaces. This is the same as having a zero space factor in TeX. Initially, characters “<b>'&quot;)]*\[dg]\[dd]\[rq]\[cq]</b>” have this property.</dd> 
<dt>64</dt> 
<dd>Ignore hyphenation codes of the surrounding characters. Use this value in combination with values 2 and 4. Initially, no characters have this property.</dd>
</dl>
<p>The remaining values were implemented for East Asian language support; those who use alphabetic scripts exclusively can disregard them.</p>
<dl> 
<dt>128</dt> 
<dd>Prohibit a break before the character, but allow a break after the character. This works only in combination with values 256 and 512 and has no effect otherwise. Initially, no characters have this property.</dd> 
<dt>256</dt> 
<dd>Prohibit a break after the character, but allow a break before the character. This works only in combination with values 128 and 512 and has no effect otherwise. Initially, no characters have this property.</dd> 
<dt>512</dt> 
<dd>Allow a break before or after the character. This works only in combination with values 128 and 256 and has no effect otherwise. Initially, no characters have this property.</dd>
<dd>In contrast to values 2 and 4, the values 128, 256, and 512 work pairwise. If, for example, the left character has value 512, and the right character 128, no break will be automatically inserted between them. If we use value 6 instead for the left character, a break after the character can't be suppressed since the neighboring character on the right doesn't get examined.</dd></dl>
<dl> 
<dt><b>.char </b><i>c </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>Define an ordinary, special, or indexed character <i>c</i> as <i>contents.</i> Omitting <i>contents</i> gives <i>c</i> an empty definition.</dd>
<dd>Defining (or redefining) a character <i>c</i> creates a formatter object that GNU <i>troff</i> recognizes like any other ordinary, special, or indexed character on input, and produces <i>contents</i> on output. When formatting <i>c</i>, GNU <i>troff</i> processes <i>contents</i> in a temporary environment and encapsulates the result in a node (see section “GNU troff Internals” in <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual); disabling compatibility mode and setting the escape character to to <b>\</b> while interpreting <i>contents.</i> Any emboldening, constant spacing, or track kerning applies to this object rather than to individual glyphs resulting from the formatting of <i>contents.</i></dd> 
 
<dd>A character defined by <b>char</b> can be used just like a glyph provided by the output device. In particular, other characters can be translated to it with the <b>tr</b> request; it can be made the tab or leader fill character with the <b>tc</b> and <b>lc</b> requests; sequences of it can be drawn with the <b>\l</b> and <b>\L</b> escape sequences; and, if the <b>hcode</b> request is used on <i>c</i>, it is subject to automatic hyphenation.</dd> 
 
<dd>However, a user-defined character <i>c</i> does not participate at its boundaries in kerning adjustments or italic corrections.</dd> 
 
<dd>The formatter prevents infinite recursion by treating an occurrence of a character in its own definition as if it were undefined; when interpolating such a character, GNU <i>troff</i> emits a warning in category “<b>char</b>”. (Mutually recursive character definitions are handled similarly.)</dd> 
 
<dd>The <b>tr</b> and <b>trin</b> requests take precedence if <b>char</b> also applies to <i>c</i>. The <b>rchar</b> request removes character definitions.</dd></dl>
<dl> 
<dt><b>.chop </b><i>name</i></dt> 
<dd>Remove the last character from the macro, string, or diversion <i>name</i>. This is useful for removing the newline from the end of a diversion that is to be interpolated as a string. This request can be used repeatedly on the same <i>name</i>; see section “GNU troff Internals” in <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual, for discussion of nodes inserted by <i>groff</i>.</dd> 
<dt><b>.class </b><i>ident c </i>...</dt> 
<dd>Define a character class (or simply “class”) <i>ident</i> comprising the members <i>c</i>..., where each <i>c</i> is an ordinary, special, or indexed character; or a <i>range expression.</i> A class thus defined can then be referred to in a <b>cflags</b> request in lieu of listing all the characters within it.</dd>
<dd>Since class and special character names share the same name space, we recommend starting and ending the class name with “<b>[</b>” and “<b>]</b>”, respectively, to avoid collisions with existing special character names defined by GNU <i>troff</i> or the user (with <b>char</b> and related requests). This practice applies the presence of “<b>]</b>” in the class name to prevent the usage of the special character escape form “<b>\[</b>...<b>]</b>”, you must therefore access a class thus named via the <b>\C</b> escape sequence.</dd> 
 
<dd>An argument <i>c</i> can alternatively be a <i>range expression</i> consisting of a start character followed by “<b>-</b>” and then an end character. Internally, GNU <i>troff</i> converts these two character names to Unicode code points (according to the <i>groff</i> glyph list [GGL]), which determine the start and end values of the range. If that conversion fails, GNU <i>troff</i> skips the range expression and any remaining arguments.</dd></dl>
<dl> 
<dt><b>.close </b><i>stream</i></dt> 
<dd>Close the named <i>stream</i>, invalidating it as an argument to the “<b>write</b>” request. See “<b>open</b>”.</dd> 
<dt><b>.composite </b><i>c1 c2</i></dt> 
<dd>Map ordinary or special character <i>c1</i> to <i>c2</i> when <i>c1</i> is a combining component in a composite character. Typically, <b>composite</b> is used to map a spacing character to a combining one. See <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7).</dd> 
<dt><b>.continue</b></dt> 
<dd>Skip the remainder of a “<b>while</b>” loop's body, immediately retesting its conditional expression. See “<b>break</b>” above.</dd> 
<dt><b>.color </b>[<i>b</i>]</dt> 
<dd>Enable or disable output of color-related device-independent output commands per Boolean expression <i>b</i>. It is enabled by default, and if <i>b</i> is omitted.</dd> 
<dt><b>.cp </b>[<i>b</i>]</dt> 
<dd>Enable or disable AT&amp;T <i>troff</i> compatibility mode per Boolean expression <i>b</i>. It is disabled by default, and enabled if <i>b</i> is omitted. In compatibility mode, long names are not recognized, and the incompatibilities they cause do not arise.</dd> 
<dt><b>.defcolor </b><i>ident scheme color-component </i></dt> 
<dd>... Define a color named <i>ident.</i> <i>scheme</i> identifies a color space and determines the number of required <i>color-component</i>s; it must be one of “<b>rgb</b>” (three components), “<b>cmy</b>” (three components), “<b>cmyk</b>” (four components), or “<b>gray</b>” (one component). “<b>grey</b>” is accepted as a synonym of “<b>gray</b>”. Each color component can be encoded as a hexadecimal value starting with <b>#</b> or <b>##</b>. The former indicates that each component is in the range 0–255 (0–FF), the latter the range 0–65535 (0–FFFF). Alternatively, a component can be specified as a decimal fraction in the range 0–1, interpreted using a default scaling unit of “<b>f</b>”, which multiplies its value by 65,536 (but clamps it at 65,535).</dd>
<dd>Each output device has a color named “<b>default</b>”, which cannot be redefined. A device's default stroke and fill colors are not necessarily the same.</dd></dl>
<dl> 
<dt><b>.de1 </b><i>ident </i>[<i>end-name</i>]</dt> 
<dd>As “<b>de</b>”, but GNU <i>troff</i> disables compatibility mode while interpreting <i>name:</i> it inserts a <i>compatibility save</i> token at the beginning of the macro definition, and a <i>compatibility restore</i> token at its end. See <b>.am1</b> above.</dd> 
<dt><b>.dei </b><i>name </i>[<i>end-name</i>]</dt> 
<dd>Define macro indirectly, with the name of the macro to be defined in string <i>name</i> and the name of the end macro terminating its definition in string <i>end-name</i>.</dd> 
<dt><b>.dei1 </b><i>name </i>[<i>end-name</i>]</dt> 
<dd>As <b>dei</b>, but GNU <i>troff</i> disables compatibility mode while interpreting the macro named by the contents of string <i>name.</i> See <b>am1</b> and <b>de1</b> above.</dd> 
<dt><b>.device </b>[[<b>&quot;</b>]<i>character-sequence</i>]</dt> 
<dd>Embed <i>character-sequence</i> into GNU <i>troff</i> output as parameters to an “x<b>X”</b> device extension command; see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5). The output driver or other postprocessor interprets <i>character-sequence</i> as it sees fit.</dd> 
<dt><b>.devicem </b><i>name</i></dt> 
<dd>Write contents of macro or string <i>name</i> to <i>troff</i> output as the argument to a device extension command.</dd> 
<dt><b>.do </b><i>name </i>[<i>argument</i> ...]</dt> 
<dd>Interpret the string, request, diversion, or macro <i>name</i> (along with any further arguments) with compatibility mode disabled. Compatibility mode is restored (only if it was active) when the interpolation of <i>name</i> is interpreted; that is, the restored compatibility state applies to the request or contents of the macro, string, or diversion <i>name</i>, its arguments, and data read from files or pipes if <i>name</i> is the “<b>so</b>”, <b>soquiet</b>, <b>mso</b>, <b>msoquiet</b>, or <b>pso</b> request.</dd> 
<dt><b>.ds1 </b><i>name </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>As <b>ds</b>, but GNU <i>troff</i> disables AT&amp;T compatibility mode while interpreting <i>name</i>: it inserts a “compatibility save” token at the beginning of <i>contents</i>, and a “compatibility restore” token after it.</dd> 
<dt><b>.ecr</b></dt> 
<dd>Restore the escape character saved with <b>ecs</b>, or set escape character to “<b>\</b>” if none has been saved.</dd> 
<dt><b>.ecs</b></dt> 
<dd>Save the current escape character.</dd> 
<dt><b>.evc </b><i>env</i></dt> 
<dd>Copy the properties of environment <i>env</i> to the current environment, except for:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>a partially collected line, if present;</dd> 
<dt>•</dt> 
<dd>the interruption status of the previous input line (due to use of the <b>\c</b> escape sequence);</dd> 
<dt>•</dt> 
<dd>the count of remaining lines to center, to right-align, or to underline (with or without underlined spaces)—these are set to zero;</dd> 
<dt>•</dt> 
<dd>the activation status of temporary indentation;</dd> 
<dt>•</dt> 
<dd>input traps and their associated data;</dd> 
<dt>•</dt> 
<dd>the activation status of line numbering (which can be reactivated with “<b>.nm +0</b>”); and</dd> 
<dt>•</dt> 
<dd>the count of consecutive hyphenated lines (set to zero).</dd>
<dd>Copying an environment to itself discards the foregoing data.</dd></dl>
<dl> 
<dt><b>.fam </b>[<i>fml</i>]</dt> 
<dd>Set default font family to <i>fml</i>. With no argument, the previous font family is selected, and if none, the formatter's default family. This default is “T” (Times), but can be overridden by the output device—see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5). The default font family is associated with the environment. See <b>\F</b>.</dd> 
<dt><b>.fchar </b><i>c </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>Define fallback character <i>c</i> as <i>contents</i>. As <b>char</b>, but while that request hides a glyph with the same name in the selected font, <b>fchar</b> definitions are used only if the font lacks a glyph for <i>c</i>. GNU <i>troff</i> performs this test before searching special fonts.</dd> 
<dt><b>.fcolor </b>[<i>col</i>]</dt> 
<dd>Select <i>col</i> as the environment's fill color, or, without an argument, restore the previous fill color, or the default if there is none.</dd> 
<dt><b>.fschar </b><i>f c </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>Define fallback special character <i>c</i> for font <i>f</i> as <i>contents</i>. As <b>char</b>, but GNU <i>troff</i> locates a character defined by <b>fschar</b> after any fonts named as arguments to the <b>fspecial</b> are searched and before those named as arguments to the “<b>special</b>” request.</dd> 
<dt><b>.fspecial </b><i>f </i>[<i>s </i>...]</dt> 
<dd>Declare each font <i>s</i> as special only when font <b>f</b> is selected. Initially, a font <i>f</i>'s list of associated special fonts is empty for all <i>f.</i> GNU <i>troff</i> searches fonts specified as arguments to the “<b>special</b>” request after those given as arguments to the <b>fspecial</b> request. See “<b>special</b>”.</dd> 
<dt><b>.ftr </b><i>f </i>[<i>g</i>]</dt> 
<dd>Translate font <i>f</i> to <i>g</i>. Whenever a font named <i>f</i> is referred to in an <b>\f</b> escape sequence, in the <b>F</b> and <b>S</b> conditional expression operators, or in the <b>ft</b>, <b>ul</b>, <b>bd</b>, <b>cs</b>, <b>tkf</b>, “<b>special</b>”, <b>fspecial</b>, <b>fp</b>, or <b>sty</b> requests, font <i>g</i> is used. If <i>g</i> is missing or identical to <i>f</i>, then font <i>f</i> is not translated.</dd> 
<dt><b>.fzoom </b><i>f </i>[<i>zoom</i>]</dt> 
<dd>Set zoom factor <i>zoom</i> for font <i>f</i>. <i>zoom</i> must be a non-negative integer; it scales the magnification by thousandths with 1000 as a basis. If <i>zoom</i> is missing or equal to zero or 1000, font <i>f</i> is not magnified. <i>f</i> must be a resolved font name, not an abstract style or mounting position.</dd> 
<dt><b>.gcolor </b>[<i>col</i>]</dt> 
<dd>Select <i>col</i> as the environment's stroke color, or, without an argument, restore the previous stroke color, or the default if there is none.</dd> 
<dt><b>.hcode </b><i>dst1 src1 </i><b></b>[<i>dst2 src2</i>] ...</dt> 
<dd>Set the hyphenation code of character <i>dst1</i> to that of <i>src1</i>, and so on. <i>dst1</i> must be an ordinary character (other than a numeral) or a special character, and <i>src1</i> must be an ordinary character (other than a numeral) or a special character to which a hyphenation code has already been applied. Assigning the code of an ordinary character to itself effectively creates a unique hyphenation code (which can then be copied to others). <b>hcode</b> ignores spaces between arguments. If any argument is invalid, <b>hcode</b> reports an error and stops reading them.</dd> 
<dt><b>.hla </b>[<i>lang</i>]</dt> 
<dd>Set the hyphenation language to <i>lang</i>, or clear it if there is no argument. Hyphenation exceptions specified with the <b>hw</b> request and hyphenation patterns and exceptions specified with the <b>hpf</b> and <b>hpfa</b> requests are associated with the hyphenation language. The <b>hla</b> request is usually invoked by a localization file, which is in turn loaded by the <i>troffrc</i> or <i>troffrc-end</i> file; see the <b>hpf</b> request below.</dd> 
<dt><b>.hlm </b>[<i>n</i>]</dt> 
<dd>Set the consecutive automatically hyphenated line limit to <i>n.</i> A negative value means “no limit”. Omitting <i>n</i> implies a limit of <b>-1</b>. This value is associated with the environment. Only lines output from a given environment count toward the maximum associated with that environment. Hyphens resulting from <b>\%</b> are counted; explicit hyphens are not.</dd> 
<dt><b>.hpf </b>[<b>&quot;</b>]<i>pattern-file</i></dt> 
<dd>Read hyphenation patterns from <i>pattern-file</i>. This file is sought in the same way that macro files are with the <b>mso</b> request.</dd>
<dd>The <i>pattern-file</i> should have the same format as (simple) TeX pattern files. The following scanning rules are implemented.</dd></dl> <dl> 
<dt>•</dt> 
<dd>A percent sign starts a comment (up to the end of the line) even if preceded by a backslash.</dd> 
<dt>•</dt> 
<dd>“Digraphs” like <b>\$</b> are not supported.</dd> 
<dt>•</dt> 
<dd>“<b>^^</b><i>xx</i>” (where each <i>x</i> is 0–9 or a–f) and <b>^^</b><i>c</i> (character <i>c</i> in the code point range 0–127 decimal) are recognized; other uses of <b>^</b> cause an error.</dd> 
<dt>•</dt> 
<dd>No macro expansion is performed.</dd> 
<dt>•</dt> 
<dd><b>hpf</b> checks for the expression <b>\patterns{</b>...<b>}</b> (possibly with whitespace before or after the braces). Everything between the braces is taken as hyphenation patterns. Consequently, “<b>{</b>” and “<b>}</b>” are not allowed in patterns.</dd> 
<dt>•</dt> 
<dd>Similarly, <b>\hyphenation{</b>...<b>}</b> gives a list of hyphenation exceptions.</dd> 
<dt>•</dt> 
<dd><b>\endinput</b> is recognized also.</dd> 
<dt>•</dt> 
<dd>For backward compatibility, if <b>\patterns</b> is missing, the whole file is treated as a list of hyphenation patterns (but the “<b>%</b>” character is still recognized as the start of a comment).</dd>
<dd>Use the <b>hcode</b> request (see above) to map the encoding used in hyphenation pattern files to <i>groff</i>'s input encoding.</dd> 
 
<dd>GNU <i>troff</i> ties the set of hyphenation patterns to the hyphenation language code selected by the <b>hla</b> request. The <b>hpf</b> request is usually invoked by a localization file loaded by the <i>troffrc</i> file. <i>groff</i> provides localization files for several languages; See subsection “Localization packages” of <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5). For Western languages, the localization file sets the default hyphenation mode and loads hyphenation patterns and exceptions. By default, <i>troffrc</i> loads the localization file for English.</dd> 
 
<dd>A second call to <b>hpf</b> (for the same language) replaces the old patterns with the new ones.</dd> 
 
<dd>Invoking <b>hpf</b> causes an error if there is no hyphenation language.</dd> 
 
<dd>If no <b>hpf</b> request is specified (either in the document, in a file loaded at startup, or in a macro package), GNU <i>troff</i> won't automatically hyphenate at all.</dd></dl>
<dl> 
<dt><b>.hpfa </b>[<b>&quot;</b>]<i>pattern-file</i></dt> 
<dd>As <b>hpf</b>, except that the hyphenation patterns and exceptions from <i>pattern-file</i> are appended to the patterns already applied to the hyphenation language of the environment.</dd> 
<dt><b>.hpfcode </b><i>a b</i><b></b> [<i>c d</i>] ...</dt> 
<dd><i>Caution:</i> This request will be withdrawn in a future <i>groff</i> release. Use <b>hcode</b> instead.</dd>
<dd>Define mapping values for character codes in pattern files. <b>hpf</b> or <b>hpfa</b> apply the mapping after reading or appending to the active list of patterns. Its arguments are pairs of character codes—integers from 0 to 255. The request maps character code <i>a</i> to code <i>b</i>, code <i>c</i> to code <i>d</i>, and so on. Character codes that would otherwise be invalid in GNU <i>troff</i> can be used. By default, every code maps to itself except those for letters “A” to “Z”, which map to those for “a” to “z”.</dd></dl>
<dl> 
<dt><b>.hydefault </b><i>mode</i></dt> 
<dd>Set hyphenation mode default to <i>mode.</i> When the <b>hy</b> request is invoked without an argument, this mode is selected. The hyphenation mode default is associated with the environment. The formatter's default is <b>1</b> for AT&amp;T <i>troff</i> compatibility. <i>groff</i> locale files generally set a more appropriate one; see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5).</dd> 
<dt><b>.hym </b>[<i>length</i>]</dt> 
<dd>Set the (right) hyphenation margin to <i>length</i>. If the adjustment mode is not “<b>b</b>” or “<b>n</b>”, the line is not hyphenated if it is shorter than <i>length</i>. Without an argument, the default hyphenation margin is reset to its default value, 0. The default scaling unit is “<b>m</b>”. The hyphenation margin is associated with the environment. A negative argument resets the hyphenation margin to zero, emitting a warning in category “<b>range</b>”.</dd> 
<dt><b>.hys </b>[<i>hyphenation-space</i>]</dt> 
<dd>Suppress hyphenation of the line in adjustment modes “<b>b</b>” or “<b>n</b>”, if that adjustment can be achieved by adding no more than <i>hyphenation-space</i> extra space to each inter-word space. Without an argument, the hyphenation space adjustment threshold is set to its default value, 0. The default scaling unit is “<b>m</b>”. The hyphenation space adjustment threshold is associated with the environment. A negative argument resets the hyphenation space adjustment threshold to zero, emitting a warning in category “<b>range</b>”.</dd> 
<dt><b>.itc </b>n [<i>mac</i>]</dt> 
<dd>As “<b>it</b>”, but lines interrupted with the <b>\c</b> escape sequence do not apply to the line count.</dd> 
<dt><b>.kern </b>[<i>b</i>]</dt> 
<dd>Enable or disable pairwise kerning of glyphs in the environment per Boolean expression <i>b</i>. It is enabled by default, and if <i>b</i> is omitted.</dd> 
<dt><b>.length </b><i>reg </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>Compute the number of characters in <i>contents</i> and store the count in the register <i>reg</i>. If <i>reg</i> doesn't exist, GNU <i>troff</i> creates it.</dd>
<dd><i>Caution:</i> If you interpolate a macro or diversion in <i>contents</i> (see section “Punning Names” in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)), the <b>length</b> request counts characters (or nodes) only up to the first newline, and leaves the rest on the input stream. In conventional circumstances, that means the remainder is interpreted, and may be formatted. To discover the length of any string, macro, or diversion, use the <b>pm</b> request. See section “Debugging” below.</dd></dl>
<dl> 
<dt><b>.linetabs </b>[<i>b</i>]</dt> 
<dd>Activate or deactivate line-tabs in the environment per Boolean expression <i>b</i>. They are inactive by default, and activated if <i>b</i> is omitted. When line-tabs are active, tab stops are computed relative to the start of the pending output line instead of the drawing position corresponding to the start of the input line.</dd> 
<dt><b>.lsm </b>[<i>name</i>]</dt> 
<dd>Set a leading space trap, calling the macro <i>name</i> when GNU <i>troff</i> encounters leading spaces on a text line; the implicit line break that normally happens in this case is suppressed. The formatter stores the count of leading spaces on the text line in register <b>lsn</b>, and the amount of corresponding horizontal motion in register <b>lss</b>, irrespective of whether a leading space trap is set. When it is, GNU <i>troff</i> removes the leading spaces from the input line and produces no motion before calling <i>name</i>.</dd>
<dd>If no argument is supplied, GNU <i>troff</i> restablishes the default handling of leading spaces on text lines (breaking the line when filling, and formatting a horizontal motion of <b>\n[lsn]</b> word spaces).</dd></dl>
<dl> 
<dt><b>.mso </b>[<b>&quot;</b>]<i>file</i></dt> 
<dd>As “<b>so</b>”, except that GNU <i>troff</i> searches for the specified <i>file</i> in the same directories as macro files; see <i>GROFF_TMAC_PATH</i> in section “Environment” of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) and <b>-m</b> in section “Options” of the same page. If <i>file</i> does not exist or is not readable, a warning in category “<b>file</b>” is emitted and the request has no other effect.</dd> 
<dt><b>.msoquiet </b>[<b>&quot;</b>]<i>file</i></dt> 
<dd>As <b>mso</b>, but no warning is emitted if <i>file</i> does not exist.</dd> 
<dt><b>.nop</b> [<i>input</i>]</dt> 
<dd>Interpret <i>input</i> as if it were an input line. <b>nop</b> resembles “<b>.if 1</b>”; it puts a break on the output if <i>input</i> is empty. Unlike “<b>if</b>”, it cannot govern conditional blocks. Its application is to maintain consistent indentation within macro definitions even when formatting output.</dd> 
<dt><b>.nroff</b></dt> 
<dd>Make the <b>n</b> conditional expression evaluate true and <b>t</b> false. See <b>troff</b>.</dd> 
<dt><b>.open </b><i>ident </i>[<b>&quot;</b>]<i>file</i></dt> 
<dd>Open <i>file</i> for writing and associate a stream named <i>ident</i> with it, making it available for “<b>write</b>” requests. Unsafe request; disabled by default. Also see <b>writec</b> and “<b>close</b>”.</dd> 
<dt><b>.opena </b><i>ident </i>[<b>&quot;</b>]<i>file</i></dt> 
<dd>As “<b>open</b>”, but appends to <i>file</i> if it already exists instead of overwriting it.</dd> 
<dt><b>.output</b> [<b>&quot;</b>]<i>character-sequence</i></dt> 
<dd>Emit <i>character-sequence</i>, transparently to GNU <i>troff</i> output; this usage is similar to that of <b>\!</b> when it occurs in the top-level diversion.</dd> 
<dt><b>.pchar </b><i>c </i>...</dt> 
<dd>Report, to the standard error stream, information about each character (be it ordinary, special, or indexed) or character class <i>c</i>. A character defined by a request (<b>char</b>, <b>fchar</b>, <b>fschar</b>, or <b>schar</b>) reports its contents as a JSON-encoded string, but the output is not otherwise in JSON format.</dd> 
<dt><b>.pcolor</b> [<i>col</i> ...]</dt> 
<dd>Report, to the standard error stream, each defined color named <i>col</i>, its color space identifier, and channel value assignments, or, without arguments, those of all defined colors. A device's default stroke and/or fill colors, “default”, are not listed since they are immutable and their details unknown to the formatter.</dd> 
<dt><b>.pcomposite</b></dt> 
<dd>Report, to the standard error stream, the list of configured composite character mappings. See “<b>composite</b>” above. The “from” code point is listed first, followed by its “to” mapping.</dd> 
<dt><b>.pev</b></dt> 
<dd>Report the state of the current environment followed by that of all other environments to the standard error stream.</dd> 
<dt><b>.pfp</b></dt> 
<dd>Report, to the standard error stream, the list of occupied font mounting positions. Occupied mounting positions are listed, one per line, in increasing order, followed by the typeface name; if the name corresponds to an abstract style, the entry ends there. Otherwise, the name of the font description file and the font's “internal name” datum, the meaning of which varies by output device, follow.</dd> 
<dt><b>.pftr</b></dt> 
<dd>Report, to the standard error stream, the list of font translations. See <b>pftr</b> above. The “from” font identifier is listed first, followed by its “to” translation.</dd> 
<dt><b>.phw</b></dt> 
<dd>Report, to the standard error stream, the list of hyphenation exception words associated with the hyphenation language selected by the <b>hla</b> request. A “<b>-</b>” marks each hyphenation point. A word prefixed with “<b>-</b>” is not hyphenated at all. The report suffixes words to which automatic hyphenation applies (meaning those defined in a hyphenation pattern file rather than with the <b>hw</b> request) with a tab and asterisk “<b>*</b>”.</dd> 
<dt><b>.pline</b></dt> 
<dd>Report, in JSON syntax to the standard error stream, the list of output nodes corresponding to the pending output line. In JSON, a pair of empty brackets “<b>[ ]</b>” represents an empty list. A <i>pending</i> output line has not yet undergone adjustment, and lacks a line number and margin character (all as applicable).</dd> 
<dt><b>.pnr</b> [<i>reg</i> ...]</dt> 
<dd>Report the name and value and, if its type is numeric, the autoincrement amount and assigned format of each register <i>reg</i>, or, without arguments, those of all defined registers, to the standard error stream.</dd> 
<dt><b>.psbb</b><i> file</i></dt> 
<dd>Get the bounding box of a PostScript image <i>file</i>. This file must conform to Adobe's Document Structuring Conventions; the request attempts to extract the bounding box values from a <b>%%BoundingBox</b> comment. After invocation, the <i>x</i> and <i>y</i> coordinates (in PostScript units) of the lower left and upper right corners can be found in the registers <b>\n[llx]</b>, <b>\n[lly]</b>, <b>\n[urx]</b>, and <b>\n[ury]</b>, respectively. If an error occurs, these four registers are set to zero.</dd> 
<dt><b>.pso </b>[<b>&quot;</b>]<i>command</i></dt> 
<dd>As “<b>so</b>”, except that input comes from the standard output stream of <i>command</i>, which is passed to <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3).</dd> 
<dt><b>.pstream</b></dt> 
<dd>Report, in JSON syntax to the standard error stream, the list of open streams, including the name of each open stream, the name of the file backing it, and its mode (writing or appending).</dd> 
<dt><b>.pwh</b></dt> 
<dd>Report the names and vertical positions, in basic units, of all page location traps to the standard error stream. GNU <i>troff</i> reports empty slots in the list, where a trap had been planted but subsequently (re)moved, because they can affect the visibility of subsequently planted traps.</dd> 
<dt><b>.pvs</b><i> ±n</i></dt> 
<dd>Set the post-vertical line spacing to <i>n</i>; default scaling unit is “<b>p</b>”. With no argument, the post-vertical line space is set to its previous value.</dd>
<dd>In GNU <i>troff</i>, the distance between text baselines consists of the extra pre-vertical line spacing set by the most negative <b>\x</b> argument on the pending output line, the vertical spacing (<b>vs</b>), the extra post-vertical line spacing set by the most positive <b>\x</b> argument on the pending output line, and the post-vertical line spacing set by this request.</dd></dl>
<dl> 
<dt><b>.rchar </b><i>c</i>...</dt> 
<dd>Remove definition of each ordinary, special, or indexed character <i>c</i>, undoing the effect of a <b>char</b>, <b>fchar</b>, or <b>schar</b> request. Spaces need not separate <i>c</i> arguments. The character definition removed (if any) is the first encountered in the resolution process documented in section “Using Symbols” of <i>Groff: The GNU Implementation of troff</i>. Glyphs, which are defined by font description files, cannot be removed.</dd> 
<dt><b>.return </b>[<i>input</i>]</dt> 
<dd>Stop interpreting an interpolated macro, skipping to the end of its definition. Do not confuse “<b>return</b>” with <b>rt</b>. If called with an argument <i>input,</i> GNU <i>troff</i> performs the skip twice—once within the macro being interpreted and once in an enclosing macro, permitting a macro to wrap the request (as <i>trace.tmac</i> does).</dd> 
<dt><b>.rfschar </b><i>f c </i><b></b>...</dt> 
<dd>Remove each fallback special character <i>c</i> for font <i>f</i>. Spaces need not separate <i>c</i> arguments. See <b>fschar</b>.</dd> 
<dt><b>.rj </b>[<i>n</i>]</dt> 
<dd>Break, right-align the next <i>n</i> (default: 1) input lines, then break again. <b>rj</b> implies “<b>.ce 0</b>”, and <b>ce</b> implies “<b>.rj 0</b>”. Invoking the request with the no-break control character suppresses the first break.</dd> 
<dt><b>.rnn</b><i> r1 r2</i></dt> 
<dd>Rename register <i>r1</i> to <i>r2</i>. If <i>r1</i> doesn't exist, the request is ignored.</dd> 
<dt><b>.schar </b><i>c </i>[[<b>&quot;</b>]<i>contents</i>]</dt> 
<dd>Define global fallback character <i>c</i> as <i>contents</i>. As <b>char</b>, but GNU <i>troff</i> locates a character defined with <b>schar</b> after any fonts named as arguments to the “<b>special</b>” request and before any mounted special fonts.</dd> 
<dt><b>.shc</b> [<i>c</i>]</dt> 
<dd>Set the soft hyphen character, inserted when a word is hyphenated automatically or at a hyphenation character, to <i>c</i>. If <i>c</i> is omitted, the soft hyphen character is set to the default, <b>\[hy]</b>. If the selected glyph does not exist in the font in use at a potential hyphenation point, then the line is not broken at that point. Neither character definitions (<b>char</b> and similar) nor translations (<b>tr</b> and similar) are considered when assigning the soft hyphen character.</dd> 
<dt><b>.shift </b>[<i>n</i>]</dt> 
<dd>Shift macro or string parameters <i>n</i> places (by 1 if <i>n</i> omitted): argument <i>i</i> becomes argument <i>i</i>-<i>n</i>; arguments 1 to <i>n</i> become unavailable. Shifting by a non-positive amount, or outside of a macro or string definition, performs no operation. The register <b>.$</b> adjusts its value accordingly.</dd> 
<dt><b>.sizes </b><i>s1 s2 </i><b></b>... <i>sn </i>[<b>0</b>]</dt> 
<dd>Set the available type sizes to <i>s1</i>, <i>s2</i>, ... <i>sn</i> scaled points. The list of sizes can be terminated by an optional “<b>0</b>”. Each <i>si</i> can also be a range <i>m</i>–<i>n</i>. In contrast to the device description file directive of the same name (see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)), the argument list can't extend over more than one line.</dd> 
<dt><b>.soquiet </b>[<b>&quot;</b>]<i>file</i></dt> 
<dd>As “<b>so</b>”, but no warning is emitted if <i>file</i> does not exist.</dd> 
<dt><b>.special </b>[<i>s </i>...]</dt> 
<dd>Declare each font <i>s</i> as special, irrespective of its description file, populating a list that GNU <i>troff</i> searches, in order, to find the glyph demanded. GNU <i>troff</i> mounts each font <i>s.</i> Invoking <b>special</b> without arguments empties the list. A font is not automatically unmounted if a subsequent <b>special</b> request removes it from the list. Initially, the list is empty. GNU <i>troff</i> searches fonts specified as arguments to the “<b>special</b>” request after those given as arguments to the <b>fspecial</b> request.</dd> 
<dt><b>.spreadwarn </b>[<i>limit</i>]</dt> 
<dd>Emit a “<b>break</b>” warning if the additional space inserted for each space between words in an output line adjusted to both margins with “<b>.ad b</b>” is larger than or equal to <i>limit</i>. A negative value is treated as zero; an absent argument toggles the warning on and off without changing <i>limit</i>. The default scaling unit is <b>m</b>. At startup, <b>spreadwarn</b> is inactive and <i>limit</i> is 3 m.</dd>
<dd>For example, “<b>.spreadwarn 0.2m</b>” warns if <i>troff</i> must add 0.2 m or more to each inter-word space in a line.</dd></dl>
<dl> 
<dt><b>.stringdown</b><i> str</i></dt> 
 
<dt><b>.stringup</b><i> str</i></dt> 
<dd>Alter the string named <i>str</i> by replacing each of its bytes with its lowercase (<b>down</b>) or uppercase (<b>up</b>) version (if one exists). Special characters (see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)) will often transform in the expected way due to the regular naming convention for accented characters. When they do not, use substrings and/or catenation.</dd> 
<dt><b>.sty </b><i>pos style</i></dt> 
<dd>Associate abstract <i>style</i> with non-negative font mounting position <i>pos</i>.</dd> 
<dt><b>.substring </b><i>str start </i><b></b>[<i>end</i>]</dt> 
<dd>Replace the string named <i>str</i> with its substring bounded by the indices <i>start</i> and <i>end</i>, inclusively. The first character in the string has index 0. Negative indices count backward from the end of the string: the last character has index -1, the character before the last has index -2, and so on. If <i>end</i> is omitted, <b>-1</b> is implied.</dd> 
<dt><b>.tkf </b><i>f s1 n1 s2 n2</i></dt> 
<dd>Enable track kerning for font <i>f</i>. When the current font is <i>f</i>, the width of every glyph is increased by an amount between <i>n1</i> and <i>n2</i>; when the current type size is less than or equal to <i>s1</i>, the width is increased by <i>n1</i>; when it is greater than or equal to <i>s2</i>, the width is increased by <i>n2</i>; when the type size is greater than or equal to <i>s1</i> and less than or equal to <i>s2</i>, the increase in width is a linear function of the type size.</dd> 
<dt><b>.tm1</b> [[<b>&quot;</b>]<i>message</i>]</dt> 
<dd>As <b>tm</b>, but removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>message</i>, permitting initial embedded spaces in it.</dd> 
<dt><b>.tmc</b> [[<b>&quot;</b>]<i>message</i>]</dt> 
<dd>As <b>tm1</b>, but does not append a newline.</dd> 
<dt><b>.trf </b><i>file</i></dt> 
<dd>Break and copy <i>file</i> as “throughput” to GNU <i>troff</i> output, discarding characters that are invalid as input; contrast with <b>cf</b>. Each line of <i>file</i> is output as if preceded by <b>\!</b>, but is not interpreted by the formatter. If <i>file</i> does not end with a newline, <b>trf</b> appends one. Invoking the request with the no-break control character suppresses the break.</dd> 
<dt><b>.trin </b><i>abcd</i></dt> 
<dd>As the <b>tr</b> request, but the <b>asciify</b> request uses the character code (if any) before the character translation.</dd> 
<dt><b>.trnt </b><i>abcd</i></dt> 
<dd>As the <b>tr</b> request, but the translations do not apply to text that is transparently throughput into a diversion with <b>\!</b>.</dd> 
<dt><b>.troff</b></dt> 
<dd>Make the <b>t</b> conditional expression evaluate true and <b>n</b> false. See <b>nroff</b>.</dd> 
<dt><b>.unformat </b><i>div</i></dt> 
<dd>Unformat the diversion <i>div</i>. Unlike <b>asciify</b>, “<b>unformat</b>” handles only tabs and spaces between words, the latter usually arising from spaces or newlines in the input. Tabs are treated as input tokens, and spaces become adjustable again. The vertical sizes of lines are not preserved, but glyph information (font, type size, space width, and so on) is retained.</dd> 
<dt><b>.vpt </b>[<i>b</i>]</dt> 
<dd>Enable or disable vertical position traps per Boolean expression <i>b</i>. They are enabled by default, and if <i>b</i> is omitted. Vertical position traps are those set by the <b>ch</b>, <b>wh</b>, and <b>dt</b> requests. Vertical position trap enablement is global.</dd> 
<dt><b>.warn </b>[<i>n</i>]</dt> 
<dd>Select categories of warnings to be reported. <i>n</i> is the sum of the numeric codes associated with each warning category that is to be enabled; all other categories are disabled. The categories and their associated codes are listed in section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1). For example, “<b>.warn 0</b>” disables all warnings, and “<b>.warn 1</b>” disables all warnings except those about missing glyphs. If no argument is given, all warning categories are enabled.</dd> 
<dt><b>.warnscale </b><i>scaling-unit</i></dt> 
<dd>Select scaling unit used in certain warnings (one of <b>u</b>, <b>i</b>, <b>c</b>, <b>p</b>, or <b>P</b>; default: <b>i</b>). Ignored on <i>nroff</i>-mode output devices, for which these diagnostics report the vertical page location in lines, and the horizontal page location in ens.</dd> 
<dt><b>.while</b><i> cond-expr input</i></dt> 
<dd>Evaluate the conditional expression <i>cond-expr</i>, and repeatedly execute <i>input</i> unless and until <i>cond-expr</i> evaluates false. <i>input,</i> which is often a conditional block, is referred to as the “<b>while</b>” request's <i>body.</i></dd>
<dd>GNU <i>troff</i> treats the body of a “<b>while</b>” request similarly to that of a <b>de</b> request (albeit one not read in copy mode), but stores it under an internal name and deletes it when the loop finishes. The operation of a macro containing a “<b>while</b>” request can slow significantly if its body is large. Each time GNU <i>troff</i> interpolates the macro, it parses and stores the “<b>while</b>” body again. An often better solution—and one that is more portable, since AT&amp;T <i>troff</i> lacked the “<b>while</b>” request—is to instead write a recursive macro, which is parsed only once (unless you redefine it). To prevent infinite loops, GNU <i>troff</i> limits the default number of available recursion levels to 1,000 or somewhat less (because things other than macro calls can be on the input stack). You can disable this protective measure, or alter the limit, by setting the <b>slimit</b> register. See section “Debugging” below.</dd> 
 
<dd>If a “<b>while</b>” body begins with a conditional block, its closing brace must end an input line.</dd> 
 
<dd>The “<b>break</b>” and “<b>continue</b>” requests alter a “<b>while</b>” loop's flow of control.</dd></dl>
<dl> 
<dt><b>.write </b><i>stream </i>[[<b>&quot;</b>]<i>character-sequence</i>]</dt> 
<dd>Write <i>character-sequence</i>, a sequence of ordinary characters, spaces, or tabs read in copy mode, to <i>stream</i>, which must previously have been the subject of an “<b>open</b>” (or <b>opena</b>) request, followed by a newline. GNU <i>troff</i> flushes the stream after writing to it.</dd> 
<dt><b>.writec </b><i>stream </i>[[<b>&quot;</b>]<i>character-sequence</i>]</dt> 
<dd>As “<b>write</b>”, but does not append a newline to <i>contents</i>.</dd> 
<dt><b>.writem </b><i>stream name</i></dt> 
<dd>Write the contents of the macro or string <i>name</i> to <i>stream</i>, which must previously have been the subject of an “<b>open</b>” (or <b>opena</b>) request. GNU <i>troff</i> reads the contents of <i>name</i> in copy mode.</dd>
</dl> <h3>Altered registers</h3>
<p>GNU <i>troff</i> alters the semantics of two AT&amp;T <i>troff</i> registers and imparts semantics to two others that CSTR #54 documented as “reserved”.</p>
<dl> 
<dt><b>\n[.R]</b></dt> 
<dd>Because GNU <i>troff</i> dynamically manages register storage, it repurposes the <b>.R</b> register to interpolate the maximum integer representable in the formatter. Favor its use over numeric literals with many zeroes or nines to indicate an arbitrary large quantity.</dd> 
<dt><b>\n[.s]</b></dt> 
<dd>In GNU <i>troff</i>, the <b>.s</b> register is string-valued; it interpolates the type size in typographical points, which can be represented as a decimal fraction.</dd> 
<dt><b>\n[.x]</b></dt> 
<dd>Interpolate major version number of the running <i>troff</i> formatter. For example, if the version number is 1.23.0, then <b>\n[.x]</b> contains 1.</dd> 
<dt><b>\n[.y]</b></dt> 
<dd>Interpolate minor version number of the running <i>troff</i> formatter. For example, if the version number is 1.23.0, then <b>\n[.y]</b> contains 23. Also see <b>\n[.Y]</b> below.</dd>
</dl> <h3>New registers</h3>
<p>GNU <i>troff</i> exposes more formatter state via many new read-only registers. Their names often correspond to the requests that affect them.</p>
<dl> 
<dt><b>\n[.br]</b></dt> 
<dd>Within a macro definition, interpolate 1 if the macro is called with the “normal” control character (“.” by default), and 0 otherwise. This facility allows requests to be reliably wrapped by a macro. Interpolating the <b>.br</b> register outside of a macro definition makes no sense.</dd> 
<dt><b>\n[.C]</b></dt> 
<dd>Interpolate 1 if AT&amp;T <i>troff</i> compatibility mode is in effect, 0 otherwise. See <b>cp</b>.</dd> 
<dt><b>\n[.cdp]</b></dt> 
<dd>Interpolate depth of last glyph added to the environment. It is positive if the glyph extends below the baseline.</dd> 
<dt><b>\n[.ce]</b></dt> 
<dd>Interpolate count of input lines remaining to be centered in the environment.</dd> 
<dt><b>\n[.cht]</b></dt> 
<dd>Interpolate height of last glyph added to the environment. It is positive if the glyph extends above the baseline.</dd> 
<dt><b>\n[.color]</b></dt> 
<dd>Interpolate 1 if color output is enabled, 0 otherwise.</dd> 
<dt><b>\n[.cp]</b></dt> 
<dd>Within a “<b>do</b>” request, interpolate the saved value of compatibility mode (see <b>\n[.C]</b> above).</dd> 
<dt><b>\n[.csk]</b></dt> 
<dd>Interpolate skew of last glyph added to the environment. The <i>skew</i> of a glyph is how far to the right of the center of a glyph the center of an accent over that glyph is to be placed.</dd> 
<dt><b>\n[.ev]</b></dt> 
<dd>Interpolate name of current environment. This is a string-valued register.</dd> 
<dt><b>\n[.fam]</b></dt> 
<dd>Interpolate name of the environment's default font family. This is a string-valued register.</dd> 
<dt><b>\n[.fn]</b></dt> 
<dd>Interpolate resolved name of the font selected in the environment. This is a string-valued register.</dd> 
<dt><b>\n[.fp]</b></dt> 
<dd>Interpolate next free non-zero font mounting position.</dd> 
<dt><b>\n[.g]</b></dt> 
<dd>Interpolate 1. Test with “<b>if</b>” or <b>ie</b> to check whether GNU <i>troff</i> is the formatter.</dd> 
<dt><b>\n[.height]</b></dt> 
<dd>Interpolate the rescaled height of the environment's selected font, in scaled points. It is zero if the font height is not rescaled. See <b>\H</b>.</dd> 
<dt><b>\n[.hla]</b></dt> 
<dd>Interpolate hyphenation language of the environment. This is a string-valued register.</dd> 
<dt><b>\n[.hlc]</b></dt> 
<dd>Interpolate count of immediately preceding consecutive hyphenated lines in the environment.</dd> 
<dt><b>\n[.hlm]</b></dt> 
<dd>Interpolate maximum number of consecutive hyphenated lines allowed in the environment.</dd> 
<dt><b>\n[.hy]</b></dt> 
<dd>Interpolate automatic hyphenation mode of the environment.</dd> 
<dt><b>\n[.hydefault]</b></dt> 
<dd>Interpolate hyphenation mode default of the environment.</dd> 
<dt><b>\n[.hym]</b></dt> 
<dd>Inteprolate hyphenation margin of the environment.</dd> 
<dt><b>\n[.hys]</b></dt> 
<dd>Interpolate hyphenation space adjustment threshold of the environment.</dd> 
<dt><b>\n[.in]</b></dt> 
<dd>Interpolate indentation amount applicable to the output line pending in the environment.</dd> 
<dt><b>\n[.int]</b></dt> 
<dd>Interpolate 1 if the text most recently formatted in the environment was “interrupted” or continued with <b>\c</b>, 0 otherwise.</dd> 
<dt><b>\n[.it]</b></dt> 
<dd>Interpolate count of input lines remaining in the environment's pending input trap.</dd> 
<dt><b>\n[.itc]</b></dt> 
<dd>Interpolate 1 if the environment's pending input trap honors the output line continuation escape sequence (<b>\c</b>), 0 otherwise.</dd> 
<dt><b>\n[.itm]</b></dt> 
<dd>Interpolate the name of the macro associated with the environment's pending input trap. This is a string-valued register.</dd> 
<dt><b>\n[.kern]</b></dt> 
<dd>Interpolate 1 if pairwise kerning is enabled, 0 otherwise.</dd> 
<dt><b>\n[.lg]</b></dt> 
<dd>Interpolate ligature mode.</dd> 
<dt><b>\n[.linetabs]</b></dt> 
<dd>Interpolate 1 if line-tabs mode is enabled in the environment, 0 otherwise.</dd> 
<dt><b>\n[.ll]</b></dt> 
<dd>Interpolate line length applicable to the environment's pending output line.</dd> 
<dt><b>\n[.lt]</b></dt> 
<dd>Interpolate the environment's title line length.</dd> 
<dt><b>\n[.m]</b></dt> 
<dd>Interpolate name of the environment's selected stroke color. This is a string-valued register.</dd> 
<dt><b>\n[.M]</b></dt> 
<dd>Interpolate name of the environment's selected fill color. This is a string-valued register.</dd> 
<dt><b>\n[.ne]</b></dt> 
<dd>Interpolate amount of space demanded by the most recent <b>ne</b> request that sprang a page location trap. See <b>\n[.trunc]</b>.</dd> 
<dt><b>\n[.nm]</b></dt> 
<dd>Interpolate 1 if output line numbering is enabled in the environment (even if temporarily suppressed), 0 otherwise.</dd> 
<dt><b>\n[.nn]</b></dt> 
<dd>Interpolate count of lines remaining in the environment for which numbering is suppressed while output line numbering is enabled.</dd> 
<dt><b>\n[.ns]</b></dt> 
<dd>Interpolate 1 if no-space mode is enabled, 0 otherwise.</dd> 
<dt><b>\n[.O]</b></dt> 
<dd>Interpolate output suppression level. See <b>\O</b>.</dd> 
<dt><b>\n[.P]</b></dt> 
<dd>Interpolate 1 if the current page is selected for output, 0 otherwise. See <b>-o</b> command-line option to <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</dd> 
<dt><b>\n[.pe]</b></dt> 
<dd>Interpolate 1 during page ejection, 0 otherwise.</dd> 
<dt><b>\n[.pn]</b></dt> 
<dd>Interpolate next page number (either that set by <b>pn</b>, or that of the current page plus 1).</dd> 
<dt><b>\n[.ps]</b></dt> 
<dd>Interpolate the environment's type size in scaled points.</dd> 
<dt><b>\n[.psr]</b></dt> 
<dd>Interpolate the environment's most recently requested type size in scaled points.</dd> 
<dt><b>\n[.pvs]</b></dt> 
<dd>Interpolate the environment's post-vertical line spacing amount.</dd> 
<dt><b>\n[.rj]</b></dt> 
<dd>Interpolate count of input lines remaining to be right-aligned in the environment.</dd> 
<dt><b>\n[.slant]</b></dt> 
<dd>Interpolate slant in degrees of the environment's selected font. See <b>\S</b>.</dd> 
<dt><b>\n[.sr]</b></dt> 
<dd>Interpolate the environment's most recently requested type size in typographical points. This is a string-valued register.</dd> 
<dt><b>\n[.ss]</b></dt> 
 
<dt><b>\n[.sss]</b></dt> 
<dd>Interpolate values of the environment's minimum inter-word space and supplemental inter-sentence space, respectively, in twelfths of the space width of the selected font.</dd> 
<dt><b>\n[.sty]</b></dt> 
<dd>Interpolate the environment's selected abstract font style, if any. This is a string-valued register.</dd> 
<dt><b>\n[.tabs]</b></dt> 
<dd>Interpolate the environment's tab stop settings (if any) in a form suitable for passage to the <b>ta</b> request. This is a string-valued register.</dd> 
<dt><b>\n[.trap]</b></dt> 
<dd>Interpolate the name of the next vertical position trap after the vertical drawing position. This is a string-valued register.</dd> 
<dt><b>\n[.trunc]</b></dt> 
<dd>Interpolate amount of vertical space truncated by the most recently sprung page location trap, or, if the trap was sprung by an <b>ne</b> request, minus the amount of vertical motion produced by the <b>ne</b> request. In other words, at the point a trap is sprung, <b>\n[.trunc]</b> represents the difference of what the vertical position would have been but for the trap, and what the vertical position actually is. See <b>\n[.ne]</b>.</dd> 
<dt><b>\n[.U]</b></dt> 
<dd>Interpolate 1 if in unsafe mode, 0 otherwise. See <b>-U</b> command-line option to <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</dd> 
<dt><b>\n[.vpt]</b></dt> 
<dd>Interpolate 1 if vertical position traps are enabled, 0 otherwise.</dd> 
<dt><b>\n[.warn]</b></dt> 
<dd>Interpolate warning mask. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</dd> 
<dt><b>\n[.Y]</b></dt> 
<dd>Interpolate revision number of the running <i>troff</i> formatter. For example, if the version number is 1.23.0, then <b>\n[.Y]</b> contains 0. Also see <b>\n[.x]</b> and <b>\n[.y]</b> above.</dd> 
<dt><b>\n[.zoom]</b></dt> 
<dd>Interpolate magnification of the environment's selected font, in thousandths, or 0 if magnification unused. See <b>fzoom</b>.</dd>
</dl>
<p>The following (writable) registers are set by the <b>psbb</b> request.</p>
<dl> 
<dt><b>\n[llx]</b></dt> 
 
<dt><b>\n[lly]</b></dt> 
 
<dt><b>\n[urx]</b></dt> 
 
<dt><b>\n[ury]</b></dt> 
<dd>Interpolate the (upper, lower, left, right) bounding box values (in PostScript units) of the most recently processed PostScript image.</dd>
</dl>
<p>The following (writable) registers are set by the <b>\w</b> escape sequence.</p>
<dl> 
<dt><b>\n[rst]</b></dt> 
 
<dt><b>\n[rsb]</b></dt> 
<dd>Like <b>\n[st]</b> and <b>\n[sb]</b>, but taking account of the heights and depths of glyphs. In other words, these registers store the highest and lowest vertical positions attained by the argument formatted by the <b>\w</b> escape sequence, doing what AT&amp;T <i>troff</i> documented <b>\n[st]</b> and <b>\n[sb]</b> as doing.</dd> 
<dt><b>\n[ssc]</b></dt> 
<dd>The amount of (possibly negative) horizontal space to add to the last glyph before a subscript.</dd> 
<dt><b>\n[skw]</b></dt> 
<dd>How far to right of the center of the last glyph in the <b>\w</b> argument, to place the center of an accent from a roman font over that glyph.</dd>
</dl>
<p>Other writable registers are as follows. Those relating to date and time are initialized using <i><a href="/docs/linux/man/3-localtime/">localtime</a></i>(3) at formatter startup.</p>
<dl> 
<dt><b>\n[c.]</b></dt> 
<dd>Interpolate input line number. <b>\n[.c]</b> is a read-only alias of this register.</dd> 
<dt><b>\n[hours]</b></dt> 
<dd>Interpolate number of hours elapsed since midnight.</dd> 
<dt><b>\n[hp]</b></dt> 
<dd>Interpolate horizontal position relative to that at the start of the input line.</dd> 
<dt><b>\n[lsn]</b></dt> 
 
<dt><b>\n[lss]</b></dt> 
<dd>Interpolate count of leading spaces on input line and amount of corresponding horizontal motion, respectively.</dd> 
<dt><b>\n[minutes]</b></dt> 
<dd>Interpolate number of minutes elapsed in the hour.</dd> 
<dt><b>\n[seconds]</b></dt> 
<dd>Interpolate number of seconds elapsed in the minute.</dd> 
<dt><b>\n[systat]</b></dt> 
<dd>Interpolate return value of <i><a href="/docs/linux/man/3-system/">system</a></i>(3) function executed by most recent <b>sy</b> request.</dd> 
<dt><b>\n[slimit]</b></dt> 
<dd>Interpolates maximum quantity of objects on <i>troff</i>'s internal input stack (default: 1000). If non-positive, there is no limit: recursion can continue until program memory is exhausted.</dd> 
<dt><b>\n[year]</b></dt> 
<dd>Interpolate Gregorian year. AT&amp;T <i>troff</i>'s <b>\n[yr]</b> interpolates the Gregorian year minus 1900.</dd>
</dl> <h3>Delimiters</h3>
<p>AT&amp;T <i>troff</i> recognized slightly varying sets of delimiters when expecting numerical expressions (as with the <b>\h</b> escape sequence), string expressions (as with the <b>\w</b> escape sequence and <b>tl</b> request), and output comparisons (as in “<b>.if #foo#bar# .tm match</b>”). GNU <i>troff</i>, when not in compatibility mode, recognizes a single consistent set of delimiters. Compatibility mode emulates AT&amp;T <i>troff</i> only up to a point. GNU <i>troff</i> accepts leaders and tabs as delimiters, as well as Control+D (EOT or EOF), Control+H (BS or backspace), and Control+L (FF or form feed), all of which, when used as delimiters, cause AT&amp;T <i>troff</i> to behave in ways difficult to predict.</p> <h3>Miscellaneous</h3>
<p>A font not listed in the output device's <i>DESC</i> file's <b>fonts</b> directive is automatically mounted at the next available font position when it is selected. If you mount a font explicitly with the <b>fp</b> request, you should do so on the first unused position, which can be found in the <b>.fp</b> register.</p>
<p>Unparameterized string interpolation does not conceal the arguments to a macro being interpreted. Thus, in a macro definition, the call of another macro with the existing argument list,</p> <pre><b>.</b><i>xx </i><b>\\$@</b>
</pre><p>is more efficiently done with</p><pre><b>\\*[</b><i>xx</i><b>]\\</b>
</pre><p>(that is, with string interpolation). The trailing backslashes prevent the final newline in the macro definition from being interpolated, potentially putting an unwanted blank line on the output. See section “Punning Names” in <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).
</p><p>If a font description file contains pairwise kerning information, glyphs from that font are kerned. Kerning between two glyphs can be inhibited by placing a dummy character <b>\&amp;</b> between them.</p>
<p>GNU <i>troff</i> keeps track of the nesting depth of escape sequence interpolations and other uses of delimiters, as in the <b>tl</b> request and the output comparison operator (that is, input like <b>'foo'bar'</b> as a conditional expression), so the only characters you need to avoid using as delimiters are those that appear in the arguments you input, not any that result from interpolation. Typically, <b>'</b> works fine. Use visible characters as delimiters in GNU <i>troff</i>, not US-ASCII controls like BEL (Control+G). The implementation of <b>\$@</b> ensures that the double quotes surrounding an argument appear at an interpolation depth different from that of the arguments themselves. Similarly, in bracket-form escape sequences like <b>\f[ZCMI],</b> a right bracket <b>]</b> does not end the sequence unless it occurs at the same interpolation depth as the opening <b>[</b>. In compatibility mode, no attention is paid to the interpolation depth.</p>
<p>In GNU <i>troff</i>, the <b>tr</b> request can map characters to the unbreakable space escape sequence <b>\~</b> as a special case (<b>tr</b> normally operates only on <i>characters</i>). This feature replaces the odd-parity <b>tr</b> mapping trick used in AT&amp;T <i>troff</i> documents, where a character, often <b>~</b>, was “sacrificed” by mapping it to “nothing”, drafting it into use as an unadjustable, unbreakable space. (This feature was gratuitous even in early AT&amp;T <i>troff,</i> which supported the <b>\</b><i>space</i> escape sequence by 1976.) Often, it makes more sense to use GNU <i>troff</i>'s <b>\~</b> escape sequence instead, which has been adopted by every other active <i>troff</i> implementation except that of Illumos, as well as by the non<i>-troff</i> <i>mandoc</i>. Translation of a character to <b>\~</b> is generally unnecessary, but might be employed to obtain an unbreakable space when the escape character will subsequently be disabled.</p>
<p>GNU <i>troff</i> permits tabs and spaces after the first dot on a control line that ends a macro definition.</p> <h2>Formatter output</h2>
<p>The page description language output by GNU <i>troff</i> is modeled after that used by AT&amp;T <i>troff</i> once the latter adopted a device-independent approach in the early 1980s. Only the differences are documented here. For a fuller discussion, see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5). <br/>
</p>
<p>Glyph and font names can be of arbitrary length; postprocessors should not assume that they are at most two characters. A glyph to be formatted is always drawn from the current font; in contrast to AT&amp;T device-independent <i>troff</i>, drivers need not search special fonts to find a glyph.</p> <h3>Units</h3>
<p>The argument to the <b>s</b> command is in scaled points (units of points/<i>n</i>, where <i>n</i> is the argument to the <b>sizescale</b> command in the <i>DESC</i> file). The argument to the “<b>x H</b>” command is also in scaled points.</p> <h3>Simple commands</h3>
<p>If the <b>tcommand</b> directive is present in the output device's <i>DESC</i> file, GNU <i>troff</i> employs the following two commands.</p>
<dl> 
<dt><b>t </b><i>xyz</i>...</dt> 
<dd>Typeset word <i>xyz</i>; that is, set a sequence of ordinary glyphs named <i>x</i>, <i>y</i>, <i>z</i>, ..., terminated by a space or newline; an optional second integer argument is ignored (this allows the formatter to generate an even number of arguments). Each glyph is set at the current drawing position, and the position is then advanced horizontally by the glyph's width. A glyph's width is read from its metrics in the font description file, scaled to the current type size, and rounded to a multiple of the horizontal motion quantum. Use the <b>C</b> command to emplace glyphs of special characters.</dd> 
<dt><b>u </b><i>n xyz</i><b></b>...</dt> 
<dd>Typeset word <i>xyz</i> with track kerning. As <b>t</b>, but after placing each glyph, the drawing position is further advanced horizontally by <i>n</i> basic units.</dd>
</dl>
<p>New commands implement color support.</p>
<dl> 
<dt><b>mc </b><i>cyan magenta yellow</i></dt> 
 
<dt><b>md</b></dt> 
 
<dt><b>mg </b><i>gray</i></dt> 
 
<dt><b>mk </b><i>cyan magenta yellow black</i></dt> 
 
<dt><b>mr </b><i>red green blue</i></dt> 
<dd>Set the components of the stroke color with respect to various color spaces. <b>md</b> resets the stroke color to the default value. The arguments are integers in the range 0 to 65535.</dd>
</dl>
<p>A new device control subcommand is available.</p>
<dl> 
<dt><b>x u </b><i>n</i></dt> 
<dd>If <i>n</i> is 1, start underlining of spaces. If <i>n</i> is 0, stop underlining of spaces. This facility is needed for the <b>cu</b> request in <i>nroff</i> mode and is ignored otherwise.</dd>
</dl> <h3>Extended drawing commands</h3>
<p>GNU <i>pic</i> does not produce <i>troff</i> escape sequences employing these extensions if its <b>-n</b> option is given.</p>
<dl> 
<dt><b>Df </b><i>n</i></dt> 
<dd>Set the shade of gray used to fill geometric objects to <i>n</i>, which must be an integer. 0 corresponds to white and 1000 to black. A grayscale ramp spans the two. A value outside this range uses the stroke color as the fill color. The fill color is opaque. Normally the default is black, but some drivers may provide a way of changing this. <b>Df</b> is obsolete since 2002, superseded by <b>DFg</b> below.</dd>
<dd>The corresponding <b>\D'f'</b> escape sequence should not be used: its argument is rounded to an integer multiple of the horizontal motion quantum, which can limit the precision of <i>n</i>.</dd></dl>
<dl> 
<dt><b>DC </b><i>d</i></dt> 
<dd>Draw a filled circle of diameter <i>d</i> with its leftmost point at the drawing position.</dd> 
<dt><b>DE </b><i>h v</i></dt> 
<dd>Draw a filled ellipse, of horizontal axis <i>h</i> and vertical axis <i>v</i>, with its leftmost point at the drawing position.</dd> 
<dt><b>Dp </b></dt> 
<dd> <math> <mrow><msub><mi fontstyle="italic">dx</mi><mn>1</mn></msub><msub><mi fontstyle="italic">dy</mi><mn>1</mn></msub><mi fontstyle="italic">ldots</mi><msub><mi fontstyle="italic">dx</mi><mi>n</mi></msub><msub><mi fontstyle="italic">dy</mi><mi>n</mi></msub></mrow> </math> &quot; Draw a polygon with, for <math> <mrow><mi>i</mi><mo>=</mo><mn>1</mn><mo>,</mo><mi fontstyle="italic">ldots</mi><mo>,</mo><mi>n</mi><mo>+</mo><mn>1</mn></mrow> </math> , its <i>i</i>th vertex at the drawing position <math> <mrow><mo>+</mo><munderover><mo>∑</mo><mrow><mi>j</mi><mo>=</mo><mn>1</mn></mrow><mrow><mi>i</mi><mo>−</mo><mn>1</mn></mrow></munderover><mo>(</mo><msub><mi fontstyle="italic">dx</mi><mi>j</mi></msub><mo>,</mo><msub><mi fontstyle="italic">dy</mi><mi>j</mi></msub><mo>)</mo></mrow> </math> . <i>groff</i> output drivers automatically close polygons, drawing a line from <math> <mrow><mo>(</mo><msub><mi fontstyle="italic">dx</mi><mi>n</mi></msub><mo>,</mo><msub><mi fontstyle="italic">dy</mi><mi>n</mi></msub><mo>)</mo></mrow> </math> back to <math> <mrow><mo>(</mo><msub><mi fontstyle="italic">dx</mi><mn>1</mn></msub><mo>,</mo><msub><mi fontstyle="italic">dy</mi><mn>1</mn></msub><mo>)</mo></mrow> </math> . The drawing position is left at the last <i>specified</i> vertex, but this may change in a future version of GNU <i>troff</i>. Heirloom Doctools <i>troff</i>, like DWB <i>troff</i>, by default does not close the polygon. In its <i>groff</i> compatibility mode, Heirloom closes the polygon but leaves the drawing position <i>unchanged</i>—that is, at the polygon's <i>initial</i> drawing position.</dd> 
<dt><b>DP </b></dt> 
<dd> <math> <mrow><msub><mi fontstyle="italic">dx</mi><mn>1</mn></msub><msub><mi fontstyle="italic">dy</mi><mn>1</mn></msub><mi fontstyle="italic">ldots</mi><msub><mi fontstyle="italic">dx</mi><mi>n</mi></msub><msub><mi fontstyle="italic">dy</mi><mi>n</mi></msub></mrow> </math> &quot; As <b>Dp</b>, but draw a filled rather than a stroked polygon.</dd> 
<dt><b>Dt </b><i>n</i></dt> 
<dd>Set the line thickness to <i>n</i> basic units. AT&amp;T <i>troff</i> output drivers use a thickness proportional to the type size; this is the GNU <i>troff</i> default. A negative <i>n</i> requests this explicitly. An <i>n</i> of zero selects the smallest available line thickness.</dd>
</dl>
<p>A difficulty arises in how the drawing position should be changed after the execution of these commands. This has little importance to most users, since the output of GNU <i>grn</i> and <i>pic</i> does not depend on it. Given a drawing command of the form <b>D</b><i>z</i> <math> <mrow><msub><mi>x</mi><mn>1</mn></msub><msub><mi>y</mi><mn>1</mn></msub><mi fontstyle="italic">ldots</mi><msub><mi>x</mi><mi>n</mi></msub><msub><mi>y</mi><mi>n</mi></msub></mrow> </math> , where <i>z</i> is not <b>c</b> or <b>e</b>, AT&amp;T <i>troff</i> treats each <math> <mrow><msub><mi>x</mi><mi>i</mi></msub></mrow> </math> as a horizontal motion, each <math> <mrow><msub><mi>y</mi><mi>i</mi></msub></mrow> </math> as a vertical one, and therefore assumes that the width of the drawn object is <math> <mrow><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>x</mi><mi>i</mi></msub></mrow> </math> , and its height is <math> <mrow><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>y</mi><mi>i</mi></msub></mrow> </math> . (Verify its assumption about height by examining the <b>st</b> and <b>sb</b> registers after using such a drawing command in a <b>\w</b> escape sequence). Thus after executing a <b>D</b> command of the form <b>D</b><i>z</i> <math> <mrow><msub><mi>x</mi><mn>1</mn></msub><msub><mi>y</mi><mn>1</mn></msub><mi fontstyle="italic">ldots</mi><msub><mi>x</mi><mi>n</mi></msub><msub><mi>y</mi><mi>n</mi></msub></mrow> </math> , the drawing position increases by <math> <mrow><mo>(</mo><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>x</mi><mi>i</mi></msub><mo>,</mo><munderover><mo>∑</mo><mrow><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mi>n</mi></munderover><msub><mi>y</mi><mi>i</mi></msub><mo>)</mo></mrow> </math> . For the sake of compatibility, GNU <i>troff</i> follows this rule, even though it frustrates extensions to the <b>D</b> command that set drawing parameters rather than rendering objects, producing ugly results in the case of <b>Dt</b> and <b>Df</b>, or otherwise don't parameterize objects as a series of vertices, as with GNU <i>troff</i>'s filled ellipse, <b>DE</b>. In a future release, GNU <i>troff</i> and its output drivers may abandon the application of this assumption to drawing commands not explicitly specified in the AT&amp;T “Troff User's Manual”. You can ensure predictable output by enclosing drawing commands in the zero-motion escape sequence <b>\Z</b>.</p>
<p>GNU <i>troff</i> implements fill color selection with another set of extensions.</p>
<dl> 
<dt><b>DFc </b><i>cyan magenta yellow</i></dt> 
 
<dt><b>DFd</b></dt> 
 
<dt><b>DFg </b><i>gray</i></dt> 
 
<dt><b>DFk </b><i>cyan magenta yellow black</i></dt> 
 
<dt><b>DFr </b><i>red green blue</i></dt> 
<dd>Set the components of the fill color as described under the <b>\M</b> escape sequence above. <b>DFd</b> restores the device's default fill color. The drawing position is not updated, in contrast to <b>Df</b>.</dd>
</dl> <h3>Device control syntax extension</h3>
<p>GNU <i>troff</i> introduces a line continuation convention, permitting the argument to the <b>x X</b> command to contain newlines. A newline in the input is transformed to the sequence “<i>newline</i><b>+</b>”. When interpreting an <b>x X</b> command, a postprocessor should therefore be prepared for a plus sign after a newline; if it occurs, preserve the newline, discard the plus sign, and continue to collect the input into the argument of the <b>x X</b> command. A newline <i>not</i> followed by a plus sign terminates the <b>x X</b> command. An application of this feature is the embedding of PostScript or PDF language command streams into <i>troff</i> output.</p>
<p>GNU <i>troff</i> guarantees that the first three output commands it emits are as follows.</p>
 <pre>x T <i>device</i>
x res <i>n h v</i>
x init
</pre><h2>Debugging</h2>
<p>In addition to AT&amp;T <i>troff</i>'s debugging features, GNU <i>troff</i> emits more error diagnostics when syntactical or semantic nonsense is encountered and supports several warning categories; the output of these can be selected with “<b>warn</b>”. Also see the <b>-E</b>, <b>-w</b>, and <b>-W</b> options of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</p>
<p>A trace of the formatter's input processing stack can be emitted when errors or warnings occur by means of GNU <i>troff</i> <b>-b</b> option, or produced on demand with the <b>backtrace</b> request. <br/>
</p>
<p><i>groff</i> also adds more flexible diagnostic output requests (<b>tmc</b> and <b>tm1</b>). Examine the state of the formatter with requests that write lists of defined colors (<b>pcolor</b>), composite character mappings (<b>pcomposite</b>), environments (<b>pev</b>), font translations (<b>pftr</b>), automatic hyphenation codes (<b>pchar</b>) and exceptions (<b>phw</b>), registers (<b>pnr</b>), open streams (<b>pstream</b>), and page location traps (<b>pwh</b>). Requests can also disclose to the standard error stream the internal properties and representations of characters and classes (<b>pchar</b>), macros (and strings and diversions) (<b>pm</b>), and the list of output nodes corresponding to the pending input line (<b>pline</b>).</p> <h2>Compatibility mode</h2>
<p>Some syntactical and behavioral differences between AT&amp;T and GNU <i>troff</i>s are thought too important to neglect; GNU <i>troff</i> therefore makes available a <i>compatibility mode</i> in an effort to keep documents prepared for AT&amp;T <i>troff</i> rendering well.</p>
<p>Identifiers of arbitrary length may be GNU <i>troff</i>'s most obvious innovation. AT&amp;T <i>troff</i> interprets “<b>.dsabcd</b>” as defining a string “<b>ab</b>” with contents “<b>cd</b>”. Normally, GNU <i>troff</i> interprets this input as calling a macro named “<b>dsabcd</b>”. AT&amp;T <i>troff</i> also interprets <b>\*[</b> and <b>\n[</b> as interpolating a string or register, respectively, named “<b>[</b>”. GNU <i>troff</i>, however, normally interprets “<b>[</b>” as bracketing a long name (with “<b>]</b>” at the distal end). In compatibility mode, GNU <i>troff</i> interprets names in the traditional way, they thus can be two characters long at most. See the <b>-C</b> option in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) and, above, the <b>.C</b> and <b>.cp</b> registers, and <b>cp</b> and “<b>do</b>” requests, for more on compatibility mode. <br/>
</p>
<p>The register <b>\n[.cp]</b> is specialized and may require a statement of rationale. When writing macro packages or documents that use GNU <i>troff</i> features and which may be mixed with other packages or documents that do not—common scenarios include serial processing of man pages or use of the “<b>so</b>” or <b>mso</b> requests—you may desire correct operation regardless of compatibility mode enablement in the surrounding context. It may occur to you to save the existing value of <b>\n(.C</b> into a register, say, <b>_C</b>, at the beginning of your file, turn compatibility mode off with “<b>.cp 0</b>”, then restore it from that register at the end with “<b>.cp \n(_C</b>”. At the same time, a modular design of a document or macro package may lead you to multiple layers of inclusion. You cannot use the same register name everywhere lest you “clobber” the value from a preceding or enclosing context. The two-character register name space of AT&amp;T <i>troff</i> is confining, but employing GNU <i>troff</i>'s more capacious one, as with “<b>.nr _my_saved_C \n(.C</b>” does not work in compatibility mode; the register name is too long. Employing the “<b>do</b>” request is no help: “<b>.do nr _my_saved_C \n(.C</b>” always saves zero to the register, because “<b>do</b>” turns compatibility mode <i>off</i> while it interprets its argument list.</p>
<p>GNU <i>troff</i> normally tracks the interpolation depth of escape sequence parameters and other delimited structures, but not in compatibility mode. See section “Miscellaneous” above.</p>
<p>The escape sequences <b>\f</b>, <b>\H</b>, <b>\m</b>, <b>\M</b>, <b>\R</b>, <b>\s</b>, and <b>\S</b> are transparent to control character recognition at the beginning of an input line, or after the conditional expression of an “<b>if</b>” or <b>ie</b> request, only in compatibility mode. That is, upon interpreting them, GNU <i>troff</i> normally no longer recognizes a control character on the input line; but in compatibility mode, it does, just like AT&amp;T <i>troff.</i></p>
<p>Normally, the syntax form <b>\s</b><i>n</i> accepts only a single character (a digit) for <i>n</i>, consistently with other forms that originated in AT&amp;T <i>troff</i>, like <b>\*</b>, <b>\$</b>, <b>\f</b>, <b>\g</b>, <b>\k</b>, <b>\n</b>, and <b>\z</b>. In compatibility mode only, a non-zero <i>n</i> must be in the range 4–39. Legacy documents relying upon this quirk of parsing should migrate to another <b>\s</b> form. [Background: The Graphic Systems C/A/T phototypesetter (the original device target for AT&amp;T <i>troff</i>) supported only a few discrete type sizes in the range 6–36 points, so Ossanna contrived a special case in the parser to do what the user must have meant. Kernighan warned of this in the 1992 revision of CSTR #54 (§2.3), and more recently, McIlroy referred to it as a “living fossil”.]</p> <h2>Other differences</h2>
<p>GNU <i>troff</i> does not emit output if it has nothing to format. For example, it treats an input document consisting solely of <b>nr</b> and <b>tm</b> requests as empty, and produces nothing on its standard output stream. AT&amp;T <i>troff</i> does, creating a blank page.</p>
<p>Use of C0 control characters in identifiers is not portable; Solaris, Plan 9, and Heirloom Doctools <i>troff</i>s accept Control+B, Control+C, Control+E, Control+F, and Control+G (only); DWB 3.3 <i>troff</i> does not. GNU <i>troff</i> rejects C0 controls in identifiers with an error diagnostic.</p>
<p>Formatters that don't implement GNU <i>troff</i> extension request names tend to ignore them, and if they don't support a GNU <i>troff</i> extension escape sequence, they are liable to format its function selector character as text. For example, the adjustable, non-breaking space escape sequence <b>\~</b> is also supported by Heirloom Doctools <i>troff</i> 050915 (September 2005), <i>mandoc</i> 1.9.5 (2009-09-21), <i>neatroff</i> (commit 1c6ab0f6e, 2016-09-13), and Plan 9 from User Space <i>troff</i> (commit 93f8143600, 2022-08-12), but not by Solaris or Documenter's Workbench <i>troff</i>s, which both render it as “<b>~</b>”. The <b>\A</b> escape sequence (see subsection “Escape sequences” above) may be helpful in avoiding their use.</p>
<p>AT&amp;T <i>troff</i> discards trailing spaces from input lines, like GNU <i>troff</i>, but when it does so, AT&amp;T <i>troff</i> also cancels end-of-sentence detection. Use of the dummy character escape sequence <b>\&amp;</b> is more portable.</p>
<p>When adjusting output lines to both margins, AT&amp;T <i>troff</i> at first adjusts spaces starting from the right; GNU <i>troff</i> begins from the left. Both implementations adjust spaces from opposite ends on alternating output lines in this adjustment mode to prevent “rivers” in the text. <br/>
</p>
<p>GNU <i>troff</i> does not always hyphenate words as AT&amp;T <i>troff</i> does. The AT&amp;T implementation uses a set of hard-coded rules specific to U.S. English, while GNU <i>troff</i> uses language-specific hyphenation pattern files derived from TeX. Some versions of <i>troff</i> reserved meager storage for hyphenation exception words (arguments to the <b>hw</b> request); GNU <i>troff</i> has no such restriction. When the <b>hy</b> request is invoked without an argument, GNU <i>troff</i> sets the automatic hyphenation mode to the value of the <b>.hydefault</b> register; the AT&amp;T implementation sets it to “<b>1</b>”, which is not suitable in GNU <i>troff</i> for some languages, including English.</p>
<p>Unlike GNU <i>troff</i>, AT&amp;T <i>troff</i> does not recognize an occurrence of <b>\%</b> at the beginning of a word as suppressing its hyphenation; instead, it (uselessly) marks the start of the word as a potential hyphenation point, permitting output lines to end with hyphens that are not interior to a word.</p>
<p>GNU <i>troff</i> handles the dummy character <b>\&amp;</b> differently from AT&amp;T <i>troff</i> when it is followed by the hyphenation control escape sequence <b>\%</b> at the beginning of a word. GNU <i>troff</i> does not regard the dummy character as “starting” the word; AT&amp;T <i>troff</i> does. Further, Heirloom Doctools <i>troff</i> does not honor an explicit hyphenation point marked with <b>\%</b> after a word-initial one.</p>
<p>GNU <i>troff</i> interprets request arguments representing file names and system commands in the same way it does the <i>contents</i> argument to the <b>ds</b> and “<b>as</b>” requests: it removes a leading neutral double quote ‘<b>&quot;</b>’ from the argument to the <b>cf</b>, <b>nx</b>, <b>pi</b>, “<b>so</b>”, and <b>sy</b> requests, and the second argument (if present) to the <b>lf</b> request, permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode. This difference permits the formatter to handle files with spaces in their names, but requires more care with trailing comments, and doubling of an initial neutral double quote “<b>&quot;</b>” if the file name has one.</p>
<p>The existence of the <b>.T</b> string is a common feature of device-independent <i>troff</i>s—DWB 3.3, Solaris, Heirloom Doctools, and Plan 9 <i>troff</i> all support it—but valid values are specific to each implementation.</p>
<p>The (read-only) register <b>.T</b> interpolates 1 if GNU <i>troff</i> is run with the <b>-T</b> option, and 0 otherwise. In contrast, AT&amp;T <i>troff</i> interpolated 1 only if <i>nroff</i> was the formatter and was run with <b>-T</b>.</p>
<p>AT&amp;T <i>troff</i> ignored attempts to remove read-only registers; GNU <i>troff</i> honors such requests.</p>
<p>The <b>lf</b> request sets the number of the <i>current</i> input line in AT&amp;T <i>troff</i>, and the <i>next</i> in GNU <i>troff</i>. <br/>
</p>
<p>AT&amp;T <i>troff</i> had only environments named “<b>0</b>”, “<b>1</b>”, and “<b>2</b>”. In GNU <i>troff</i>, any number of environments may exist, using any valid identifiers for their names.</p>
<p>As noted above in “Fractional type sizes and new scaling units”, AT&amp;T <i>troff</i>'s <b>ps</b> request ignores scaling units and thus “<b>.ps 10u</b>” sets the type size to 10 points, whereas in GNU <i>troff</i> it sets the type size to 10 <i>scaled</i> points, possibly a much smaller measurement. AT&amp;T's behavior also means that “<b>.ps 10p</b>” and “<b>.ps 10z</b>” are portable.</p>
<p>The <b>ab</b> request differs from AT&amp;T <i>troff</i>: GNU <i>troff</i> writes no message to the standard error stream if no arguments are given, and it exits with a failure status instead of a successful one.</p>
<p>The <b>bp</b> request differs from AT&amp;T <i>troff</i>: GNU <i>troff</i> does not accept a scaling unit on the argument, a page number; the former does (uselessly).</p>
<p>In AT&amp;T <i>troff</i> the <b>pm</b> request reports macro, string, and diversion sizes in units of 128-byte blocks, and an argument reduces the report to a sum of the above in the same units. GNU <i>troff</i> reports their lengths in characters or nodes if given no arguments, and otherwise dumps the JSON-encoded name, contents, and other properties of each named argument.</p>
<p>AT&amp;T <i>troff</i> ignores the <b>ss</b> request if the output is a terminal device; GNU <i>troff</i> rounds down the values of minimum inter-word and additional inter-sentence space each to the nearest multiple of 12.</p>
<p>GNU <i>troff</i> distinguishes characters from glyphs. Characters can be ordinary, special, or indexed, and populate strings and macros. Characters <i>per se</i> have not (yet) been formatted. Glyphs represent graphemes (supplied by the output device) and populate diversions. Formatting converts characters into (sequences of) glyphs. GNU <i>troff</i> stores properties of the environment that affect how a glyph is rendered with the glyph node's data. Thus, subsequent formatting operations do not affect it, including <b>bd</b>, <b>cs</b>, <b>tkf</b>, <b>tr</b>, and <b>fp</b> requests. Normally, a macro or string contains only a list of characters and a diversion contains only a list of nodes. However, applying the <b>asciify</b> or <b>unformat</b> requests to a diversion converts some of its nodes back into characters. Where the formatter cannot recover the character representation of a node, it stores a null character in the character list corresponding to a single node in the node list. Consequently, a glyph node does not behave as a character does in macro interpolation: it does not inherit special properties that the character from which it was constructed might have had.</p>
<p>One way to format a backslash in most documents is with the <b>\e</b> escape sequence; this formats the glyph of the current escape character, regardless of whether it is used in a diversion; it also works in both GNU <i>troff</i> and AT&amp;T <i>troff</i>. (Naturally, if you've changed the escape character, you need to prefix the “<b>e</b>” with whatever it is—and you'll likely get something other than a backslash in the output.)</p>
<p>The other correct way, appropriate in contexts independent of the backslash's common use as a <i>roff</i> escape character—perhaps in discussion of character sets or other programming languages—is the special character escape sequence <b>\(rs</b> or <b>\[rs]</b>, for “reverse solidus”, from its name in the ECMA-6 and ISO 10646 standards. [AT&amp;T <i>troff 's</i> font description files did not define the <b>rs</b> special character, but those of its descendant Heirloom Doctools <i>troff</i> do, as of its 060716 release (July 2006).]</p>
<p>To store an escape sequence in a diversion that is interpreted when the diversion is interpolated, either use the traditional <b>\!</b> transparent output facility, or, if this is unsuitable, the new <b>\?</b> escape sequence. See subsection “Escape sequences” above and sections “Diversions” and “GNU troff Internals” in <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual.</p>
<p>Like AT&amp;T <i>troff,</i> GNU <i>troff</i> maintains a buffer of device-independent output commands, populating the buffer as formatted output accumulates. GNU <i>troff</i> always flushes this buffer when processing a break; AT&amp;T <i>troff</i> does so according to no obvious schedule (perhaps, if the buffer is of fixed size, the formatter performs the flush when the buffer runs out of room).</p>
<p>In the somewhat pathological case where a diversion exists containing a partially collected line and a partially collected line at the top-level diversion has never existed, AT&amp;T <i>troff</i> outputs a partially collected but otherwise empty line (as if “<b>\c</b>” were in the top-level diversion) at the end of input; GNU <i>troff</i> does not.</p> <h3>Formatter output incompatibilities</h3>
<p>Its extensions notwithstanding, GNU <i>troff</i>'s page description language has some incompatibilities with that of AT&amp;T <i>troff</i>, but better compatibility is sought; problem reports and patches are welcome. The following incompatibilities are known.</p>
<dl> 
<dt>•</dt> 
<dd>The drawing position after rendering polygons is inconsistent with AT&amp;T <i>troff</i> practice. Other implementations have diverged on this point as well.</dd> 
<dt>•</dt> 
<dd>The output cannot be easily rescaled to other devices as AT&amp;T <i>troff</i>'s could.</dd>
</dl> <h2>Authors</h2>
<p>This document was written by <a href="mailto:jjc@jclark.com">James Clark</a>, <a href="mailto:wl@gnu.org">Werner Lemberg</a>, <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>, and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>.</p> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”. <br/>
</p>
<p>“Troff User's Manual” by Joseph F. Ossanna, 1976 (revised by Brian W. Kernighan, 1992), AT&amp;T Bell Laboratories Computing Science Technical Report No. 54, widely called simply “CSTR #54”, documents the language, device and font description file formats, and page description language referred to collectively in <i>groff</i> documentation as AT&amp;T <i>troff</i>.</p>
<p>“A Typesetter-independent TROFF” by Brian W. Kernighan, 1982, AT&amp;T Bell Laboratories Computing Science Technical Report No. 97, provides additional insights into the device and font description file formats and page description language.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7), <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7)</p>
