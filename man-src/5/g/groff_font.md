---
title: "groff_font(5)"
name: "groff_font"
section: "5"
letter: "g"
url: "/docs/linux/man/5-groff_font/"
description: "groff_font – GNU roff device and font description files"
---

<p>groff_font - GNU <i>roff</i> device and font description files</p> <h2>Description</h2>
<p>The <i>groff</i> font and output device description formats are slight extensions of those used by AT&amp;T device-independent <i>troff</i>. In distinction to the AT&amp;T implementation, <i>groff</i> lacks a binary format; all files are text files. (Plan 9 <i>troff</i> has also abandoned the binary format.) The device and font description files for a device <i>name</i> are stored in a <i>dev</i>name directory. The device description file is called <i>DESC</i>, and, for each font supported by the device, a font description file is called <i>f,</i> where <i>f</i> is usually an abbreviation of a font's name and/or style. For example, the <b>ps</b> (PostScript) device has <i>groff</i> font description files for Times roman (<b>TR</b>) and Zapf Chancery Medium italic (<b>ZCMI</b>), among many others, while the <b>utf8</b> device (for terminals) has font descriptions for the roman, italic, bold, and bold-italic styles (<b>R</b>, <b>I</b>, <b>B</b>, and <b>BI</b>, respectively).</p>
<p>Device and font description files are read by the formatter, <i>troff</i>, and by output drivers. The programs typically delegate these files' processing to an internal library, <i>libgroff</i>, ensuring their consistent interpretation.</p> <h2><i>DESC</i> file format</h2>
<p>The <i>DESC</i> file contains a series of directives; each begins a line. Their order is not important, with two exceptions: (1) the <b>res</b> directive must precede any <b>papersize</b> directive; and (2) the <b>charset</b> directive must come last (if at all). If a directive name is repeated, later entries in the file override previous ones (except that the paper dimensions are computed based on the <b>res</b> directive last seen when <b>papersize</b> is encountered). Spaces and/or tabs separate words and are ignored at line boundaries. Comments start with the “<b>#</b>” character and extend to the end of a line. Empty lines are ignored.</p>
<dl> 
<dt><b>family </b><i>fam</i></dt> 
<dd>The default font family is <i>fam</i>.</dd> 
<dt><b>fonts </b><i>n F1</i><b> </b>... <i>Fn</i></dt> 
<dd>Fonts <i>F1</i>, ..., <i>Fn</i> are mounted at font positions <i>m</i>+1, ..., <i>m</i>+<i>n</i> where <i>m</i> is the number of <b>styles</b> (see below). This directive may extend over more than one line. A font name of <b>0</b> causes no font to be mounted at the corresponding position.</dd> 
<dt><b>hor </b><i>n</i></dt> 
<dd>The horizontal motion quantum is <i>n</i> basic units. Horizontal measurements round to multiples of <i>n.</i></dd> 
<dt><b>image_generator </b><i>program</i></dt> 
<dd>Use <i>program</i> to generate PNG images from PostScript input. Under GNU/Linux, this is usually <i><a href="/docs/linux/man/1-gs/">gs</a></i>(1), but under other systems (notably Cygwin) it might be set to another name. The <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1) driver uses this directive.</dd> 
<dt><b>paperlength </b><i>n</i></dt> 
<dd>The vertical dimension of the output medium is <i>n</i> basic units (deprecated: use <b>papersize</b> instead).</dd> 
<dt><b>papersize </b><i>format-or-dimension-pair-or-file-name</i> ...</dt> 
<dd>The dimensions of the output medium are as according to the argument, which is either a standard paper format, a pair of dimensions, or the name of a plain text file containing either of the foregoing. Recognized paper formats are the ISO and DIN formats <b>A0</b>–<b>A7</b>, <b>B0</b>–<b>B7</b>, <b>C0</b>–<b>C7</b>, and <b>D0</b>–<b>D7</b>; the U.S. formats <b>letter</b>, <b>legal</b>, <b>tabloid</b>, <b>ledger</b>, <b>statement</b>, and <b>executive</b>; and the envelope formats <b>com10</b>, <b>monarch</b>, and <b>DL</b>. Matching is performed without regard for lettercase.</dd>
<dd>Alternatively, the argument can be a custom paper format <i>length</i><b>,</b><i>width</i> (with no spaces before or after the comma). Both <i>length</i> and <i>width</i> must have a unit appended; valid units are “<b>i</b>” for inches, “<b>c</b>” for centimeters, “<b>p</b>” for points, and “<b>P</b>” for picas. Example: “<b>12c,235p</b>”. An argument that starts with a digit is always treated as a custom paper format.</dd> 
 
