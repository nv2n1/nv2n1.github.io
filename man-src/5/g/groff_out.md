---
title: "groff_out(5)"
name: "groff_out"
section: "5"
letter: "g"
url: "/docs/linux/man/5-groff_out/"
description: "groff_out – GNU roff device-independent page description language"
---

<p>groff_out - GNU <i>roff</i> device-independent page description language</p> <h2>Description</h2>
<p>The fundamental operation of the GNU <i>troff</i> formatter, <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), is the translation of the <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) input language into a series of instructions concerned primarily with placing glyphs or geometric objects at specific positions on a rectangular page. In the following discussion, the term <i>command</i> refers to this device-independent output language, never to the language intended for use by document authors. Device-independent output commands comprise several categories: glyph output; font, color, and text size selection; motion of the drawing position; page advancement; drawing of geometric primitives; and device extension commands, a catch-all for other operations. The last includes directives to start and stop output, identify the intended output device, and embed URL hyperlinks in supported output formats.</p> <h3>Background</h3>
<p>As <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) is a wrapper program around GNU <i>troff</i> and automatically calls an output driver, users seldom encounter this format under normal circumstances. <i>groff</i> offers the option <b>-Z</b> to inhibit postprocessing such that GNU <i>troff</i>'s output is sent to the standard output stream just as it is when running GNU <i>troff</i> directly.</p>
<p>The purpose of device-independent output is to facilitate the development of postprocessors by providing a common programming interface for all devices. It is a distinct, and much simpler, language from that of the formatter, <i>troff</i>. The device-independent output can be thought of as a “page description language”.</p>
<p>In the following discussion, the term <i>troff output</i> describes what is output by GNU <i>troff</i>, while <i>page description</i> denotes the language accepted by the parser that interprets this output for the output drivers. This parser handles whitespace more flexibly than AT&amp;T <i>troff</i>'s implementation, recognizes a GNU extension to the language, and supports a legacy compressed encoding of a subset of commands for compatibility; otherwise, the formats are the same. (The parser for device-independent output can be found in the <i>groff</i> sources at <i>src/libs/libdriver/input.cpp</i>.)</p>
<p>When Brian Kernighan designed AT&amp;T <i>troff</i>'s device-independent page description language circa 1980, he had to balance readability and maintainability against severe constraints on file size and transmission speed to the output device. A decade later, when James Clark wrote <i>groff</i>, these constraints were no longer as tight.</p> <h3>Syntax</h3>
<p><i>roff</i>'s page description language is a sequence of <i>tokens:</i> single-letter commands or their arguments. Some commands accept a subcommand as a first argument, followed by one or more further arguments.</p>
<p>AT&amp;T device-independent <i>troff</i> used whitespace minimally when producing output. GNU <i>troff</i>, in contrast, attempts to make its output more human-readable. The whitespace characters—tab, space, and newline—are always meaningful. They are never used to represent spacing in the document; that is done with horizontal (<b>h</b>, <b>H</b>) and vertical (<b>v</b>, <b>V</b>) positioning commands. Any sequence of space and/or tab characters is equivalent to a single space, separating commands from arguments and arguments from each other. Space is required only where omitting it would cause ambiguity. A line break separates commands. The comment character is a pound/hash sign (<b>#</b>), and marks the remainder of the line as a comment. A line comprising only whitespace after comment removal does nothing but separate input tokens.</p>
<p>For example, the relative horizontal motion command (<b>h</b>) and the command to write one glyph (<b>c</b>), each take a single argument; the former a signed integer, and the latter a printable ISO 646/“ASCII” character. A series of such commands could validly occur without spaces on an input line, but GNU <i>troff</i> follows each with a newline.</p>
<p>Some commands have a more complex syntax; the GNU <i>troff</i> extension command for writing glyph sequences (<b>t</b>) accepts a variable number of arguments. Those that draw geometric objects (<b>D</b>) or control the device (<b>x</b>) furthermore recognize subcommand arguments. Such commands thus must end with a newline. In GNU <i>troff,</i> the device extension (sub)command “<b>x X</b>” uniquely supports a line continuation syntax; a single input line contains any other.</p> <h3>Argument units</h3>
<p>Some commands accept integer arguments that represent measurements, but the scaling units of the formatter's language are never used. Most commands assume a scaling unit of “<b>u</b>” (basic units), and others use “<b>s</b>” (scaled points). These are defined by the parameters specified in the device's <i>DESC</i> file; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5) and, for more on scaling units, <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) and <i>Groff: The GNU Implementation of troff</i>, the <i>groff</i> Texinfo manual. Color-related commands use dimensionless integers.</p>
<p>Note that single characters can have the eighth bit set, as can the names of fonts and special characters (this is, glyphs). The names of glyphs and fonts can be of arbitrary length. A glyph that is to be printed will always be in the current font.</p>
<p>A string argument is always terminated by the next whitespace character (space, tab, or newline); an embedded <b>#</b> character is regarded as part of the argument, not as the beginning of a comment command. An integer argument is already terminated by the next non-digit character, which then is regarded as the first character of the next argument or command.</p> <h3>Output structure</h3>
<p>Device-independent <i>troff</i> output is organized into three parts: a header, a body, and a trailer.</p>
<p>The task of the header is to set general device parameters. GNU <i>troff</i> guarantees that its header consists of the following three lines:</p> <p><b>x T</b> <i>device</i> <br/> <b>x res</b> <i>n h v</i> <br/> <b>x init</b></p> <p>with the parameters <i>n</i>, <i>h</i>, and <i>v</i> set as outlined in subsection “Device Control Commands” below. The parser for the device-independent page description language format is able to interpret additional whitespace and comments as well even in the header.</p>
<p>The body contains the document's visible content. Once an output driver interprets “<b>x init</b>”, it prepares to handle commands in general. Processing terminates when a “<b>x stop</b>” command is encountered; the last line of any GNU <i>troff</i> page description output always contains such a command.</p>
<p>Semantically, the body is page-oriented. The <b>p</b> command starts a new page. Positioning, writing, and drawing commands are performed within a page, so they cannot occur before the first <b>p</b> command. The output driver reckons absolute positioning (by the <b>H</b> and <b>V</b> commands) with respect to the current page's origin at the top left corner, and all other positioning relative to the drawing position on the page.</p>
<p>The trailer advances the drawing position to the bottom of the page and informs the device that the document (or “job”) has ended.</p> <h2>Command reference</h2>
<p>This section describes all page description output commands, both from AT&amp;T <i>troff</i> as well as extension commands issued by GNU <i>troff.</i></p> <h3>Comment command</h3>
<dl> 
<dt><b>#</b><i>anything</i>⟨line-break⟩</dt> 
<dd>Apply comment annotation. Ignore any characters from the <b>#</b> character up to the next newline. Each comment can be preceded by arbitrary syntactical space, and every command can be terminated by a comment.</dd>
</dl> <h3>Simple commands</h3>
<p>The commands in this subsection have a command code consisting of a single character, taking a fixed number of arguments. Most of them are commands for positioning and text writing. These commands are smart about whitespace. Optionally, <i>syntactical space</i> can be inserted before, after, and between the command letter and its arguments. All of these commands are stackable, i.e., they can be preceded by other simple commands or followed by arbitrary other commands on the same line. A separating <i>syntactical space</i> is necessary only when two integer arguments would clash or if the preceding argument ends with a string argument.</p>
<dl> 
<dt><b>C</b> <i>id</i>⟨white-space⟩</dt> 
<dd>Typeset the glyph of the special character <i>id</i>. Trailing syntactical space is necessary to allow special character names of arbitrary length. The drawing position is not advanced.</dd> 
<dt><b>c</b> <i>c</i></dt> 
<dd>Typeset the glyph of the ordinary character <i>c</i>. The drawing position is not advanced.</dd> 
<dt><b>f</b> <i>n</i></dt> 
<dd>Select the font mounted at position <i>n</i>. <i>n </i>cannot be negative.</dd> 
<dt><b>H</b> <i>n</i></dt> 
<dd>Horizontally move the drawing position to <i>n </i>basic units from the left edge of the page. <i>n </i>cannot be negative.</dd> 
<dt><b>h</b> <i>n</i></dt> 
<dd>Move the drawing position right <i>n</i> basic units. AT&amp;T <i>troff</i> allowed negative <i>n;</i> GNU <i>troff</i> does not produce such values, but <i>groff</i>'s output driver library handles them.</dd> 
<dt><b>m</b> <i>scheme </i>[<i>component</i> ...]<i></i></dt> 
<dd>Select the stroke color using the <i>component</i>s in the color space <i>scheme</i>. Each <i>component</i> is an integer between 0 and 65536. The quantity of components and their meanings vary with each <i>scheme</i>. This command is a <i>groff</i> extension.</dd>
</dl> <dl> 
<dt><b>mc</b> <i>cyan magenta yellow</i></dt> 
<dd>Use the CMY color scheme with components cyan, magenta, and yellow.</dd> 
<dt><b>md</b> <i></i></dt> 
<dd>Use the default color (no components; black in most cases).</dd> 
<dt><b>mg</b> <i>gray</i></dt> 
<dd>Use a grayscale color scheme with a component ranging between 0 (black) and 65536 (white).</dd> 
<dt><b>mk</b> <i>cyan magenta yellow black</i></dt> 
<dd>Use the CMYK color scheme with components cyan, magenta, yellow, and black.</dd> 
<dt><b>mr</b> <i>red green blue</i></dt> 
<dd>Use the RGB color scheme with components red, green, and blue.</dd>
</dl> <dl> 
<dt><b>N</b> <i>n</i></dt> 
<dd>Typeset the glyph with index <i>n</i> in the current font. <i>n </i>is normally a non-negative integer. The drawing position is not advanced. The <b>html</b> and <b>xhtml</b> devices use this command with negative <i>n</i> to produce unbreakable space; the absolute value of <i>n</i> is taken and interpreted in basic units.</dd> 
<dt><b>n</b> <i>b a</i></dt> 
<dd>Indicate a break. No action is performed; the command is present to make the output more easily parsed. The integers <i>b</i> and <i>a</i> describe the vertical space amounts before and after the break, respectively. GNU <i>troff</i> issues this command but <i>groff</i>'s output driver library ignores it. See <b>v</b> and <b>V</b>.</dd> 
<dt><b>p</b> <i>n</i></dt> 
<dd>Begin a new page, setting its number to <i>n</i>. Each page is independent, even from those using the same number. The vertical drawing position is set to 0. All positioning, writing, and drawing commands are interpreted in the context of a page, so a <b>p</b> command must precede them.</dd> 
<dt><b>s</b> <i>n</i></dt> 
<dd>Set type size to <i>n</i> scaled points (unit <b>z</b> in GNU <i>troff</i>). AT&amp;T <i>troff</i> used unscaled points (<b>p</b>) instead; see section “Compatibility” below.</dd> 
<dt><b>t</b> <i>xyz</i>...<i></i>⟨white-space⟩</dt> 
 