<dd>Finally, the argument can be a file name (e.g., <i>/etc/papersize</i>); if the file can be opened, the first line is read and a match attempted against each other form. No comment syntax is supported.</dd> 
 
<dd>More than one argument can be specified; each is scanned in turn and the first valid paper specification used.</dd></dl>
<dl> 
<dt><b>paperwidth </b><i>n</i></dt> 
<dd>The horizontal dimension of the output medium is <i>n</i> basic units (deprecated: use <b>papersize</b> instead).</dd> 
<dt><b>pass_filenames</b></dt> 
<dd>Direct <i>troff</i> to emit the name of the source file being processed. This is achieved with the intermediate output command “<b>x F</b>”, which <i>grohtml</i> interprets.</dd> 
<dt><b>postpro </b><i>program</i></dt> 
<dd>Use <i>program</i> as the postprocessor.</dd> 
<dt><b>prepro </b><i>program</i></dt> 
<dd>Use <i>program</i> as a preprocessor. The <b>html</b> and <b>xhtml</b> output devices use this directive.</dd> 
<dt><b>print </b><i>program</i></dt> 
<dd>Use <i>program</i> as the print spooler. If omitted, <i>groff</i>'s <b>-l</b> and <b>-L</b> options are ignored.</dd> 
<dt><b>res </b><i>n</i></dt> 
<dd>The device resolution is <i>n</i> basic units per inch.</dd> 
<dt><b>sizes </b><i>s1 </i>... <i>sn </i><b>0</b></dt> 
<dd>The device has fonts at <i>s1</i>, ..., <i>sn</i> scaled points (see below). The list of sizes must be terminated by a <b>0</b>. Each <i>si</i> can also be a range of sizes <i>m</i>–<i>n</i>. The list can extend over more than one line.</dd> 
<dt><b>sizescale </b><i>n</i></dt> 
<dd>A typographical point is subdivided into <i>n</i> scaled points. The default is <b>1</b>.</dd> 
<dt><b>styles </b><i>S1 </i>... <i>Sm</i></dt> 
<dd>The first <i>m</i> font mounting positions are associated with styles <i>S1</i>, ..., <i>Sm</i>.</dd> 
<dt><b>tcommand</b></dt> 
<dd>The postprocessor can handle the <b>t</b> and <b>u</b> intermediate output commands.</dd> 
<dt><b>unicode</b></dt> 
<dd>The output device supports the complete Unicode repertoire. This directive is useful only for devices which produce character entities instead of glyphs.</dd>
<dd>If <b>unicode</b> is present, no <b>charset</b> section is required in the font description files since the Unicode handling built into <i>groff</i> is used. However, if there are entries in a font description file's <b>charset</b> section, they either override the default mappings for those particular characters or add new mappings (normally for composite characters).</dd> 
 
<dd>The <b>utf8</b>, <b>html</b>, and <b>xhtml</b> output devices use this directive.</dd></dl>
<dl> 
<dt><b>unitwidth </b><i>n</i></dt> 
<dd>Arbitrary basis with respect to which font metrics are proportionally scaled when rendering glyphs at a type size of one point.</dd> 
<dt><b>unscaled_charwidths</b></dt> 
<dd>Make the font handling module always return unscaled glyph widths. The <i>grohtml</i> driver uses this directive.</dd> 
<dt><b>use_charnames_in_special</b></dt> 
<dd><i>troff</i> should encode special characters in arguments to device extension commands. The <i>grohtml</i> driver uses this directive.</dd> 
<dt><b>vert </b><i>n</i></dt> 
<dd>The vertical motion quantum is <i>n</i> basic units. Vertical measurements round to multiples of <i>n.</i></dd> 
<dt><b>charset</b></dt> 
<dd>This directive and the rest of the file are ignored. It is recognized for compatibility with other <i>troff</i> implementations. In GNU <i>troff</i>, character set repertoire is described on a per-font basis.</dd>
</dl>
<p><i>troff</i> recognizes but ignores the directives <b>spare1</b>, <b>spare2</b>, and <b>biggestfont</b>.</p>
<p>The <b>res</b>, <b>unitwidth</b>, <b>fonts</b>, and <b>sizes</b> lines are mandatory. Directives not listed above are ignored by <i>troff</i> but may be used by postprocessors to obtain further information about the device.</p> <h2>Font description file format</h2>
<p>On typesetting output devices, each font is typically available at multiple sizes. While paper measurements in the device description file are in absolute units, measurements applicable to fonts must be proportional to the type size. The font's <i>unit width</i> establishes a numerical basis that permits all of its metrics to be expressed as integers if rendered at one point. When the formatter configures a type size, it scales the metrics linearly relative to that basis. The unit width has no inherent relationship to the device resolution, and the same division procedure applies to all font metrics. Observe that whatever unit might one select for the unit width, the division operation implied by scaling cancels it out, leaving a dimensionless quantity.</p>
<p>For instance, <i>groff</i>'s <b>lbp</b> device uses a <b>unitwidth</b> directive with an argument of 800. Its Times roman font <b>TR</b> has a <b>spacewidth</b> of 833; this is also the width of its comma, period, centered period, and mathematical asterisk, while its “<b>M</b>” has a width of 2,963. Thus, an “<b>M</b>” on the <b>lbp</b> device is 2,963 ÷ 800 times the unit width, or approximately 3.7. At a type size of 10 points, a Times roman “<b>M</b>” is therefore 37 units wide.</p>
<p>A font description file has two sections. The first is a sequence of directives, and is parsed similarly to the <i>DESC</i> file described above. Except for the directive names that begin the second section, their ordering is immaterial. Later directives of the same name override earlier ones, spaces and tabs are handled in the same way, and the same comment syntax is supported. Empty lines are ignored throughout.</p>
<dl> 
<dt><b>name </b><i>F</i></dt> 
<dd>The name of the font is <i>F</i>. “<b>DESC</b>” is an invalid font name. Simple integers are valid, but their use is discouraged. (<i>groff</i> requests and escape sequences interpret non-negative integers as mounting positions instead. Further, a font named “<b>0</b>” cannot be automatically mounted by the <b>fonts</b> directive of a <i>DESC</i> file.)</dd> 
<dt><b>spacewidth </b><i>n</i></dt> 
<dd>The width of an unadjusted inter-word space is <i>n</i>, relative to the device's unit width.</dd>
</dl>
<p>The directives above must appear in the first section; those below are optional.</p>
<dl> 
<dt><b>slant </b><i>n</i></dt> 
<dd>The font's glyphs have a slant of <i>n</i> degrees; a positive <i>n</i> slants in the direction of text flow.</dd> 
<dt><b>ligatures </b><i>lig1 </i>... <i>lign </i>[<b>0</b>]</dt> 
<dd>Glyphs <i>lig1</i>, ..., <i>lign</i> are ligatures; possible ligatures are <b>ff</b>, <b>fi</b>, <b>fl</b>, <b>ffi</b>, and <b>ffl</b>. For compatibility with other <i>troff</i> implementations, the list of ligatures may be terminated with a <b>0</b>. The list of ligatures must not extend over more than one line.</dd> 
<dt><b>special</b></dt> 
<dd>The font is <i>special</i>: when the document attempts to format a glyph that is not present in the formatter's currently selected font, the glyph is sought in any mounted fonts that bear this property. Often, such fonts are <i>unstyled</i>, having no heavy (bold) or slanted (italic or oblique) variants.</dd>
</dl>
<p>Other directives in this section are ignored by GNU <i>troff</i>, but may be used by postprocessors to obtain further information about the font.</p>
<p>The second section contains one to three subsections, which can appear in any order, and any of which starts the second section. Each starts with a directive on a line by itself. A <b>charset</b> subsection is mandatory unless the associated <i>DESC</i> file contains the <b>unicode</b> directive. Another subsection, <b>kernpairs</b>, is optional.</p>
<p>The directive <b>charset</b> starts the character set subsection. (On typesetters, this directive is misnamed since it starts a list of glyphs, not characters.) It precedes a series of glyph descriptions, one per line. Each such glyph description comprises a set of fields separated by spaces or tabs and organized as follows.</p>
<dl> 
 