<dt><b>t</b> <i>xyz</i>...<i> dummy-arg</i>⟨white-space⟩</dt> 
<dd>Typeset word <i>xyz</i>; that is, set a sequence of ordinary glyphs named <i>x</i>, <i>y</i>, <i>z</i>, ..., terminated by a space or newline; an optional second integer argument is ignored (this allows the formatter to generate an even number of arguments). Each glyph is set at the current drawing position, and the position is then advanced horizontally by the glyph's width. A glyph's width is read from its metrics in the font description file, scaled to the current type size, and rounded to a multiple of the horizontal motion quantum. Use the <b>C</b> command to emplace glyphs of special characters. The <b>t</b> command is a <i>groff</i> extension and is output only for devices whose <i>DESC</i> file contains the <b>tcommand</b> directive; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd> 
<dt><b>u</b> <i>n xyz</i>...</dt> 
 
<dt><b>u</b> <i>xyz</i>...<i> dummy-arg</i>⟨white-space⟩</dt> 
<dd>Typeset word <i>xyz</i> with track kerning. As <b>t</b>, but after placing each glyph, the drawing position is further advanced horizontally by <i>n</i> basic units. The <b>u</b> command is a <i>groff</i> extension and is output only for devices whose <i>DESC</i> file contains the <b>tcommand</b> directive; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd> 
<dt><b>V</b> <i>n</i></dt> 
<dd>Vertically move the drawing position to <i>n </i>basic units from the top edge of the page. <i>n </i>cannot be negative.</dd> 
<dt><b>v</b> <i>n</i></dt> 
<dd>Move the drawing position down <i>n</i> basic units. AT&amp;T <i>troff</i> allowed negative <i>n;</i> GNU <i>troff</i> does not produce such values, but <i>groff</i>'s output driver library handles them.</dd> 
<dt><b>w</b> <i></i></dt> 
<dd>Indicate an inter-word space. No action is performed; the command is present to make the output more easily parsed. Only inter-word spaces on an output line (be they breakable or not) are thus described; those resulting from horizontal motion escape sequences are not. GNU <i>troff</i> issues this command but <i>groff</i>'s output driver library ignores it. See <b>h</b> and <b>H</b>.</dd>
</dl> <h3>Graphics commands</h3>
<p>Each graphics or drawing command in the page description language starts with the letter “<b>D</b>”, followed by one or two characters that specify a subcommand; this is followed by a fixed or variable number of integer arguments that are separated by a single space character. A “<b>D</b>”, command may not be followed by another command on the same line (apart from a comment), so each “<b>D</b>” command is terminated by a syntactical line break.</p>
<p>GNU <i>troff</i> output follows AT&amp;T <i>troff</i>'s output conventions (no space between command and subcommand, all arguments are preceded by a single space character), but <i>groff</i>'s parser allows optional space between the command letters and makes the space before the first argument optional. As usual, each space can be any sequence of tab and space characters.</p>
<p>Some graphics commands can take a variable number of arguments. In this case, they are integers representing a size measured in basic units <b>u</b>. The <i>h</i> arguments stand for horizontal distances where positive means right, negative left. The <i>v</i> arguments stand for vertical distances where positive means down, negative up. All these distances are offsets relative to the current location.</p>
<p>Each graphics command directly corresponds to a <i>troff</i> <b>\D</b> escape sequence. See subsection “Drawing commands” of <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</p>
<p>Unless indicated otherwise, each graphics command directly corresponds to a similar <i>groff</i> <b>\D</b> escape sequence; see <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7).</p>
<p>Unknown <b>D</b> commands are assumed to be device-specific. Its arguments are parsed as strings; the whole information is then sent to the postprocessor.</p>
<p>In the following command reference, the syntax element <i>⟨line-break⟩</i> means a <i>syntactical line break</i> as defined in subsection “Separation” above.</p>
<dl> 
<dt><b>D~</b> <i>h1 v1</i> <i>h2 v2</i> ... <i>hn vn</i>⟨line-break⟩</dt> 
<dd>Draw B-spline from current position to offset (<i><i>h</i>1</i>, <i><i>v</i>1</i>), then to offset (<i><i>h</i>2</i>, <i><i>v</i>2</i>) if given, etc., up to (<i><i>h</i>n</i>, <i><i>v</i>n</i>). This command takes a variable number of argument pairs; the current position is moved to the terminal point of the drawn curve.</dd> 
<dt><b>Da</b> <i>h1 v1</i> <i>h2 v2</i>⟨line-break⟩</dt> 
<dd>Draw arc from current position to (<i><i>h</i>1</i>, <i><i>v</i>1</i>)+(<i><i>h</i>2</i>, <i><i>v</i>2</i>) with center at (<i><i>h</i>1</i>, <i><i>v</i>1</i>); then move the current position to the final point of the arc.</dd> 
<dt><b>DC</b> <i>d</i>⟨line-break⟩</dt> 
 
<dt><b>DC</b> <i>d dummy-arg</i>⟨line-break⟩</dt> 
<dd>Draw a solid circle using the current fill color with diameter <i>d</i> (integer in basic units <b>u</b>) with leftmost point at the current position; then move the current position to the rightmost point of the circle. An optional second integer argument is ignored (this allows the formatter to generate an even number of arguments). This command is a GNU extension.</dd> 
<dt><b>Dc</b> <i>d</i>⟨line-break⟩</dt> 
<dd>Draw circle line with diameter <i>d</i> (integer in basic units <b>u</b>) with leftmost point at the current position; then move the current position to the rightmost point of the circle.</dd> 
<dt><b>DE</b> <i>h v</i>⟨line-break⟩</dt> 
<dd>Draw a solid ellipse in the current fill color with a horizontal diameter of <i>h</i> and a vertical diameter of <i>v</i> (both integers in basic units <b>u</b>) with the leftmost point at the current position; then move to the rightmost point of the ellipse. This command is a GNU extension.</dd> 
<dt><b>De</b> <i>h v</i>⟨line-break⟩</dt> 
<dd>Draw an outlined ellipse with a horizontal diameter of <i>h</i> and a vertical diameter of <i>v</i> (both integers in basic units <b>u</b>) with the leftmost point at current position; then move to the rightmost point of the ellipse.</dd> 
<dt><b>DF</b> <i>color-scheme </i>[<i>component</i> ...]<i></i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects using different color schemes; the analogous command for setting the color of text, line graphics, and the outline of graphic objects is <b>m</b>. The color components are specified as integer arguments between 0 and 65536. The number of color components and their meaning vary for the different color schemes. These commands are generated by GNU <i>troff</i>'s escape sequences “<b>\D'F </b>...<b>'</b>” <b>\M</b> (with no other corresponding graphics commands). No position changing. This command is a GNU extension.</dd>
</dl> <dl> 
<dt><b>DFc</b> <i>cyan magenta yellow</i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects using the CMY color scheme, having the 3 color components cyan, magenta, and yellow.</dd> 
<dt><b>DFd</b> <i></i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects to the default fill color value (black in most cases). No component arguments.</dd> 
<dt><b>DFg</b> <i>gray</i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects to the shade of gray given by the argument, an integer between 0 (black) and 65536 (white).</dd> 
<dt><b>DFk</b> <i>cyan magenta yellow black</i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects using the CMYK color scheme, having the 4 color components cyan, magenta, yellow, and black.</dd> 
<dt><b>DFr</b> <i>red green blue</i>⟨line-break⟩</dt> 
<dd>Set fill color for solid drawing objects using the RGB color scheme, having the 3 color components red, green, and blue.</dd>
</dl> <dl> 
<dt><b>Df</b> <i>n</i>⟨line-break⟩</dt> 
<dd>The argument <i>n</i> must be an integer in the range -32767 to 32767.</dd>
</dl> <dl> 
<dt>0≤<i>n</i>≤1000</dt> 
<dd>Set the color for filling solid drawing objects to a shade of gray, where 0 corresponds to solid white, 1000 (the default) to solid black, and values in between to intermediate shades of gray; this command is superseded by “<b>DFg</b>”.</dd> 
<dt><i>n</i>&lt;0 or <i>n</i>&gt;1000</dt> 
<dd>Set the filling color to the color that is currently being used for the text and the outline, see command <b>m</b>. For example, the command sequence</dd>
<dd> <pre>mg 0 0 65536
Df -1
    </pre> </dd><dd>sets all colors to blue.</dd></dl>