<dd><i>name metrics type index</i> [<i>entity-name</i>] [<b>--</b> <i>comment</i>]</dd>
</dl>
<p><i>name</i> identifies the glyph: a printable character <i>c</i> corresponds to the <i>troff</i> ordinary character <i>c</i>, and a multi-character sequence not beginning with <b>\</b>, corresponds to the GNU <i>troff</i> special character escape sequence “<b>\[</b><i>name</i><b>]</b>”. A name consisting of three minus signs, “<b>---</b>”, indicates that the glyph is unnamed: such glyphs can be accessed only by the <b>\N</b> escape sequence in <i>troff</i>. A special character named “<b>---</b>” can still be defined using <b>.char</b> and similar requests. The <i>name</i> “<b>\-</b>” defines the minus sign glyph. Finally, <i>name</i> can be the horizontal motion escape sequences, <b>\|</b> and <b>\^</b> (“thin” and “hair” spaces, respectively), in which case only the width metric described below is applied; a font can thus customize the widths of these spaces. <br/>
</p>
<p>The form of the <i>metrics</i> field is as follows (on one line; it may be broken here for readability).</p>
<dl> 
 
<dd><i>width</i>[<b>,</b>[<i>height</i>[<b>,</b>[<i>depth</i>[<b>,</b>[<i>italic-correction</i>[<b>,</b>[<i>left-italic-correction</i>[<b>,</b>[<i>subscript-correction</i>]]]]]]]]]]</dd>
</dl>
<p>Spaces, tabs, and newlines are prohibited between these <i>subfields,</i> which are expressed as decimal integers. The unit of measure is that established by the <b>unitwidth</b> directive and scaled to the type size. Unspecified subfields default to 0. Since there is no associated binary format, these values are not required to fit into the C language data type <i>char</i> as they are in AT&amp;T device-independent <i>troff</i>.</p>
<p>The <i>width</i> subfield gives the width of the glyph. The <i>height</i> subfield gives the height of the glyph (upward is positive); if a glyph does not extend above the baseline, give it a zero height, not a negative height. The <i>depth</i> subfield gives the depth of the glyph—that is, the distance below the baseline to which the glyph extends (downward is positive); if a glyph does not extend below the baseline, give it a zero depth, not a negative depth. Italic corrections apply when upright and slanted (italic or oblique) styles are typeset adjacently. The <i>italic-correction</i> is the amount of space to add after a slanted glyph to be followed immediately by an upright glyph. The <i>left-italic-correction</i> is the amount of space to add before a slanted glyph to be preceded immediately by an upright glyph. The <i>subscript-correction</i> is the amount of space to add after a slanted glyph to be followed by a subscript; it should be less than the italic correction.</p>
<p>For fonts used with typesetters, the <i>type</i> field gives a featural description of the glyph: it is a bit mask recording whether the glyph is an ascender, descender, both, or neither. When a <b>\w</b> escape sequence is interpolated, these values are bitwise or-ed together for each glyph and stored in the <b>ct</b> register. In font descriptions for terminals, all glyphs might have a type of zero, regardless of their appearance.</p>
<dl> 
<dt>0</dt> 
<dd>means the glyph lies entirely between the baseline and a horizontal line at the “x-height” of the font, as with “a”, “c”, and “x”;</dd> 
<dt>1</dt> 
<dd>means the glyph descends below the baseline, like “p”;</dd> 
<dt>2</dt> 
<dd>means the glyph ascends above the font's x-height, like “A” or “b”); and</dd> 
<dt>3</dt> 
<dd>means the glyph is both an ascender and a descender—this is true of parentheses in some fonts.</dd>
</dl>
<p>The <i>index</i> field is an integer that uniquely identifies a glyph within the font; any integer is accepted as input, (that is, any integer parsable by the C standard library's <i><a href="/docs/linux/man/3-strtol/">strtol</a></i>(3) function) but no practical font employs all possible values. An <i>index</i> is limited to the range of the system's C language data type <i>int</i>. In a <i>troff</i> document, use the indexed character escape sequence <b>\N</b> to specify a glyph by index.</p>
<p>The <i>entity-name</i> field defines an identifier for the glyph that the postprocessor uses to print the <i>troff</i> glyph <i>name</i>. This field is optional; it was introduced so that the <i>grohtml</i> output driver could encode its character set. For example, the glyph <b>\[Po]</b> is represented by “<b>&amp;pound;</b>” in HTML 4.0. For efficiency, these data are now compiled directly into <i>grohtml</i>. <i>grops</i> uses the field to build sub-encoding arrays for PostScript fonts containing more than 256 glyphs.</p>
<p>Anything on the line after the <i>entity-name</i> field or “<b>--</b>” is ignored. When <i>afmtodit</i> generates font description files for <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1) and <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), it writes the UTF-16 code for the character to the comment field.</p>
<p>A line in the <b>charset</b> section can also have the form</p>
<p><i>name </i><b>&quot;</b></p><p>identifying <i>name</i> as another name for the glyph mentioned in the preceding line. Such aliases can be chained.</p><p>A <b>charset-range</b> subsection works like the <b>charset</b> directive except that the glyph descriptions use a <i>name</i> of the form <b>u</b><i>AAAA</i><b>..u</b><i>FFFF</i>, where <i>AAAA</i> and <i>FFFF</i> are hexadecimal digit sequences; the specified metrics then apply identically to all glyphs in the designated range.</p>
<p>The directive <b>kernpairs</b> starts a list of kerning adjustments to be made to adjacent glyph pairs from this font. It contains a sequence of lines formatted as follows.</p>
<p><i>g1 g2 n</i></p><p>The foregoing means that when glyph <i>g1</i> is typeset immediately before <i>g2</i>, the space between them should be increased by <i>n</i>. The unit of measure is that established by the <b>unitwidth</b> directive and scaled to the type size. Most kerning pairs should have a negative value for <i>n</i>.</p><h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/dev</i>name<i>/DESC</i></dt> 
<dd>describes the output device <i>name</i>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/dev</i>name<i>/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <i>name</i>.</dd>
</dl> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”.</p>
<p>“Troff User's Manual” by Joseph F. Ossanna, 1976 (revised by Brian W. Kernighan, 1992), AT&amp;T Bell Laboratories Computing Science Technical Report No. 54, widely called simply “CSTR #54”, documents the language, device and font description file formats, and device-independent page description language referred to collectively in <i>groff</i> documentation as “AT&amp;T <i>troff</i>”.</p>
<p>“A Typesetter-independent TROFF” by Brian W. Kernighan, 1982, AT&amp;T Bell Laboratories Computing Science Technical Report No. 97, provides additional insights into the device and font description file formats and device-independent page description language.</p>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), subsection “Utilities”, lists programs available for describing fonts in a variety of formats such that <i>groff</i> output drivers can use them.</p>
<p><i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) documents the default device and font description file search path.</p>
<p><i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5), <i><a href="/docs/linux/man/1-addftinfo/">addftinfo</a></i>(1)</p>