<p>This command is a GNU extension.</p> <dl> 
<dt><b>Dl</b> <i>h v</i>⟨line-break⟩</dt> 
<dd>Draw line from current position to offset (<i>h</i>, <i>v</i>) (integers in basic units <b>u</b>); then set current position to the end of the drawn line.</dd> 
<dt><b>Dp</b> <i>h1 v1</i> <i>h2 v2</i> ... <i>hn vn</i>⟨line-break⟩</dt> 
<dd>Draw a polygon line from current position to offset (<i><i>h</i>1</i>, <i><i>v</i>1</i>), from there to offset (<i><i>h</i>2</i>, <i><i>v</i>2</i>), etc., up to offset (<i><i>h</i>n</i>, <i><i>v</i>n</i>), and from there back to the starting position. For historical reasons, the position is changed by adding the sum of all arguments with odd index to the current horizontal position and the even ones to the vertical position. Although this doesn't make sense it is kept for compatibility. This command is a <i>groff</i> extension.</dd> 
<dt><b>DP</b> <i>h1 v1</i> <i>h2 v2</i> ... <i>hn vn</i>⟨line-break⟩</dt> 
<dd>The same macro as the corresponding <b>Dp</b> command with the same arguments, but draws a solid polygon in the current fill color rather than an outlined polygon. The position is changed in the same way as with <b>Dp</b>. This command is a GNU extension.</dd> 
<dt><b>Dt</b> <i>n</i>⟨line-break⟩</dt> 
<dd>Set the current line thickness to <i>n</i> (an integer in basic units <b>u</b>) if <i>n</i>&gt;0; if <i>n</i>=0 select the smallest available line thickness; otherwise, the line thickness is made proportional to the type size, which is the default. For historical reasons, the horizontal position is changed by adding the argument to the current horizontal position, while the vertical position is not changed. Although this doesn't make sense, it is kept for compatibility. This command is a GNU extension.</dd>
</dl> <h3>Device control commands</h3>
<p>Each device control command starts with the letter “<b>x</b>”, followed by a space character (optional or arbitrary space or tab in GNU <i>troff</i>) and a subcommand letter or word; each argument (if any) must be preceded by a syntactical space. All “<b>x</b>”, commands are terminated by a syntactical line break; no device control command can be followed by another command on the same line (except a comment).</p>
<p>The subcommand is basically a single letter, but to increase readability, it can be written as a word, i.e., an arbitrary sequence of characters terminated by the next tab, space, or newline character. All characters of the subcommand word but the first are simply ignored. For example, GNU <i>troff</i> outputs the initialization command “<b>x i</b>” as “<b>x init</b>” and the resolution command “<b>x r</b>” as “<b>x res</b>”.</p>
<p>In the following, the syntax element <i>⟨line-break⟩</i> means a <i>syntactical line break</i> as defined in subsection “Separation” above.</p>
<dl> 
<dt><b>xF</b> <i>name</i>⟨line-break⟩</dt> 
<dd>(<i>Filename</i> control command) <br/> Use <i>name</i> as the intended name for the current file in error reports. This is useful for remembering the original file name when <i>groff</i> uses its internal piping mechanism. The input file is not changed by this command. This command is a GNU extension.</dd> 
<dt><b>xf</b> <i>n s</i>⟨line-break⟩</dt> 
<dd>(<i>font</i> control command) <br/> Mount font position <i>n</i> (a non-negative integer) with font named <i>s</i> (a text word); see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</dd> 
<dt><b>xH</b> <i>n</i>⟨line-break⟩</dt> 
<dd>(<i>Height</i> control command) <br/> Set character height to <i>n</i> (a positive integer in scaled points <b>z</b>). <i>Classical troff</i> used the unit points (<b>p</b>) instead; see section “Compatibility” below.</dd> 
<dt><b>xi</b> <i></i>⟨line-break⟩</dt> 
<dd>(<i>init</i> control command) <br/> Initialize device. This is the third command of the header.</dd> 
<dt><b>xp</b> <i></i>⟨line-break⟩</dt> 
<dd>(<i>pause</i> control command) <br/> Parsed but ignored. The classical documentation reads <i>pause device, can be</i> <i>restarted</i>.</dd> 
<dt><b>xr</b> <i>n h v</i>⟨line-break⟩</dt> 
<dd>(<i>resolution</i> control command) <br/> Resolution is <i>n</i>, while <i>h</i> is the minimal horizontal motion, and <i>v</i> the minimal vertical motion possible with this device; all arguments are positive integers in basic units <b>u</b> per inch. This is the second command of the header.</dd> 
<dt><b>xS</b> <i>n</i>⟨line-break⟩</dt> 
<dd>(<i>Slant</i> control command) <br/> Set slant to <i>n</i> degrees (an integer in basic units <b>u</b>).</dd> 
<dt><b>xs</b> <i></i>⟨line-break⟩</dt> 
<dd>(<i>stop</i> control command) <br/> Terminates the processing of the current file; issued as the last command of device-independent <i>troff</i> output.</dd> 
<dt><b>xt</b> <i></i>⟨line-break⟩</dt> 
<dd>(<i>trailer</i> control command) <br/> Generate trailer information, if any. In <b>groff</b>, this is currently ignored.</dd> 
<dt><b>xT</b> <i>xxx</i>⟨line-break⟩</dt> 
<dd>(<i>Typesetter</i> control command) <br/> Set the name of the output driver to <i>xxx</i>, a sequence of non-whitespace characters terminated by whitespace. The possible names correspond to those of <i>groff</i>'s <b>-T</b> option. This is the first command of the header.</dd> 
<dt><b>xu</b> <i>n</i>⟨line-break⟩</dt> 
<dd>(<i>underline</i> control command) <br/> Configure underlining of spaces. If <i>n</i> is 1, start underlining of spaces; if <i>n</i> is 0, stop underlining of spaces. This is needed for the <b>cu</b> request in <b>nroff</b> mode and is ignored otherwise. This command is a GNU extension.</dd> 
<dt><b>xX</b> <i>anything</i>⟨line-break⟩</dt> 
<dd>(<i>X-escape</i> control command) <br/> Send string <i>anything</i> uninterpreted to the device. If the line following this command starts with a <b>+</b> character this line is interpreted as a continuation line in the following sense. The <b>+</b> is ignored, but a newline character is sent instead to the device, the rest of the line is sent uninterpreted. The same applies to all following lines until the first character of a line is not a <b>+</b> character. This command is generated by the <i>groff</i> escape sequence <b>\X</b>. Line continuation is a GNU extension.</dd>
</dl> <h3>Legacy compressed encoding</h3>
<p>AT&amp;T <i>troff</i> primarily emitted glyphs by writing two digits (a motion) followed by a single character corresponding to a glyph. This syntax is less a command itself than a compressed encoding of the <b>c</b> and <b>h</b> commands.</p>
<dl> 
<dt><i>ddc</i></dt> 
<dd>Move right <i>dd</i> (exactly two decimal digits) basic units <b>u</b>, then print glyph with single-letter name <i>c</i>.</dd>
</dl> <p>In <i>groff</i>, arbitrary <i>syntactical space</i> around and within this command is allowed to be added. Only when a preceding command on the same line ends with an argument of variable length a separating space is obligatory. In <i>classical</i> <i>troff</i>, large clusters of these and other commands were used, mostly without spaces; this made such output almost unreadable.</p> <p>For modern high-resolution devices, this command is impractical because the widths of the glyphs have a greater magnitude in basic units than two decimal digits can represent. In <i>groff</i>, it is used only for output to the <b>X75</b>, <b>X75-12</b>, <b>X100</b>, and <b>X100-12</b> devices. For others, the commands <b>t</b> and <b>u</b> provide greater functionality and superior troubleshooting capacity.</p> <h2>Compatibility</h2>
<p>The page description language of AT&amp;T <i>troff</i> was first documented in “A Typesetter-independent TROFF”, by Brian Kernighan, and by 1992 the AT&amp;T <i>troff</i> manual was updated to incorporate a description of it.</p>
<p><i>groff</i>'s page description language is compatible with this specification except in the following aspects.</p>
<dl> 
<dt>•</dt> 
<dd>AT&amp;T device-independent <i>troff</i>'s quasi-device independence is not yet implemented.</dd> 
<dt>•</dt> 
<dd>The printing hardware of the early 1980s differed from today's. <i>groff</i>'s output device names also differ from those of AT&amp;T <i>troff</i> For example, the PostScript device in AT&amp;T <i>troff,</i> <b>post</b> (implemented by the driver command <i>dpost</i>), has a resolution of only 720 units per inch, suitable for printers of decades past. <i>groff</i>'s <b>ps</b> device has a resolution of 72000 units per inch. In principle, by implementing a rescaling mechanism, <i>groff</i> could come to emulate AT&amp;T's <b>post</b> device.</dd> 
<dt>•</dt> 
<dd>While the B-spline command <b>D~</b> is reliably interpreted by <i>groff</i>'s page description language parser, some output drivers don't implement drawing routines for it.</dd> 
<dt>•</dt> 
<dd>In GNU <i>troff,</i> the argument to the commands <b>s</b> and <b>x H</b> uses an implicit unit of scaled points <b>z</b> whereas AT&amp;T <i>troff</i> uses spacing points <b>p</b>. This isn't an incompatibility, but a compatible extension, for both units coincide for any device without a <b>sizescale</b> directive in its <i>DESC</i> file, including all postprocessors from AT&amp;T and <i>groff</i>'s text (<i>nroff</i>-mode) devices. <i>groff</i> devices that use <b>sizescale</b> either do not exist for AT&amp;T <i>troff</i> have a different name, or seem to have a different resolution. So conflicts are very unlikely.</dd> 
<dt>•</dt> 
<dd>The drawing position after the commands “<b>Dp</b>”, “<b>DP</b>”, and “<b>Dt</b>”, are processed is illogical. Since old versions of GNU <i>troff</i> had this wart, we've retained it for compatibility, but may change it in the future. Wrap these drawing commands with the <b>\Z</b> escape sequence to both overcome the illogical positioning and keep your input working consistently regardless of the wart's presence in the implementation.</dd>
</dl>
<p>The differences between <i>groff</i> and <i>classical troff</i> are documented in <i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7).</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/dev</i>name<i>/DESC</i></dt> 
<dd>describes the output device <i>name</i>.</dd>
</dl> <h2>Authors</h2>
<p>James Clark wrote an early version of this document, which described only the differences between AT&amp;T device-independent <i>troff</i>'s page description language and that of GNU <i>troff</i>. It has since been expanded and revised by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a> and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>.</p> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”. <br/>
</p>
<p>“Troff User's Manual” by Joseph F. Ossanna, 1976 (revised by Brian W. Kernighan, 1992), AT&amp;T Bell Laboratories Computing Science Technical Report No. 54, widely called simply “CSTR #54”, documents the language, device and font description file formats, and device-independent page description language referred to collectively in <i>groff</i> documentation as “AT&amp;T <i>troff</i>”.</p>
<p>“A Typesetter-independent TROFF” by Brian W. Kernighan, 1982, AT&amp;T Bell Laboratories Computing Science Technical Report No. 97, (CSTR #97), provides additional insights into the device and font description file formats and device-independent page description language.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)</dt> 
<dd>documents the <b>-Z</b> option and contains pointers to further <i>groff</i> documentation.</dd> 
<dt><i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)</dt> 
<dd>describes the <i>groff</i> language, including its escape sequences and system of units.</dd> 
<dt><i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</dt> 
<dd>details the scaling parameters of <i>DESC</i> (device description) files.</dd> 
<dt><i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)</dt> 
<dd>generates the language documented here.</dd> 
<dt><i><a href="/docs/linux/man/7-roff/">roff</a></i>(7)</dt> 
<dd>presents historical aspects and the general structure of <i>roff</i> systems.</dd> 
<dt><i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7)</dt> 
<dd>enumerates differences between the output of AT&amp;T <i>troff</i> and that of GNU <i>troff</i>.</dd> 
<dt><i><a href="/docs/linux/man/1-gxditview/">gxditview</a></i>(1)</dt> 
<dd>is a viewer for device-independent <i>troff</i> output.</dd>
</dl><p><a href="https://github.com/Alhadis/Roff.js/"><i>Roff.js</i></a> is a viewer for device-independent <i>troff</i> output written in JavaScript.</p><p><i><a href="/docs/linux/man/1-grodvi/">grodvi</a></i>(1), <i><a href="/docs/linux/man/1-grohtml/">grohtml</a></i>(1), <i><a href="/docs/linux/man/1-grolbp/">grolbp</a></i>(1), <i><a href="/docs/linux/man/1-grolj4/">grolj4</a></i>(1), <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), and <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1) are <i>groff</i> postprocessors.</p>
