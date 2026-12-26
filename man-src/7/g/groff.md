---

title: "groff(7)"
name: "groff"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff/"
description: "groff – GNU roff language reference"
---

<p>groff - GNU <i>roff</i> language reference</p> <h2>Description</h2>
<p><i>groff</i> is short for GNU <i>roff</i>, a free reimplementation of the AT&amp;T device-independent <i>troff</i> typesetting system. See <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7) for a survey of and background on <i>roff</i> systems.</p>
<p>This document is intended as a reference. The primary <i>groff</i> manual, <i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is a better resource for learners, containing many examples and much discussion. It is written in Texinfo; you can browse it interactively with “info groff”. Additional formats, including plain text, HTML, TeX DVI, and PDF, may be available in <i>/usr/share/doc/groff-base</i>.</p>
<p>We apply the term “groff” to the language documented here, the GNU implementation of the overall system, the project that develops that system, and the command of that name. In the first sense, <i>groff</i> is an extended dialect of the <i>roff</i> language, for which many similar implementations exist.</p>
<p>GNU <i>troff</i>, installed on this system as <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), is the <i>formatter:</i> a program that reads device and font descriptions (<i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)), interprets the <i>groff</i> language expressed in input text, and translates it into a device-independent page description language (<i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)) that is usually then post-processed by an output driver to produce PostScript, PDF, HTML, DVI, or terminal output. We speak of “the formatter” when describing behavior that is generally true of <i>troff</i> and <i>nroff</i> programs.</p> <h2>Input format</h2>
<p>Organize input to GNU <i>troff</i> into lines separated by the Unix newline character (U+000A), using the character encoding it recognizes: ISO Latin-1 (8859-1). We recommend use of ISO 646:1991 IRV (US-ASCII) or (equivalently) the Basic Latin subset of ISO 10646 (Unicode); see <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7).</p>
<p>Some control characters (from the sets “C0 Controls” and “C1 Controls” as Unicode describes them) are invalid as input characters. GNU <i>troff</i> discards them upon reading. (It also emits a warning in category “input”; see section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) It processes a character sequence “foo”, followed by an invalid character and then “bar”, as “foobar”.</p>
<p>Invalid input characters comprise <b>0x00</b>, <b>0x0B</b>, <b>0x0D</b>–<b>0x1F</b>, and <b>0x80</b>–<b>0x9F</b>. (Historically, control characters like ASCII STX, ETX, and BEL (Control+B, Control+C, and Control+G) respectively) have been observed in <i>roff</i> documents, particularly in macro packages employing them as delimiters with the output comparison operator to try to avoid collisions with the content of arbitrary user-supplied parameters (see subsection “Conditional expressions” below). We discourage this expedient; in GNU <i>troff</i> it is unnecessary (outside of compatibility mode) because the program parses delimited arguments at a different input level than their surrounding context. See section “Miscellaneous” of <i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7).) GNU <i>troff</i> uses some of these code points for internal purposes, making non-trivial the extension of the program to accept UTF-8 or other encodings that use characters from these ranges.</p> <h2>Syntax characters</h2>
<p>Several input characters are syntactically significant to <i>groff</i>. The most important of these distinguish <i>control lines,</i> which instruct the formatter, from <i>text lines</i> that are formatted as output.</p>
<dl> 
<dt>.</dt> 
<dd>A dot at the beginning of an input line marks it as a control line. It can also follow the <b>el</b> and <b>nop</b> requests, and the condition in “<b>if</b>”, <b>ie</b>, and “<b>while</b>” requests. The control character invokes requests and calls macros by the name that follows it. The <b>cc</b> request can change the control character.</dd> 
<dt>'</dt> 
<dd>The neutral apostrophe is the <i>no-break control character,</i> recognized where the control character is. It suppresses the (first) break implied by the <b>bp</b>, <b>ce</b>, <b>cf</b>, <b>fi</b>, <b>fl</b>, “<b>in</b>”, <b>nf</b>, <b>rj</b>, <b>sp</b>, <b>ti</b>, and <b>trf</b> requests. The requested operation takes effect at the next break. It makes <b>br</b> and <b>brp</b> nilpotent. The no-break control character can be changed with the <b>c2</b> request. When formatted, “<b>'</b>” may be typeset as a typographical quotation mark; use the <b>\[aq]</b> special character escape sequence to format a neutral apostrophe glyph.</dd> 
<dt>&quot;</dt> 
<dd>The neutral double quote can be used to enclose arguments to macros and strings, and is required if those arguments contain space or tab characters. The requests “<b>as</b>”, <b>as1</b>, <b>cf</b>, <b>char</b>, <b>ds</b>, <b>ds1</b>, <b>fchar</b>, <b>fschar</b>, <b>mso</b>, <b>msoquiet</b>, <b>nx</b>, “<b>open</b>”, <b>opena</b>, <b>pi</b>, <b>schar</b>, “<b>so</b>”, <b>soquiet</b>, <b>sy</b>, and <b>trf</b> strip a leading neutral double quote from their final arguments to allow embedding of leading spaces. All such arguments are “strings” in a general sense, representing character sequences, file names, operating system commands, or parameters to an output device extension command. To include a double quote inside a quoted argument, use the <b>\[dq]</b> special character escape sequence (which also serves to typeset the glyph in text).</dd> 
<dt>\</dt> 
<dd>A backslash introduces an escape sequence. The escape character can be changed with the <b>ec</b> request; <b>eo</b> disables escape sequence recognition. Use the <b>\[rs]</b> special character escape sequence to format a backslash glyph, and <b>\e</b> to typeset the glyph of the current escape character.</dd> 
<dt>(</dt> 
<dd>An opening parenthesis is special only in certain escape sequences; when recognized, it introduces an argument of exactly two characters. <i>groff</i> offers the more flexible square bracket syntax.</dd> 
<dt>[</dt> 
<dd>An opening bracket is special only in certain escape sequences; when recognized, it introduces an argument (list) of any length, not including a closing bracket.</dd> 
<dt>]</dt> 
<dd>A closing bracket is special only when an escape sequence using an opening bracket as an argument delimiter is being interpreted. It ends the argument (list).</dd>
</dl>
<p>Additionally, the Control+A character (U+0001) in text is interpreted as a <i>leader</i> (see below).</p>
<p>Horizontal whitespace characters are significant to <i>groff,</i> but trailing spaces on text lines are ignored.</p>
<dl> 
<dt><i>space</i></dt> 
<dd>On control lines and within bracketed escape sequences, spaces separate arguments. On text lines, they separate words. Multiple adjacent space characters in text cause <i>groff</i> to attempt end-of-sentence detection on the preceding word (and trailing punctuation). The amount of space between words and sentences is controlled by the <b>ss</b> request. When filling is enabled (the default), a line may be broken at a space. When adjustment is enabled (the default), inter-word spaces are expanded until the output line reaches the configured length. An adjustable but non-breaking space is available with <b>\~</b>. To get a space of fixed width, use one of the escape sequences ‘<b>\ </b>’ (the escape character followed by a space), <b>\0</b>, <b>\|</b>, <b>\^</b>, or <b>\h</b>; see section “Escape sequences” below.</dd> 
<dt><i>newline</i></dt> 
<dd>On text lines, a newline formats an inter-word space and, if filling is enabled, triggers end-of-sentence recognition on the preceding text. See section “Line continuation” below.</dd> 
<dt><i>tab</i></dt> 
<dd>A tab character on a text line causes the drawing position to advance to the next defined tab stop.</dd>
</dl> <h2>Sentences</h2>
<p>Configure the sets of characters that potentially end sentences or are transparent to sentence endings with the <b>cflags</b> request. Use the <b>ss</b> request to change—or eliminate—supplemental inter-sentence space.</p> <h2>Tabs and leaders</h2>
<p>The formatter interprets input horizontal tab characters (“tabs”) and Control+A characters (“leaders”) into movements to the next tab stop. Tabs simply move to the next tab stop; leaders place enough periods to fill the space. Tab stops are by default located every half inch measured from the drawing position corresponding to the beginning of the input line; see section “Page geometry” of <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7). Tabs and leaders do not cause breaks and therefore do not interrupt filling. Tab stops can be configured with the <b>ta</b> request, and tab and leader glyphs with the <b>tc</b> and <b>lc</b> requests, respectively.</p> <h2>Line continuation</h2>
<p>When filling is enabled, input and output line breaks generally do not correspond. The <i>roff</i> language therefore distinguishes input and output line continuation.</p>
<p>A backslash <b>\</b> immediately followed by a newline, sometimes discussed as <b>\</b><i>newline</i>, suppresses the effects of that newline on the input. The next input line thus retains the classification of its predecessor as a control or text line. <b>\</b><i>newline</i> is useful for managing line lengths in the input during document maintenance; you can break an input line at a space, or in the middle of a word, request invocation, macro call, or escape sequence. Input line continuation is invisible to the formatter, with two exceptions: the <b>|</b> operator recognizes the new input line, and the input line counter register <b>.c</b> increments.</p>
<p>The <b>\c</b> escape sequence continues an <i>output</i> line. Nothing on the input line after it is formatted. In contrast to <b>\</b><i>newline</i>, a line after <b>\c</b> is treated as a new input line, so a control character is recognized at its beginning. The visual results depend on whether filling is enabled. An intervening control line that causes a break overrides <b>\c</b>, flushing out the pending output line in the usual way. The register <b>.int</b> interpolates a positive value only if the pending output line has been continued with <b>\c</b>; this datum is associated with the environment.</p> <h2>Colors</h2>
<p><i>groff</i> supports color output with a variety of color spaces and up to 16 bits per channel. Some devices, particularly terminals, may be more limited. When color support is enabled, two colors are current at any given time: the <i>stroke color,</i> with which glyphs, rules (lines), and geometric objects like circles and polygons are drawn, and the <i>fill color,</i> which can be used to paint the interior of a closed geometric figure. The <b>color</b>, <b>defcolor</b>, <b>gcolor</b>, and <b>fcolor</b> requests; <b>\m</b> and <b>\M</b> escape sequences; and <b>.color</b>, <b>.m</b>, and <b>.M</b> registers exercise color support.</p>
<p>Each output device has a color named “<b>default</b>”, which cannot be redefined. A device's default stroke and fill colors are not necessarily the same. For the <b>dvi</b>, <b>html</b>, <b>pdf</b>, <b>ps</b>, and <b>xhtml</b> output devices, <i>troff</i> automatically loads a macro file defining many color names at startup. By the same mechanism, the devices supported by <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1) recognize the eight standard ISO 6429/ECMA-48 color names. (These are known vulgarly as “ANSI” colors, after its X3.64 standard, now withdrawn.) <br/>
</p> <h2>Measurements</h2>
<p>Express numeric parameters that specify measurements as integers or decimal fractions with an optional scaling unit suffixed. A <i>scaling unit</i> is a letter that immediately follows the magnitude of a measurement. Digits after the decimal point are optional.</p>
<p>The formatter scales measurements by the specified scaling unit, storing them internally (with any fractional part discarded) in basic units. The device resolution can therefore be obtained by storing a value of “<b>1i</b>” to a register, then reading the register.</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Basic unit; it is at least as small as any other unit.</dd> 
<dt><b>i</b></dt> 
<dd>Inch; defined as 2.54 centimeters.</dd> 
<dt><b>c</b></dt> 
<dd>Centimeter.</dd> 
<dt><b>p</b></dt> 
<dd>Point; a typesetter's unit used for measuring type size. There are 72 points to an inch.</dd> 
<dt><b>P</b></dt> 
<dd>Pica; another typesetter's unit. There are 6 picas to an inch and 12 points to a pica.</dd> 
<dt><b>z</b></dt> 
<dd>Typographical point; like <b>p</b>, but used only with type sizes, to overcome a limitation of AT&amp;T <i>troff</i>.</dd> 
<dt><b>s</b></dt> 
<dd>Scaled point.</dd> 
<dt><b>f</b></dt> 
<dd>Multiplication by 65,536; scales decimal fractions in the interval [0, 1] to 16-bit unsigned integers.</dd>
</dl>
<p>The magnitudes of other scaling units depend on the text formatting parameters in effect.</p>
<dl> 
<dt><b>m</b></dt> 
<dd>Em; an em is equal to the current type size in points.</dd> 
<dt><b>n</b></dt> 
<dd>En; on typesetters, an en is one-half em, but on terminals an en equals an em.</dd> 
<dt><b>v</b></dt> 
<dd>Vee; distance between text baselines.</dd> 
<dt><b>M</b></dt> 
<dd>Hundredth of an em.</dd>
</dl> <h3>Motion quanta</h3>
<p>The basic unit <b>u</b> is not necessarily an output device's smallest addressable length; <b>u</b> can be smaller to avoid integer rounding errors. The minimum distances that a device can work with in the horizontal and vertical directions are termed its <i>motion quanta,</i> stored in the <b>.H</b> and <b>.V</b> registers, respectively. The formatter rounds measurements to applicable motion quanta. Half-quantum fractions round toward zero.</p> <h3>Default units</h3>
<p>A general-purpose register (one created or updated with the <b>nr</b> request; see section “Registers” below) is implicitly dimensionless, or reckoned in basic units if interpreted in a measurement context. But it is convenient for many requests and escape sequences to infer a scaling unit for an argument if none is specified. An explicit scaling unit (not after a closing parenthesis) can override an undesirable default. Effectively, the default unit is suffixed to the expression if a scaling unit is not already present. GNU <i>troff</i>'s use of integer arithmetic in numeric expressions should also be kept in mind.</p> <h2>Numeric expressions</h2>
<p>When evaluated, a <i>numeric expression</i> interpolates an integer. GNU <i>troff</i> recognizes the following operators.</p>

<table> <tr> <td style="text-align: right;">+</td> <td>addition</td> </tr> <tr> <td style="text-align: right;">-</td> <td>subtraction</td> </tr> <tr> <td style="text-align: right;">*</td> <td>multiplication</td> </tr> <tr> <td style="text-align: right;">/</td> <td>truncating division</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">%</td> <td>modulus</td> </tr> <tr> <td style="text-align: right;">unary +</td> <td>assertion, motion, incrementation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">unary -</td> <td>negation, motion, decrementation</td> </tr> <tr> <td style="text-align: right;">;</td> <td>scaling</td> </tr> <tr> <td style="text-align: right;">&gt;?</td> <td>maximum</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">&lt;?</td> <td>minimum</td> </tr> <tr> <td style="text-align: right;">&lt;</td> <td>less than</td> </tr> <tr> <td style="text-align: right;">&gt;</td> <td>greater than</td> </tr> <tr> <td style="text-align: right;">&lt;=</td> <td>less than or equal</td> </tr> <tr> <td style="text-align: right;">&gt;=</td> <td>greater than or equal</td> </tr> <tr> <td style="text-align: right;">=</td> <td>equal</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">==</td> <td>equal</td> </tr> <tr> <td style="text-align: right;">&amp;</td> <td>logical conjunction (“and”)</td> </tr> <tr> <td style="text-align: right;">:</td> <td>logical disjunction (“or”)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">!</td> <td>logical complementation (“not”)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">( )</td> <td>precedence</td> </tr> <tr> <td style="text-align: right;">|</td> <td>boundary-relative measurement</td> </tr>
</table>
<p><i>troff</i> provides a set of mathematical and logical operators familiar to programmers—as well as some unusual ones—but supports only integer arithmetic. (Provision is made for interpreting and reporting decimal fractions in certain cases.) The internal data type used for computing results depends on the host machine but is at least a 32-bit signed integer, which suffices to represent magnitudes within a range of ±2 billion. (If that's not enough, see <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5) for the <i>62bit.tmac</i> macro package.) Arithmetic saturates. (If overflow would occur, GNU <i>troff</i> emits a warning in category “<b>range</b>”. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).)</p>
<p>Arithmetic infix operators perform a function on the numeric expressions to their left and right; they are <b>+</b> (addition), <b>-</b> (subtraction), <b>*</b> (multiplication), <b>/</b> (truncating division), and <b>%</b> (modulus). <i>Truncating division</i> rounds to the integer nearer to zero, no matter how large the fractional portion. Division and modulus by zero are errors and abort evaluation of a numeric expression.</p>
<p>Arithmetic unary operators operate on the numeric expression to their right; they are <b>-</b> (negation) and <b>+</b> (assertion—for completeness; it does nothing). The unary minus must often be used with parentheses to avoid confusion with the decrementation operator, discussed below.</p>
<p>The sign of the modulus of operands of mixed signs is determined by the sign of the first. Division and modulus operators satisfy the following property: given a dividend <i>a</i> and a divisor <i>b</i>, a quotient <i>q</i> formed by “<b>(a / b)</b>” and a remainder <i>r</i> by “<b>(a % b)</b>”, then <i>qb</i> + <i>r</i> = <i>a</i>.</p>
<p>GNU <i>troff</i>'s scaling operator, used with parentheses as <b>(</b><i>c</i><b>;</b><i>e</i><b>)</b>, evaluates a numeric expression <i>e</i> using <i>c</i> as the default scaling unit. If <i>c</i> is omitted, scaling units are ignored in the evaluation of <i>e</i>. GNU <i>troff</i> also provides a pair of operators to compute the extremum of two operands: <b>&gt;?</b> (maximum) and <b>&lt;?</b> (minimum).</p>
<p>Comparison operators comprise <b>&lt;</b> (less than), <b>&gt;</b> (greater than), <b>&lt;=</b> (less than or equal), <b>&gt;=</b> (greater than or equal), and <b>=</b> (equal, with a synonym <b>==</b>). When evaluating a comparison, the formatter replaces it with “<b>0</b>” if it is false and “<b>1</b>” if true. In the <i>roff</i> language, positive values are true, others false.</p>
<p>Operate on truth values with the logical operators <b>&amp;</b> (logical conjunction or “and”) and <b>:</b> (logical disjunction or “or”). They evaluate as comparison operators do. A logical complementation (“not”) operator, <b>!,</b> works only within “<b>if</b>”, “<b>ie</b>”, and “<b>while</b>” requests. Furthermore, the formatter recognizes <b>!</b> only at the beginning of a numeric expression not contained by another numeric expression. In other words, <b>!</b> must be the “outermost” operator. Its presence elsewhere causes the expression to evaluate false. (GNU <i>troff</i> emits a warning in category “<b>number</b>”. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) This unfortunate limitation maintains compatibility with AT&amp;T <i>troff</i>. Test a numeric expression for falsity within a complex expression by comparing it to a false value.</p>
<p>The <i>roff</i> language has no operator precedence: expressions are evaluated strictly from left to right, in contrast to schoolhouse arithmetic. Use parentheses <b>( )</b> to impose a desired precedence upon subexpressions.</p>
<p>For many requests and escape sequences that cause motion on the page, the unary operators <b>+</b> and <b>-</b> work differently when leading a numeric expression. They then indicate a motion relative to the drawing position: positive is down in vertical contexts, right in horizontal ones.</p>
<p><b>+</b> and <b>-</b> are also treated differently by the following requests and escape sequences: <b>bp</b>, <b>in</b>, <b>ll</b>, <b>pl</b>, <b>pn</b>, <b>po</b>, <b>ps</b>, <b>pvs</b>, <b>rt</b>, <b>ti</b>, <b>\H</b>, <b>\R</b>, and <b>\s</b>. Here, leading plus and minus signs serve as incrementation and decrementation operators, respectively. To negate an expression in these contexts, subtract it from zero or include the unary minus in parentheses with its argument.</p>
<p>A leading <b>|</b> operator indicates a motion relative not to the drawing position but to a boundary. For horizontal motions, the measurement specifies a distance relative to a drawing position corresponding to the beginning of the <i>input</i> line. By default, tab stops reckon movements in this way. Most escape sequences do not; <b>|</b> tells them to do so. For vertical motions, the <b>|</b> operator specifies a distance from the first text baseline on the page or in the current diversion, using the current vertical spacing.</p>
<p>The delimited escape sequence <b>\B</b> tests its argument for validity as a numeric expression. <br/>
</p>
<p>A register interpolated as an operand in a numeric expression must have an Arabic format; luckily, this is the default.</p>
<p>Because spaces separate arguments to requests, spaces are not allowed in numeric expressions unless parentheses surround the (sub)expression containing them.</p> <h2>Identifiers</h2>
<p>An <i>identifier</i> labels a GNU <i>troff</i> datum such as a register, name (macro, string, or diversion), typeface, color, special character or character class, hyphenation language code, environment, or stream. Valid identifiers consist of one or more ordinary characters. An <i>ordinary character</i> is any Unicode Basic Latin character that is not a space and not the escape character; recall section “Input format” above.</p>
<p>An identifier with a closing bracket (“]”) in its name can't be accessed with bracket-form escape sequences that expect an identifier as a parameter. Similarly, the identifier “(” can't be interpolated <i>except</i> with bracket forms.</p>
<p>Beginning a macro, string, or diversion name with the character “[” or “]” forecloses use of the <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1) preprocessor, which recognizes input lines starting with “.[” and “.]” as bibliographic reference delimiters.</p>
<p>The delimited escape sequence <b>\A</b> tests its argument for validity as an identifier.</p>
<p>The formatter's handling of undefined identifiers is context-dependent. There is no way to invoke an undefined request; such syntax is interpreted as a macro call instead. If the identifier is interpreted as a string, macro, or diversion name, the formatter defines it as empty and interpolates nothing. (GNU <i>troff</i> emits a warning in category “<b>mac</b>”. See section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) Similarly, if the identifier is interpreted as a register name, the formatter initializes it to zero and interpolates that value. GNU <i>troff</i> emits a warning in category “<b>reg</b>”; see section “Warnings” in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), and subsection “Interpolating registers” and section “Strings” below. Attempting to use an undefined typeface, special character or character class, color, environment, hyphenation language code, or stream generally provokes an error diagnostic.</p>
<p>Identifiers for requests, macros, strings, and diversions share one name space; special characters and character classes another. No other object types do. <br/>
</p> <h2>Control characters</h2>
<p>The formatter recognizes a control character only at the beginning of an input line, or at the beginning of a branch of a control structure request; see section “Control structures” below.</p>
<p>A few requests cause a break implicitly; invoke them with the no-break control character to prevent the break. Break suppression is its sole behavioral distinction. Employing the no-break control character to invoke requests that don't cause breaks is harmless but poor style.</p>
<p>The control character “<b>.</b>” and the no-break control character “<b>'</b>” can be changed with the <b>cc</b> and <b>c2</b> requests, respectively. Within a macro definition, register <b>.br</b> indicates the control character used to call it.</p> <h2>Invoking requests</h2>
<p>A control character is optionally followed by tabs and/or spaces and then an identifier naming a request or macro. The invocation of an unrecognized request is interpreted as a macro call. Defining a macro with the same name as a request replaces the request. Deleting a request name with the <b>rm</b> request makes it unavailable. The <b>als</b> request can alias requests, permitting them to be wrapped or non-destructively replaced. See section “Strings” below. <br/>
</p>
<p>There is no inherent limit on argument length or quantity. Most requests take one or more arguments, and ignore any they do not expect. A request may be separated from its arguments by tabs or spaces, but only spaces can separate an argument from its successor. Only one between arguments is necessary; any excess is ignored. GNU <i>troff</i> does not allow tabs for argument separation. (Plan 9 <i>troff</i> does.) <br/>
</p>
<p>Generally, a space <i>within</i> a request argument is not relevant, not meaningful, or is supported by bespoke provisions, as with the <b>tl</b> request's delimiters. Some requests, like <b>ds</b>, interpret the remainder of the control line as a single argument. See section “Strings” below.</p>
<p>Spaces and tabs immediately after a control character are ignored. Commonly, authors use them to indent the source of documents or macro files.</p> <h2>Calling macros</h2>
<p>If a macro of the desired name does not exist when called, the formatter creates it and assigns it an empty definition. (GNU <i>troff</i> emits a warning in category “<b>mac</b>”. See section “Warnings” in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) Calling an undefined macro <i>does</i> end a macro definition naming it as its end macro (see section “Writing macros” below).</p>
<p>To embed spaces <i>within</i> a macro argument, enclose the argument in neutral double quotes ‘<b>&quot;</b>’. Horizontal motion escape sequences are sometimes a better choice for arguments to be formatted as text.</p>
<p>The foregoing raises the question of how to embed neutral double quotes or backslashes in macro arguments when <i>those</i> characters are desired as literals. In GNU <i>troff</i>, the special character escape sequence <b>\[rs]</b> produces a backslash and <b>\[dq]</b> a neutral double quote.</p>
<p>In GNU <i>troff</i>'s AT&amp;T compatibility mode, these characters remain available as <b>\(rs</b> and <b>\(dq</b>, respectively. AT&amp;T <i>troff</i> did not consistently define these special characters, but its descendants can be made to support them. See <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5). If even that is not feasible, see the “Calling Macros” section of the <i>groff</i> Texinfo manual for the complex macro argument quoting rules of AT&amp;T <i>troff</i>.</p> <h2>Using escape sequences</h2>
<p>Whereas requests must occur on control lines, escape sequences can occur intermixed with text and may appear in arguments to requests, macros, and other escape sequences. An escape sequence is introduced by the escape character, a backslash <b>\</b>. The next character selects the escape's function.</p>
<p>Escape sequences vary in length. Some take an argument, and of those, some have different syntactical forms for a one-character, two-character, or arbitrary-length argument. Others accept <i>only</i> an arbitrary-length argument. In the former scheme, a one-character argument follows the function character immediately, an opening parenthesis “<b>(</b>” introduces a two-character argument (no closing parenthesis is used), and an argument of arbitrary length is enclosed in brackets “<b>[]</b>”. In the latter scheme, the user selects a delimiter character. A few escape sequences are idiosyncratic, and support both of the foregoing conventions (<b>\s</b>), designate their own termination sequence (<b>\?</b>), consume input until the next newline (<b>\!</b>, <b>\&quot;</b>, <b>\#</b>), or support an additional modifier character (<b>\s</b> again, and <b>\n</b>). In no case can an escape sequence parameter contain an unescaped newline.</p>
<p>If the character that follows the escape character does not identify a defined operation, the formatter ignores the escape character. (GNU <i>troff</i> emits a warning in category “<b>escape</b>”. See section “Warnings” in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).)</p>
<p>Escape sequence interpolation is of higher precedence than escape sequence argument interpretation. This rule affords flexibility in using escape sequences to construct parameters to other escape sequences.</p>
<p>The escape character can be interpolated (<b>\e</b>). Requests permit the escape mechanism to be deactivated (<b>eo</b>) and restored, or the escape character changed (<b>ec</b>), and to save and restore it (<b>ecs</b> and <b>ecr</b>).</p> <h2>Delimiters</h2>
<p>Some escape sequences that require parameters use delimiters. The neutral apostrophe <b>'</b> is a popular choice and shown in this document. The neutral double quote <b>&quot;</b> is also commonly seen. Punctuation characters are the best choice (and most portable to other <i>troff</i>s, except for those meaningful in numeric expressions; see below. <br/>
</p>
<p>The following escape sequences are not themselves delimited, and thus are allowed as delimiters: <b>\</b><i>space</i>, <b>\%</b>, <b>\|</b>, <b>\^</b>, <b>\{</b>, <b>\}</b>, <b>\'</b>, <b>\`</b>, <b>\-</b>, <b>\_</b>, <b>\!</b>, <b>\?</b>, <b>\)</b>, <b>\/</b>, <b>\,</b>, <b>\&amp;</b>, <b>\:</b>, <b>\~</b>, <b>\0</b>, <b>\a</b>, <b>\c</b>, <b>\d</b>, <b>\e</b>, <b>\E</b>, <b>\p</b>, <b>\r</b>, <b>\t</b>, and <b>\u</b>. However, we discourage using them this way; they can make the input confusing to read. (The <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1) and <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1) preprocessors use parameterized but non-delimited special character escape sequences <b>\(</b> and <b>\[</b> to bracket portions of their output.) An invalid escape sequence is valid as a delimiter if the character after the escape character would be valid. <br/>
</p>
<p>The escape sequences <b>\D</b>, <b>\h</b>, <b>\H</b>, <b>\l</b>, <b>\L</b>, <b>\N</b>, <b>\R</b>, <b>\s</b>, <b>\S</b>, <b>\v</b>, and <b>\x</b> prohibit delimiters that are meaningful in numeric expressions, because they accept numeric expressions as (or within) their arguments. For consistency, GNU <i>troff</i> prohibits the same delimiters in the argument to the <b>tl</b> request. The “<b>if</b>”, <b>ie</b>, and “<b>while</b>” requests each interpret their first argument as a conditional expression; only characters that are not meaningful as operators in that context can be used as output comparison delimiters. The following inputs are therefore invalid as delimiters in GNU <i>troff</i>.</p> <dl> 
<dt>•</dt> 
<dd>the numerals 0–9 and the decimal point “<b>.</b>”</dd> 
<dt>•</dt> 
<dd>the (single-character) operators <b>+-/*%&lt;&gt;=&amp;:()|</b></dd> 
<dt>•</dt> 
<dd>any escape sequences other than <b>\%</b>, <b>\:</b>, <b>\{</b>, <b>\}</b>, <b>\'</b>, <b>\`</b>, <b>\-</b>, <b>\_</b>, <b>\!</b>, <b>\/</b>, <b>\c</b>, <b>\e</b>, and <b>\p</b></dd>
</dl> <p>Delimiter syntax is flexible (and laborious to describe) primarily for historical reasons; the foregoing restrictions need be kept in mind mainly when using GNU <i>troff</i> in AT&amp;T compatibility mode. Normally, GNU <i>troff</i> keeps track of the nesting depth of escape sequence interpolations, so the only characters you need to avoid using as delimiters are those that appear in the arguments you input, not those that result from interpolation. Typically, <b>'</b> works fine. See section “Implementation differences” in <i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7).</p> <h2>Dummy characters</h2>
<p>As discussed in <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7), the first character on an input line is treated specially. Further, formatting a glyph has many consequences on formatter state (see section “Environments” below). Occasionally, we want to escape this context or embrace some of those consequences without actually rendering a glyph to the output. <b>\&amp;</b> interpolates a dummy character, which is constitutive of output but invisible. Its presence alters the interpretation context of a subsequent input character, and enjoys several applications: preventing the insertion of extra space after an end-of-sentence character, preventing interpretation of a control character at the beginning of an input line, preventing kerning between two glyphs, and permitting the <b>tr</b> request to remap a character to “nothing”. <b>\)</b> works as <b>\&amp;</b> does, except that it does not cancel a pending end-of-sentence state.</p> <h2>Page control</h2>
<p>Discretionary page breaks can prevent the unwanted separation of content. A new page number takes effect during page ejection; see subsection “The implicit page trap” below. The <b>bp</b> request breaks the page, incrementing the page number by one (or setting it per the supplied argument). The <b>ne</b> request forces a page break if insufficient vertical space is available (it asserts “needed” space). <b>sv</b> requires vertical space as <b>ne</b> does, but also <i>saves</i> it for later output by the <b>os</b> request.</p>
<p>The <b>nl</b> register interpolates the vertical drawing position as of the most recently typeset output line. It does not necessarily (and often does not) represent that of the pending output line, because the formatter does not determine the position of its baseline until it is output. Assigning a value to <b>nl</b> sets the vertical drawing position in advance of further modifications to baseline positioning arising from alterations to type size, changes to vertical spacing, or application of extra pre- or post-vertical spacing.</p>
<p>When the formatter starts, the transition to the first page has not yet happened—<b>nl</b> is negative. If you plant a page location trap at vertical position “<b>0</b>” (idiomatically to format a header), you can assign a negative value to <b>nl</b> to spring that trap even if the page has already started (see subsection “Page location traps” below).</p> <h2>Control structures</h2>
<p><i>groff</i> has “if” and “while” control structures like other languages. However, the syntax for grouping multiple input lines in the branches or bodies of these structures is unusual.</p>
<p>They have a common form: the request name is (except for <b>el</b> “else”) followed by a conditional expression <i>cond-expr</i>; the remainder of the line, <i>input</i>, is interpreted as if it were an input line. Any quantity of spaces between arguments to requests serves only to separate them; leading spaces in <i>input</i> are therefore not seen. <i>input</i> effectively <i>cannot</i> be omitted; if <i>cond-expr</i> is true and <i>input</i> is empty, the newline at the end of the control line is interpreted as a blank line (and therefore a blank text line).</p>
<p>It is frequently desirable for a control structure to govern more than one request, macro call, or text line, or combination of the foregoing. The opening and closing brace escape sequences <b>\{</b> and <b>\}</b> perform such grouping. Brace escape sequences outside of control structures have no meaning and produce no output.</p>
<p><b>\{</b> should appear (after optional spaces and tabs) immediately subsequent to the request's conditional expression. <b>\}</b> should appear on a line with other occurrences of itself as necessary to match <b>\{</b> sequences. It can be preceded by a control character, spaces, and tabs. Input after any quantity of <b>\}</b> sequences on the same line is processed only if all the preceding conditions to which they correspond are true. Furthermore, a <b>\}</b> closing the body of a “<b>while</b>” request must be the last such escape sequence on an input line.</p>
<p>GNU <i>troff</i> treats the body of a “<b>while</b>” request similarly to that of a <b>de</b> request (albeit one not read in copy mode), but stores it under an internal name and deletes it when the loop finishes. The operation of a macro containing a “<b>while</b>” request can slow significantly if its body is large. Each time GNU <i>troff</i> interpolates the macro, it parses and stores the “<b>while</b>” body again. An often better solution—and one that is more portable, since AT&amp;T <i>troff</i> lacked the “<b>while</b>” request—is to instead write a recursive macro, which is parsed only once (unless you redefine it). To prevent infinite loops, GNU <i>troff</i> limits the default number of available recursion levels to 1,000 or somewhat less (because things other than macro calls can be on the input stack). You can disable this protective measure, or alter the limit, by setting the <b>slimit</b> register. See section “Debugging” below.</p> <h3>Conditional expressions</h3>
<p>The “<b>if</b>”, <b>ie</b>, and “<b>while</b>” requests test the truth values of numeric expressions. They also support several additional Boolean operators; the members of this expanded class are termed <i>conditional expressions</i>; their truth values are as shown below. <br/>
</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">cond-expr<b>...</b></td> <td><b>...is true if...</b></td> </tr> <tr> <td style="text-align: right;"><b>' s1 ' s2 '</b></td> <td>s1 produces the same formatted output as s2 .</td> </tr> <tr> <td style="text-align: right;"><b>c  g</b></td> <td>a character g is defined.</td> </tr> <tr> <td style="text-align: right;"><b>d  m</b></td> <td>a string, macro, diversion, or request m is defined.</td> </tr> <tr> <td style="text-align: right;"><b>e</b></td> <td>the current page number is even.</td> </tr> <tr> <td style="text-align: right;"><b>F  f</b></td> <td>a font named f is available.</td> </tr> <tr> <td style="text-align: right;"><b>m  c</b></td> <td>a color named c is defined.</td> </tr> <tr> <td style="text-align: right;"><b>n</b></td> <td>the formatter is in nroff mode.</td> </tr> <tr> <td style="text-align: right;"><b>o</b></td> <td>the current page number is odd.</td> </tr> <tr> <td style="text-align: right;"><b>r  n</b></td> <td>a register named n is defined.</td> </tr> <tr> <td style="text-align: right;"><b>S  s</b></td> <td>a font style named s is available.</td> </tr> <tr> <td style="text-align: right;"><b>t</b></td> <td>the formatter is in troff mode.</td> </tr> <tr> <td style="text-align: right;"><b>v</b></td> <td>n/a (historical artifact; always false).</td> </tr>
</table><p>If the first argument to an “<b>if</b>”, <b>ie</b>, or “<b>while</b>” request begins with a non-alphanumeric character apart from “<b>!</b>” (see below) and is not a numeric expression, the formatter performs an <i>output comparison test.</i> Shown first in the table above, the <i>output comparison operator</i> interpolates a true value if formatting its comparands <i>s1</i> and <i>s2</i> produces the same output commands. Other delimiters can be used in place of the neutral apostrophes; see section “Delimiters” above. <i>troff</i> formats <i>s1</i> and <i>s2</i> in separate scratch buffers; after comparison, it discards the resulting data. The resulting glyph properties, including font family, style, size, and slant, must match, but not necessarily the requests and/or escape sequences used to obtain them. Motions must match in orientation and magnitude to within the applicable horizontal or vertical motion quantum of the device, after rounding.</p>
<p>Surround the comparands with <b>\?</b> to avoid formatting them; this causes them to be compared character by character, as with string comparisons in other programming languages. Since GNU <i>troff</i> reads comparands protected with <b>\?</b> in copy mode, they need not be syntactically valid. The escape character is still lexically recognized, however, and consumes the next character.</p>
<p>The above operators can't be combined with most others, but a leading “<b>!</b>”, not followed immediately by spaces or tabs, complements an expression. Spaces and tabs are optional immediately after the “<b>c</b>”, “<b>d</b>”, “<b>F</b>”, “<b>m</b>”, “<b>r</b>”, and “<b>S</b>” operators, but right after “<b>!</b>”, they end the predicate and the conditional evaluates true. (This bizarre behavior maintains compatibility with AT&amp;T <i>troff</i>.)</p>
<p>Conditional operators do not create <i>roff</i> language objects as interpolations with <b>\n</b> and <b>\*</b> escape sequences do.</p> <h2>Syntax reference conventions</h2>
<p>In the following request and escape sequence specifications, most argument names were chosen to be descriptive. GNU <i>troff</i> reads arguments named <i>character-sequence,</i> <i>command,</i> <i>contents,</i> <i>file,</i> and <i>message</i> in copy mode (see section “Copy Mode” below) until the end of the input line. A <i>character-sequence</i> comprises one or more ordinary, special, or indexed characters; spaces; or escape sequences that interpolate only these. We name the remaining arguments for clarity; they are also <i>character-sequences.</i> A neutral double quote ‘<b>&quot;</b>’ can optionally prefix a <i>character-sequence;</i> the formatter discards one if present, permitting initial embedded spaces in the argument. <i>input</i> refers to arbitrary character sequences (up to a newline or delimiter) that GNU <i>troff</i> fully interprets, in contrast to copy mode.</p>
<p>A few denotations are more specific.</p>
 <dl> 
<dt><i>b</i></dt> 
<dd>is a numerical expression evaluated as a Boolean; positive values are true, others false.</dd> 
<dt><i>c</i></dt> 
<dd>denotes a single character—ordinary, special, or indexed.</dd> 
<dt><i>command</i></dt> 
<dd>is an instance of <i>contents</i> (see below) to be passed to the system as a command (potentially with arguments). GNU <i>troff</i> strips a leading neutral double quote, allowing embedded leading spaces.</dd> 
<dt><i>contents</i></dt> 
<dd>is arbitrary input, excluding an unescaped newline, read in copy mode. GNU <i>troff</i> strips a leading neutral double quote, allowing embedded leading spaces.</dd> 
<dt><i>div</i></dt> 
<dd>is a diversion identifier.</dd> 
<dt><i>env</i></dt> 
<dd>is an environment identifier.</dd> 
<dt><i>file</i></dt> 
<dd>is an instance of <i>contents</i> naming a file on the system. GNU <i>troff</i> strips a leading neutral double quote, allowing embedded leading spaces. GNU <i>troff</i> does not accept newlines (line feeds) in file names supplied as arguments to requests.</dd> 
<dt><i>font</i></dt> 
<dd>is a typeface specified as a font identifier, an abstract style, or a mounting position.</dd> 
<dt><i>ident</i></dt> 
<dd>is a valid <i>groff</i> identifier; its use often indicates that the operation creates an object of a type subsequently referred to as <i>mac,</i> <i>reg,</i> <i>str,</i> and so forth.</dd> 
<dt><i>mac</i></dt> 
<dd>is a macro identifier.</dd> 
<dt><i>message</i></dt> 
<dd>is an instance of <i>contents</i> to emit on the standard error stream. GNU <i>troff</i> strips a leading neutral double quote, allowing embedded leading spaces.</dd> 
<dt><i>n</i></dt> 
<dd>is a numeric expression that evaluates to a non-negative integer.</dd> 
<dt><i>±N</i></dt> 
<dd>is a numeric expression with a meaning dependent on its sign; see below.</dd> 
<dt><i>name</i></dt> 
<dd>is a macro, string, or diversion identifier, or the name of a request.</dd> 
<dt><i>npl</i></dt> 
<dd>is a numeric expression constituting a count of subsequent <i>productive</i> input lines; that is, those that directly produce formatted output. Text lines produce output, as do control lines containing requests like “<b>.tl //Page %//</b>” or escape sequences like “<b>\l'1i'</b>”. Macro calls are not themselves productive, but their interpolations can be.</dd> 
<dt><i>reg</i></dt> 
<dd>is a register identifier.</dd> 
<dt><i>str</i></dt> 
<dd>is a string identifier.</dd> 
<dt><i>stream</i></dt> 
<dd>is an output stream identifier.</dd>
</dl> <p>If a numeric expression presented as <i>±N</i> starts with a ‘<b>+</b>’ sign, an increment in the amount of of <i>N</i> is applied to the value applicable to the request or escape sequence. If it starts with a ‘<b>-</b>’ sign, a decrement of magnitude <i>N</i> is applied instead. Without a sign, <i>N</i> replaces any existing value. A <i>roff</i> formatter always interprets a leading minus sign in <i>N</i> as a decrementation operator, not an algebraic sign. To assign a register a negative value or the negated value of another interpolation, you must force the formatter to interpret “<b>-</b>” as a negation or minus, rather than decrementation, operator: enclose the “<b>-</b>” with its operand in parentheses or subtract the expression of interest from zero. If a prior value does not exist—the register was undefined—an increment or decrement applies as if to 0.</p> <h2>Request short reference</h2>
<p>Not all details of request behavior are outlined here. See the <i>groff</i> Texinfo manual or, for features new to GNU <i>troff</i>, <i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7).</p>
<dl> 
<dt><b>.ab</b></dt> 
<dd>Abort the formatter; exit with failure status.</dd> 
<dt><b>.ab </b><i>terminal-message</i></dt> 
<dd>Abort the formatter; write <i>terminal-message</i> to the standard error stream and exit with failure status.</dd> 
<dt><b>.ad</b></dt> 
<dd>Enable output line alignment and adjustment using the mode stored in <b>\n[.j]</b>.</dd> 
<dt><b>.ad </b><i>c</i></dt> 
<dd>Enable output line alignment and adjustment in mode <i>c</i> (<i>c</i>=<b>b</b>,<b>c</b>,<b>l</b>,<b>n</b>,<b>r</b>). Sets <b>\n[.j]</b>.</dd> 
<dt><b>.af </b><i>reg c</i></dt> 
<dd>Assign format <i>c</i> to register <i>reg,</i> where <i>c</i> is “<b>i</b>”, “<b>I</b>”, “<b>a</b>”, “<b>A</b>”, or a sequence of decimal digits whose quantity denotes the minimum width in digits to be used when the register is interpolated. “<b>i</b>” and “<b>a</b>” indicate Roman numerals and basic Latin alphabetics, respectively, in the lettercase specified. The default is <b>0</b>.</dd> 
<dt><b>.aln </b><i>new-register existing-register</i></dt> 
<dd>Create alias (additional name) <i>new-register</i> of <i>existing-register</i>, causing the names to refer to the same stored object. If <i>existing-register</i> is undefined, the formatter ignores the request. GNU <i>troff</i> emits a warning in category “<b>reg</b>”.</dd> 
<dt><b>.als </b><i>new-name existing-name</i></dt> 
<dd>Create alias (additional name) <i>new-name</i> of request, string, macro, or diversion <i>existing-name</i>, causing the names to refer to the same stored object. If <i>existing-name</i> is undefined, the formatter ignores the request. GNU <i>troff</i> emits a warning in category “<b>mac</b>”. If <i>new-name</i> already exists, its definition is lost unless already aliased.</dd> 
<dt><b>.am </b><i>mac</i></dt> 
<dd>Append to macro <i>mac</i> until encountering “<b>..</b>” at the start of a control line in the current conditional block.</dd> 
<dt><b>.am </b><i>mac end-mac</i></dt> 
<dd>Append to macro <i>mac</i> until <i>end-mac</i> is called at the start of a control line in the current conditional block. <i>end-mac</i> can be a request.</dd> 
<dt><b>.am1 </b><i>mac</i></dt> 
<dd>As ”<b>am</b>”, with compatibility mode disabled when the appendment to macro <i>mac</i> is interpreted.</dd> 
<dt><b>.am1 </b><i>mac end-mac</i></dt> 
<dd>As “<b>.am</b> <i>mac</i>”, with compatibility mode disabled when the appendment to macro <i>mac</i> is interpreted.</dd> 
<dt><b>.ami </b><i>str</i></dt> 
<dd>Append to a macro indirectly—its name is in string <i>str</i>—until encountering “<b>..</b>”.</dd> 
<dt><b>.ami </b><i>str end-mac-str</i></dt> 
<dd>Append to a macro indirectly. As ”<b>am</b>”, but <i>str</i> and <i>end-mac-str</i> contain the names of the macro to be appended to, and that whose call ends the appendment, respectively.</dd> 
<dt><b>.ami1 </b><i>str</i></dt> 
<dd>As <b>ami</b>, with compatibility mode disabled when the appendment is interpreted.</dd> 
<dt><b>.ami1 </b><i>str end-mac-str</i></dt> 
<dd>As <b>ami</b>, with compatibility mode disabled when the appendment is interpreted.</dd> 
<dt><b>.as </b><i>ident</i></dt> 
<dd>Create string <i>ident</i> with empty contents; no operation if <i>ident</i> already exists.</dd> 
<dt><b>.as </b><i>str contents</i></dt> 
<dd>Append <i>contents</i> to string <i>str</i>.</dd> 
<dt><b>.as1 </b><i>ident</i></dt> 
<dd>As “<b>.as</b> <i>ident</i>”.</dd> 
<dt><b>.as1 </b><i>str contents</i></dt> 
<dd>As ”<b>as</b>”, with compatibility mode disabled when the appendment to string <i>str</i> is interpreted.</dd> 
<dt><b>.asciify </b><i>div</i></dt> 
<dd>Unformat ordinary characters, spaces, and some escape sequences in diversion <i>div</i>. When transforming a glyph node back into an input sequence that demands expression as a special character escape sequence, GNU <i>troff</i> uses the default escape character.</dd> 
<dt><b>.backtrace</b></dt> 
<dd>Write the state of the input stack to the standard error stream. See the <b>-b</b> option of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1).</dd> 
<dt><b>.bd </b><i>font</i></dt> 
<dd>Stop emboldening font <i>font.</i></dd> 
<dt><b>.bd </b><i>font n</i></dt> 
<dd>Embolden <i>font</i> by overstriking its glyphs offset by <i>n</i>-1 units. See register <b>.b</b>.</dd> 
<dt><b>.bd </b><i>special-font font</i></dt> 
<dd>Stop emboldening <i>special-font</i> when <i>font</i> is selected. <i>special-font</i> must be a font name, not a mounting position.</dd> 
<dt><b>.bd </b><i>special-font font n</i></dt> 
<dd>Embolden <i>special-font,</i> overstriking its glyphs offset by <i>n</i>-1 units when <i>font</i> is selected. See register <b>.b</b>.</dd> 
<dt><b>.blm</b></dt> 
<dd>Unset blank line macro (trap). Restore default handling of blank lines.</dd> 
<dt><b>.blm </b><i>mac</i></dt> 
<dd>Set blank line macro (trap) to <i>mac</i>.</dd> 
<dt><b>.box</b></dt> 
<dd>Stop directing output to current diversion; any pending output line is discarded.</dd> 
<dt><b>.box </b><i>ident</i></dt> 
<dd>Direct output to diversion <i>ident</i>, omitting a partially collected line.</dd> 
<dt><b>.boxa</b></dt> 
<dd>Stop appending output to current diversion; any pending output line is discarded.</dd> 
<dt><b>.boxa </b><i>div</i></dt> 
<dd>Append output to diversion <i>div</i>, omitting a partially collected line.</dd> 
<dt><b>.bp</b></dt> 
<dd>Break page and start a new one.</dd> 
<dt><b>.bp </b><i>±N</i></dt> 
<dd>Break page, starting a new one numbered <i>±N</i>.</dd> 
<dt><b>.br</b></dt> 
<dd>Break output line.</dd> 
<dt><b>.brp</b></dt> 
<dd>Break and force adjustment of the output line per the current adjustment mode.</dd> 
<dt><b>.break</b></dt> 
<dd>Break out of a ”<b>while</b>” loop.</dd> 
<dt><b>.c2</b></dt> 
<dd>Reset no-break control character to “<b>'</b>”.</dd> 
<dt><b>.c2 </b><i>o</i></dt> 
<dd>Recognize ordinary character <i>o</i> as no-break control character.</dd> 
<dt><b>.cc</b></dt> 
<dd>Reset control character to ‘<b>.</b>’.</dd> 
<dt><b>.cc </b><i>o</i></dt> 
<dd>Recognize ordinary character <i>o</i> as the control character.</dd> 
<dt><b>.ce</b></dt> 
<dd>Break, center the output of the next productive input line without filling, and break again.</dd> 
<dt><b>.ce </b><i>npl</i></dt> 
<dd>Break, center the output of the next <i>npl</i> productive input lines without filling, then break again. If <i>npl</i> ≤ 0, stop centering.</dd> 
<dt><b>.cf </b><i>file</i></dt> 
<dd>Break and copy contents of <i>file</i> as “throughput” to GNU <i>troff</i> output (see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)). Each line of <i>file</i> is output as if preceded by <b>\!</b>, but is not interpreted by the formatter. Unsafe request; disabled by default.</dd> 
<dt><b>.cflags </b><i>n c</i>...<i></i></dt> 
<dd>Assign properties encoded by non-negative integer <i>n</i> to each character or class <i>c</i>. Spaces need not separate <i>c</i> arguments.</dd> 
<dt><b>.ch </b><i>mac</i></dt> 
<dd>Unplant page location trap <i>mac</i>.</dd> 
<dt><b>.ch </b><i>mac vertical-position</i></dt> 
<dd>Change page location trap <i>mac</i> planted by <b>wh</b> by moving its location to <i>vertical-position</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.char </b><i>c</i></dt> 
<dd>Define an ordinary, special, or indexed character <i>c</i> as empty.</dd> 
<dt><b>.char </b><i>c contents</i></dt> 
<dd>Define an ordinary, special, or indexed character <i>c</i> as <i>contents.</i></dd> 
<dt><b>.chop </b><i>name</i></dt> 
<dd>Remove the last character from the macro, string, or diversion <i>name.</i></dd> 
<dt><b>.class </b><i>ident c </i>...<i></i></dt> 
<dd>Define a (character) class <i>ident</i> comprising the characters or range expressions <i>c</i>, where each <i>c</i> is an ordinary, special, or indexed character; or a <i>range expression.</i> A class thus defined can then be referred to in a <b>cflags</b> request in lieu of listing all the characters within it.</dd> 
<dt><b>.close </b><i>stream</i></dt> 
<dd>Close <i>stream</i>, making it unavailable for ”<b>write</b>” requests.</dd> 
<dt><b>.color</b></dt> 
<dd>Enable output of color-related device-independent output commands. It is enabled by default.</dd> 
<dt><b>.color </b><i>b</i></dt> 
<dd>Enable or disable output of color-related device-independent output commands per Boolean expression <i>b</i>.</dd> 
<dt><b>.composite </b><i>c</i></dt> 
<dd>Remove composite character mapping for character <i>c.</i></dd> 
<dt><b>.composite </b><i>c1 c2</i></dt> 
<dd>Map character <i>c1</i> to <i>c2</i> when <i>c1</i> is a combining component in a composite character.</dd> 
<dt><b>.continue</b></dt> 
<dd>Skip the remainder of a “<b>while</b>” loop's body, immediately retesting its conditional expression.</dd> 
<dt><b>.cp</b></dt> 
<dd>Enable AT&amp;T <i>troff</i> compatibility mode. It is disabled by default.</dd> 
<dt><b>.cp </b><i>b</i></dt> 
<dd>Enable or disable AT&amp;T <i>troff</i> compatibility mode per Boolean expression <i>b</i>.</dd> 
<dt><b>.cs </b><i>f</i></dt> 
<dd>Disable constant-width glyph spacing mode for font <i>f.</i></dd> 
<dt><b>.cs </b><i>f n</i></dt> 
<dd>Enable constant-width glyph spacing mode for font <i>f</i> at <i>n</i>/36 ems.</dd> 
<dt><b>.cs </b><i>f n p</i></dt> 
<dd>Enable constant-width glyph spacing mode for <i>font</i> at <i>n</i>/36 ems, as if one em equals <i>p</i> scaled points.</dd> 
<dt><b>.cu</b></dt> 
<dd>Continuously underline the output of the next productive input line.</dd> 
<dt><b>.cu </b><i>npl</i></dt> 
<dd>Continuously underline the output of the next <i>npl</i> productive input lines. If <i>npl</i>=0, stop continuously underlining.</dd> 
<dt><b>.da</b></dt> 
<dd>Stop appending output to current diversion.</dd> 
<dt><b>.da </b><i>div</i></dt> 
<dd>Append output to diversion <i>div</i>.</dd> 
<dt><b>.de </b><i>ident</i></dt> 
<dd>Define macro <i>ident</i> until “<b>..</b>” occurs at the start of a control line in the current conditional block.</dd> 
<dt><b>.de </b><i>ident end-mac</i></dt> 
<dd>Define macro <i>ident</i> until <i>end-mac</i> is called at the start of a control line in the current conditional block. <i>end-mac</i> can be a request.</dd> 
<dt><b>.de1 </b><i>ident</i></dt> 
<dd>As <b>de</b>, with compatibility mode disabled when <i>mac</i> is interpreted.</dd> 
<dt><b>.de1 </b><i>ident end-mac</i></dt> 
<dd>As “<b>.de</b> <i>ident end-mac</i>”, with compatibility mode disabled when <i>mac</i> is interpreted.</dd> 
<dt><b>.defcolor </b><i>ident scheme color-component </i>...<i></i></dt> 
<dd>Define a color named <i>ident.</i> <i>scheme</i> identifies a color space and determines the number of required <i>color-component</i>s; it must be one of “<b>rgb</b>” (three components), “<b>cmy</b>” (three), “<b>cmyk</b>” (four), or “<b>gray</b>” (one). “<b>grey</b>” is accepted as a synonym of “<b>gray</b>”. The color components can be encoded as a single hexadecimal value starting with <b>#</b> or <b>##</b>. The former indicates that each component is in the range 0–255 (0–FF), the latter the range 0–65,535 (0–FFFF). Alternatively, each color component can be specified as a decimal fraction in the range 0–1, interpreted using a default scaling unit of “<b>f</b>”, which multiplies its value by 65,536 (but clamps it at 65,535).</dd> 
<dt><b>.dei </b><i>str</i></dt> 
<dd>Define macro indirectly. As <b>de</b>, but interpolate string <i>str</i> to obtain the macro's name.</dd> 
<dt><b>.dei </b><i>str end-mac-str</i></dt> 
<dd>Define macro indirectly. As <b>de</b>, but <i>str</i> and <i>end-mac-str</i> contain the names of the macro to be defined, and that whose call ends the definition, respectively.</dd> 
<dt><b>.dei1 </b><i>str</i></dt> 
<dd>As <b>dei</b>, with compatibility mode disabled when the macro is interpreted.</dd> 
<dt><b>.dei1 </b><i>str end-mac-str</i></dt> 
<dd>As <b>dei</b>, with compatibility mode disabled when the macro is interpreted.</dd> 
<dt><b>.device </b><i>character-sequence</i></dt> 
<dd>Embed <i>character-sequence</i> into GNU <i>troff</i> output as parameters to an “x<b>X”</b> device extension command; see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5). The output driver or other postprocessor interprets <i>character-sequence</i> as it sees fit.</dd> 
<dt><b>.devicem </b><i>name</i></dt> 
<dd>Write contents of macro or string <i>name</i> to <i>troff</i> output as the argument to a device extension command.</dd> 
<dt><b>.di</b></dt> 
<dd>Stop directing output to current diversion.</dd> 
<dt><b>.di </b><i>ident</i></dt> 
<dd>Direct output to diversion <i>ident</i>.</dd> 
<dt><b>.do </b><i>name argument </i>...<i></i></dt> 
<dd>Interpret the string, request, diversion, or macro <i>name</i> (along with any further arguments) with compatibility mode disabled. Compatibility mode is restored (only if it was active) when the interpolation of <i>name</i> is interpreted.</dd> 
<dt><b>.ds </b><i>ident</i></dt> 
<dd>Create empty string named <i>ident</i>.</dd> 
<dt><b>.ds </b><i>ident contents</i></dt> 
<dd>Create a string named <i>ident</i> containing <i>contents.</i></dd> 
<dt><b>.ds1 </b><i>ident</i></dt> 
 
<dt><b>.ds1 </b><i>ident contents</i></dt> 
<dd>As <b>ds</b>, with compatibility mode disabled when the string is interpreted.</dd> 
<dt><b>.dt</b></dt> 
<dd>Clear diversion trap.</dd> 
<dt><b>.dt </b><i>vertical-position mac</i></dt> 
<dd>Set the diversion trap to macro <i>mac</i> at <i>vertical-position</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.ec</b></dt> 
<dd>Recognize <b>\</b> as the escape character.</dd> 
<dt><b>.ec </b><i>o</i></dt> 
<dd>Recognize ordinary character <i>o</i> as the escape character.</dd> 
<dt><b>.ecr</b></dt> 
<dd>Restore escape character saved with <b>ecs</b>.</dd> 
<dt><b>.ecs</b></dt> 
<dd>Save the escape character.</dd> 
<dt><b>.el</b></dt> 
<dd>Interpolate a newline if the conditional expression of the corresponding <b>ie</b> request was false.</dd> 
<dt><b>.el </b><i>input</i></dt> 
<dd>Interpret <i>input</i> as if it were an input line if the conditional expression of the corresponding <b>ie</b> request was false.</dd> 
<dt><b>.em</b></dt> 
<dd>Unset end-of-input macro.</dd> 
<dt><b>.em </b><i>mac</i></dt> 
<dd>Call macro <i>mac</i> after the end of input.</dd> 
<dt><b>.eo</b></dt> 
<dd>Disable the escape mechanism in interpretation mode.</dd> 
<dt><b>.ev</b></dt> 
<dd>Pop environment stack, returning to previous one.</dd> 
<dt><b>.ev </b><i>env</i></dt> 
<dd>Push current environment onto stack and switch to <i>env</i>, creating it if necessary.</dd> 
<dt><b>.evc </b><i>env</i></dt> 
<dd>Copy environment <i>env</i> to the current one.</dd> 
<dt><b>.ex</b></dt> 
<dd>Exit the formatter.</dd> 
<dt><b>.fam</b></dt> 
<dd>Set default font family to previous value.</dd> 
<dt><b>.fam </b><i>name</i></dt> 
<dd>Set default font family to <i>name</i>.</dd> 
<dt><b>.fc</b></dt> 
<dd>Disable field mechanism.</dd> 
<dt><b>.fc </b><i>c</i></dt> 
<dd>Set field delimiter to <i>c</i> and pad glyph to space.</dd> 
<dt><b>.fc </b><i>c1 c2</i></dt> 
<dd>Set field delimiter to <i>c1</i> and pad glyph to <i>c2</i>.</dd> 
<dt><b>.fchar </b><i>c</i></dt> 
<dd>Define fallback character <i>c</i> as empty.</dd> 
<dt><b>.fchar </b><i>c contents</i></dt> 
<dd>Define fallback character <i>c</i> as <i>contents</i>. As <b>char</b>, but while that request hides a glyph with the same name in the selected font, <b>fchar</b> definitions are used only if the font lacks a glyph for <i>c</i>. GNU <i>troff</i> performs this test before searching special fonts.</dd> 
<dt><b>.fcolor</b></dt> 
<dd>Restore previous fill color, or the default if there is none.</dd> 
<dt><b>.fcolor </b><i>col</i></dt> 
<dd>Select <i>col</i> as the fill color.</dd> 
<dt><b>.fi</b></dt> 
<dd>Enable filling of output lines; a pending output line is broken. Sets <b>\n[.u]</b>.</dd> 
<dt><b>.fl</b></dt> 
<dd>Flush any pending output line.</dd> 
<dt><b>.fp </b><i>pos id</i></dt> 
<dd>Mount font with font description file name <i>id</i> at non-negative position <i>pos</i>.</dd> 
<dt><b>.fp </b><i>pos id font-description-file-name</i></dt> 
<dd>Mount font with <i>font-description-file-name</i> as name <i>id</i> at non-negative position <i>pos</i>.</dd> 
<dt><b>.fschar </b><i>f c</i></dt> 
<dd>Define fallback character <i>c</i> specific to font <i>f</i> as empty.</dd> 
<dt><b>.fschar </b><i>f c contents</i></dt> 
<dd>Define fallback character <i>c</i> specific to font <i>f</i> as <i>contents</i>. As <b>char</b>, but GNU <i>troff</i> locates a character defined by <b>fschar</b> after any fonts named as arguments to the <b>fspecial</b> are searched and before those named as arguments to the “<b>special</b>” request.</dd> 
<dt><b>.fspecial </b><i>f</i></dt> 
<dd>Empty the list of fonts treated as special when <i>f</i> is selected.</dd> 
<dt><b>.fspecial </b><i>f s </i>...<i></i></dt> 
<dd>Declare each font <i>s</i> as special only when font <b>f</b> is selected. GNU <i>troff</i> searches fonts specified as arguments to the “<b>special</b>” request after those given as arguments to the <b>fspecial</b> request.</dd> 
<dt><b>.ft</b></dt> 
 
<dt><b>.ft P</b></dt> 
<dd>Select the typeface <i>font.</i> If <i>font</i> is an integer, the formatter interprets it as a mounting position; the font mounted there is selected. If that position refers to an abstract style, GNU <i>troff</i> combines it with the default family (see <b>fam</b> above and <b>\F</b> below) to make a resolved font name. If <i>font</i> is “<b>DESC</b>”, if the mounting position is not an abstract style and no font is mounted there, or the mounting position is negative, GNU <i>troff</i> ignores the request. (It also emits a warning in category “<b>font</b>”, or “<b>range</b>”, as appropriate. See section “Warnings” in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) Also see <b>\f .</b></dd> 
<dt><b>.ftr </b><i>f</i></dt> 
<dd>Remove translation of font named <i>f</i>.</dd> 
<dt><b>.ftr </b><i>f1 f2</i></dt> 
<dd>Translate font name <i>f1</i> to <i>f2</i>.</dd> 
<dt><b>.fzoom </b><i>font </i><b>0</b><i></i><b></b></dt> 
<dd>Stop magnifying <i>font</i>.</dd> 
<dt><b>.fzoom </b><i>font zoom</i></dt> 
<dd>Set magnification of mounted <i>font</i> to <i>zoom</i>, a multiplier of the current type size in thousandths (default: 1000).</dd> 
<dt><b>.gcolor</b></dt> 
<dd>Restore previous stroke color, or the default if there is none.</dd> 
<dt><b>.gcolor </b><i>col</i></dt> 
<dd>Select <i>col</i> as the stroke color.</dd> 
<dt><b>.hc</b></dt> 
<dd>Reset the hyphenation character to <b>\%</b> (the default).</dd> 
<dt><b>.hc </b><i>c</i></dt> 
<dd>Change the hyphenation character to <i>c</i>.</dd> 
<dt><b>.hcode </b><i>dst1 src1 </i>[<i>dst2 src2</i>] ...<i></i></dt> 
<dd>Set the hyphenation code of character <i>dst1</i> to that of <i>src1</i>, and so on.</dd> 
<dt><b>.hla</b></dt> 
<dd>Clear the environment's hyphenation language (disabling automatic hyphenation).</dd> 
<dt><b>.hla </b><i>ident</i></dt> 
<dd>Set the environment's hyphenation language to <i>ident</i>.</dd> 
<dt><b>.hlm</b></dt> 
<dd>Set the consecutive automatically hyphenated line limit to <b>-1</b> (the default), meaning “no limit”.</dd> 
<dt><b>.hlm </b><i>n</i></dt> 
<dd>Set the consecutive automatically hyphenated line limit to to <i>n.</i> A negative value means “no limit”.</dd> 
<dt><b>.hpf </b><i>file</i></dt> 
<dd>Read hyphenation patterns from <i>file</i>.</dd> 
<dt><b>.hpfa </b><i>file</i></dt> 
<dd>Append hyphenation patterns from <i>file</i>.</dd> 
<dt><b>.hpfcode </b><i>a b </i>[<i>c d</i>] ...<i></i></dt> 
<dd><i>Caution:</i> This request will be withdrawn in a future <i>groff</i> release. Use <b>hcode</b> instead.</dd>
<dd>Define mappings for character codes in hyphenation pattern files.</dd></dl>
<dl> 
<dt><b>.hw </b><i>word </i>...<i></i></dt> 
<dd>Define each argument <i>word</i> (comprising ordinary, special, or indexed characters) as a <i>hyphenation exception word</i> such that each occurrence of a hyphen-minus “<b>-</b>” in <i>word</i> indicates a hyphenation point.</dd> 
<dt><b>.hy</b></dt> 
<dd>Set automatic hyphenation mode to the value of the <b>.hydefault</b> register.</dd> 
<dt><b>.hy 0</b></dt> 
<dd>Disable automatic hyphenation; same as <b>.nh</b>.</dd> 
<dt><b>.hy </b><i>mode</i></dt> 
<dd>Set automatic hyphenation mode to <i>mode</i>; see section “Hyphenation” below.</dd> 
<dt><b>.hydefault </b><i>mode</i></dt> 
<dd>Set hyphenation mode default to <i>mode</i>; see section “Hyphenation” below.</dd> 
<dt><b>.hym</b></dt> 
<dd>Set the (right) hyphenation margin to <b>0</b> (the default).</dd> 
<dt><b>.hym </b><i>length</i></dt> 
<dd>Set the (right) hyphenation margin to <i>length</i> (default scaling unit <b>m</b>).</dd> 
<dt><b>.hys</b></dt> 
<dd>Set the hyphenation space to <b>0</b> (the default).</dd> 
<dt><b>.hys </b><i>hyphenation-space</i></dt> 
<dd>Suppress automatic hyphenation in adjustment modes “<b>b</b>” or “<b>n</b>” if that adjustment can be achieved by adding no more than <i>hyphenation-space</i> to each inter-word space (default scaling unit <b>m</b>).</dd> 
<dt><b>.ie </b><i>cond-expr</i></dt> 
<dd>Interpolate a newline if <i>cond-expr</i> is true, otherwise skip to a corresponding <b>el</b> request.</dd> 
<dt><b>.ie </b><i>cond-expr input</i></dt> 
<dd>If <i>cond-expr</i> is true, interpret <i>input</i> as if it were an input line, otherwise skip to a corresponding <b>el</b> request.</dd> 
<dt><b>.if </b><i>cond-expr</i></dt> 
<dd>Interpolate a newline if <i>cond-expr</i> is true.</dd> 
<dt><b>.if </b><i>cond-expr input</i></dt> 
<dd>If <i>cond-expr</i> is true, then interpret <i>input</i> as if it were an input line.</dd> 
<dt><b>.ig</b></dt> 
<dd>Ignore input (except for side effects of <b>\R</b> on auto-incrementing registers) until “<b>..</b>” occurs at the start of a control line in the current conditional block.</dd> 
<dt><b>.ig </b><i>end-mac</i></dt> 
<dd>Ignore input (except for side effects of <b>\R</b> on auto-incrementing registers) until <i>end-mac</i> is called at the start of a control line in the current conditional block. <i>end-mac</i> can be a request.</dd> 
<dt><b>.in</b></dt> 
<dd>Set indentation amount to previous value.</dd> 
<dt><b>.in </b><i>±N</i></dt> 
<dd>Set indentation to <i>±N</i> (default scaling unit <b>m</b>).</dd> 
<dt><b>.it</b></dt> 
<dd>Cancel any pending input line trap.</dd> 
<dt><b>.it </b><i>npl mac</i></dt> 
<dd>Set (or replace) an input line trap in the environment, calling <i>mac</i> after the next <i>npl</i> productive input lines have been read. Lines interrupted with the <b>\c</b> escape sequence are counted separately.</dd> 
<dt><b>.itc</b></dt> 
<dd>Cancel any pending input line trap.</dd> 
<dt><b>.itc </b><i>npl mac</i></dt> 
<dd>As ”<b>it</b>”, but lines interrupted with the <b>\c</b> escape sequence do not apply to the line count.</dd> 
<dt><b>.kern</b></dt> 
<dd>Enable pairwise kerning.</dd> 
<dt><b>.kern </b><i>b</i></dt> 
<dd>Enable or disable pairwise kerning per Boolean expression <i>b</i>.</dd> 
<dt><b>.lc</b></dt> 
<dd>Unset leader repetition character.</dd> 
<dt><b>.lc </b><i>c</i></dt> 
<dd>Set leader repetition character to <i>c</i> (default: “<b>.</b>”).</dd> 
<dt><b>.length </b><i>reg contents</i></dt> 
<dd>Compute the number of characters in <i>contents</i> and store the count in the register <i>reg</i>.</dd> 
<dt><b>.linetabs</b></dt> 
<dd>Activate line-tabs in the environment. It is disabled by default.</dd> 
<dt><b>.linetabs </b><i>b</i></dt> 
<dd>Activate or deactivate line-tabs in the environment per Boolean expression <i>b</i>.</dd> 
<dt><b>.lf </b><i>input-line-number</i></dt> 
<dd>Set the input line number the formatter uses when reporting diagnostics. The argument becomes the input line number of the <i>next</i> line the formatter reads.</dd> 
<dt><b>.lf </b><i>input-line-number character-sequence</i></dt> 
<dd>As <b>lf</b> with one argument, but also update the reported file name to <i>character-sequence</i>.</dd> 
<dt><b>.lg</b></dt> 
<dd>Enable ligature mode <b>1</b>.</dd> 
<dt><b>.lg </b><i>m</i></dt> 
<dd>Set ligature mode to <i>m</i> (<b>0</b> = disable, <b>1</b> = enable, <b>2</b> = enable for two-letter ligatures only).</dd> 
<dt><b>.ll</b></dt> 
<dd>Set line length to previous value. Does not affect a pending output line.</dd> 
<dt><b>.ll </b><i>±N</i></dt> 
<dd>Set line length to <i>±N</i> (default length 6.5<b>i</b>, default scaling unit <b>m</b>). Does not affect a pending output line.</dd> 
<dt><b>.lsm</b></dt> 
<dd>Unset the leading space macro (trap). Restore default handling of lines with leading spaces.</dd> 
<dt><b>.lsm </b><i>mac</i></dt> 
<dd>Set the leading space macro (trap) to <i>mac</i>.</dd> 
<dt><b>.ls</b></dt> 
<dd>Change to the previous value of additional intra-line skip.</dd> 
<dt><b>.ls </b><i>n</i></dt> 
<dd>Set additional intra-line skip value to <i>n</i>, i.e., <i>n</i>-1 blank lines are inserted after each text output line.</dd> 
<dt><b>.lt</b></dt> 
<dd>Set length of title lines to previous value.</dd> 
<dt><b>.lt </b><i>±N</i></dt> 
<dd>Set length of title lines (default length 6.5<b>i</b>, default scaling unit <b>m</b>).</dd> 
<dt><b>.mc</b></dt> 
<dd>Cease writing margin character.</dd> 
<dt><b>.mc </b><i>c</i></dt> 
<dd>Begin writing margin character <i>c</i> to the right of each output line at a distance of 10<b>p</b>.</dd> 
<dt><b>.mc </b><i>c d</i></dt> 
<dd>Begin writing margin character <i>c</i> on each output line at distance <i>d</i> to the right of the right margin (default distance 10<b>p</b>, default scaling unit <b>m</b>).</dd> 
<dt><b>.mk</b></dt> 
<dd>Mark vertical drawing position in an internal register; see <b>.rt</b>.</dd> 
<dt><b>.mk </b><i>reg</i></dt> 
<dd>Mark vertical drawing position in register <i>reg</i>.</dd> 
<dt><b>.mso </b><i>file</i></dt> 
<dd>As ”<b>so</b>”, except that GNU <i>troff</i> searches for the specified <i>file</i> in the same directories as macro files; see <i>GROFF_TMAC_PATH</i> in section “Environment” of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1) and <b>-m</b> in section “Options” of the same page.</dd> 
<dt><b>.msoquiet </b><i>file</i></dt> 
<dd>As <b>mso</b>, but no warning is emitted if <i>file</i> does not exist.</dd> 
<dt><b>.na</b></dt> 
<dd>Disable output line adjustment.</dd> 
<dt><b>.ne</b></dt> 
<dd>Break page if distance to next page location trap is less than one vee.</dd> 
<dt><b>.ne </b><i>d</i></dt> 
<dd>Break page if distance to next page location trap is less than distance <i>d</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.nf</b></dt> 
<dd>Disable filling of output lines; a pending output line is broken. Clears <b>\n[.u]</b>.</dd> 
<dt><b>.nh</b></dt> 
<dd>Disable automatic hyphenation; same as “<b>.hy 0</b>”.</dd> 
<dt><b>.nm</b></dt> 
<dd>Deactivate output line numbering.</dd> 
<dt><b>.nm </b><i>±N</i></dt> 
 
<dt><b>.nm </b><i>±N m</i></dt> 
 
<dt><b>.nm </b><i>±N m s</i></dt> 
 
<dt><b>.nm </b><i>±N m s i</i></dt> 
<dd>Activate output line numbering: number the next output line <i>±N,</i> writing numbers every <i>m</i> lines (default 1), with <i>s</i> numeral widths (<b>\0</b>) between the line number and the output (default 1), and indenting the line number by <i>i</i> numeral widths (default 0).</dd> 
<dt><b>.nn</b></dt> 
<dd>Suppress numbering of the next output line counted by <b>nm</b>.</dd> 
<dt><b>.nn </b><i>n</i></dt> 
<dd>Suppress numbering of the next <i>n</i> output lines counted by <b>nm</b>. If <i>n</i>=0, cancel suppression.</dd> 
<dt><b>.nop</b></dt> 
<dd>Interpolate a newline.</dd> 
<dt><b>.nop </b><i>input</i></dt> 
<dd>Interpret <i>input</i> as if it were an input line.</dd> 
<dt><b>.nr </b><i>reg ±N</i></dt> 
<dd>Define or update register <i>reg</i> with value <i>N</i>.</dd> 
<dt><b>.nr </b><i>reg ±N I</i></dt> 
<dd>Define or update register <i>reg</i> with value <i>N</i> and auto-increment <i>I</i>, which may be any integer.</dd> 
<dt><b>.nroff</b></dt> 
<dd>Make the conditional expressions <b>n</b> true and <b>t</b> false.</dd> 
<dt><b>.ns</b></dt> 
<dd>Enable <i>no-space mode</i>, ignoring <b>.sp</b> requests until a glyph or <b>\D</b> primitive is output. See <b>.rs</b>.</dd> 
<dt><b>.nx</b></dt> 
<dd>Stop processing the input file and read the next, if any.</dd> 
<dt><b>.nx </b><i>file</i></dt> 
<dd>Stop processing the input file and read <i>file</i>.</dd> 
<dt><b>.open </b><i>ident file</i></dt> 
<dd>Open <i>file</i> for writing and associate a stream named <i>ident</i> with it, making it available for ”<b>write</b>” requests. Unsafe request; disabled by default.</dd> 
<dt><b>.opena </b><i>ident file</i></dt> 
<dd>As “<b>open</b>”, but if <i>file</i> already exists, appends to it instead of overwriting it. Unsafe request; disabled by default.</dd> 
<dt><b>.os</b></dt> 
<dd>Output vertical space that was saved by the <b>sv</b> request.</dd> 
<dt><b>.output </b><i>character-sequence</i></dt> 
<dd>Emit <i>character-sequence</i> “transparently” (directly) to <i>troff</i>'s output.</dd> 
<dt><b>.pc</b></dt> 
<dd>Reset page number character to ‘<b>%</b>’.</dd> 
<dt><b>.pc </b><i>c</i></dt> 
<dd>Change the page number character used in titles to <i>c</i>.</dd> 
<dt><b>.pchar </b><i>c </i>...<i></i></dt> 
<dd>Report, to the standard error stream, information about each character (be it ordinary, special, or indexed) or character class <i>c</i>. A character defined by a request (<b>char</b>, <b>fchar</b>, <b>fschar</b>, or <b>schar</b>) reports its contents as a JSON-encoded string, but the output is not otherwise in JSON format.</dd> 
<dt><b>.pcolor</b></dt> 
<dd>Report, to the standard error stream, each defined color name, its color space identifier, and channel value assignments. A device's default stroke and/or fill colors, “default”, are not listed since they are immutable and their details unknown to the formatter.</dd> 
<dt><b>.pcolor </b><i>col </i>...<i></i></dt> 
<dd>Report, to the standard error stream, the name, color space identifier, and channel value assignments of each color <i>col</i>.</dd> 
<dt><b>.pcomposite</b></dt> 
<dd>Report, to the standard error stream, the list of configured composite character mappings. See the “<b>composite</b>” request. The “from” code point is listed first, followed by its “to” mapping.</dd> 
<dt><b>.pev</b></dt> 
<dd>Report the state of the current environment followed by that of all other environments to the standard error stream.</dd> 
<dt><b>.pfp</b></dt> 
<dd>Report, to the standard error stream, the list of occupied font mounting positions. Occupied mounting positions are listed, one per line, in increasing order, followed by the typeface name; if the name corresponds to an abstract style, the entry ends there. Otherwise, the name of the font description file and the font's “internal name” datum, the meaning of which varies by output device, follow.</dd> 
<dt><b>.pftr</b></dt> 
<dd>Report, to the standard error stream, the list of font translations.</dd> 
<dt><b>.phw</b></dt> 
<dd>Report, to the standard error stream, the list of hyphenation exception words associated with the hyphenation language selected by the <b>hla</b> request. A “<b>-</b>” marks each hyphenation point. A word prefixed with “<b>-</b>” is not hyphenated at all. The report suffixes words to which automatic hyphenation applies (meaning those defined in a hyphenation pattern file rather than with the <b>hw</b> request) with a tab and asterisk “<b>*</b>”.</dd> 
<dt><b>.pi </b><i>command</i></dt> 
<dd>Pipe GNU <i>troff</i> output through <i>command</i> (which is read in copy mode) by passing it to <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3). Multiple <b>pi</b> requests construct a multi-stage pipeline in the same order as the formatter encounters the requests. Unsafe request; disabled by default.</dd> 
<dt><b>.pl</b></dt> 
<dd>Set page length to default 11<b>i</b>. The current page length is stored in register <b>.p</b>.</dd> 
<dt><b>.pl </b><i>±N</i></dt> 
<dd>Change page length to <i>±N</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.pline</b></dt> 
<dd>Report, in JSON syntax to the standard error stream, the list of output nodes corresponding to the pending output line. In JSON, a pair of empty brackets “<b>[ ]</b>” represents an empty list. A <i>pending</i> output line has not yet undergone adjustment, and lacks a line number and margin character (all as applicable).</dd> 
<dt><b>.pm</b></dt> 
<dd>Report, to the standard error stream, the names of all defined macros, strings, and diversions and their lengths in characters or nodes.</dd> 
<dt><b>.pm </b><i>name </i>...<i></i></dt> 
<dd>Report, to the standard error stream, the JSON-encoded name and contents of each macro, string, or diversion <i>name</i>.</dd> 
<dt><b>.pn </b><i>±N</i></dt> 
<dd>Set next page number.</dd> 
<dt><b>.pnr</b></dt> 
<dd>Report the names, values, and (as applicable) autoincrement amounts and assigned formats of all defined registers to the standard error stream.</dd> 
<dt><b>.pnr </b><i>reg </i>...<i></i></dt> 
<dd>Report the name and value and, if its type is numeric, the autoincrement amount and assigned format, of each register <i>reg</i> to the standard error stream.</dd> 
<dt><b>.po</b></dt> 
<dd>Change to previous page offset. The current page offset is available in register <b>.o</b>.</dd> 
<dt><b>.po </b><i>±N</i></dt> 
<dd>Alter page offset (default scaling unit <b>m</b>).</dd> 
<dt><b>.ps</b></dt> 
<dd>Restore previous type size.</dd> 
<dt><b>.ps </b><i>±N</i></dt> 
<dd>Set/increase/decrease the type size to/by <i>N</i> scaled points (a non-positive resulting type size is set to 1 u); also see <b>\s[</b><i>±N</i><b>]</b>.</dd> 
<dt><b>.psbb </b><i>postscript-file</i></dt> 
<dd>Retrieve the bounding box of the PostScript image found in <i>postscript-file,</i> which must conform to Adobe's Document Structuring Conventions (DSC). See registers <b>llx</b>, <b>lly</b>, <b>urx</b>, <b>ury</b>.</dd> 
<dt><b>.pso </b><i>command</i></dt> 
<dd>As “<b>so</b>”, except that input comes from the standard output stream of <i>command</i>, which is passed to <i><a href="/docs/linux/man/3-popen/">popen</a></i>(3). Unsafe request; disabled by default.</dd> 
<dt><b>.pstream</b></dt> 
<dd>Report, in JSON syntax to the standard error stream, the list of open streams, including the name of each open stream, the name of the file backing it, and its mode (writing or appending).</dd> 
<dt><b>.pwh</b></dt> 
<dd>Report names and positions of all page location traps to the standard error stream.</dd> 
<dt><b>.pvs</b></dt> 
<dd>Change to previous post-vertical line spacing.</dd> 
<dt><b>.pvs </b><i>±N</i></dt> 
<dd>Change post-vertical line spacing according to <i>±N</i> (default scaling unit <b>p</b>).</dd> 
<dt><b>.rchar </b><i>c</i>...<i></i></dt> 
<dd>Remove definition of each ordinary, special, or indexed character <i>c</i>, undoing the effect of a <b>char</b>, <b>fchar</b>, or <b>schar</b> request. Spaces need not separate <i>c</i> arguments. The character definition removed (if any) is the first encountered in the resolution process documented in section “Using Symbols” of <i>Groff: The GNU Implementation of troff</i>. Glyphs, which are defined by font description files, cannot be removed.</dd> 
<dt><b>.rd</b></dt> 
<dd>Read insertion from standard input stream, ringing terminal bell as prompt.</dd> 
<dt><b>.rd </b><i>terminal-message</i></dt> 
<dd>Read insertion from standard input stream, writing <i>terminal-message</i> to standard error stream as prompt.</dd> 
<dt><b>.return</b></dt> 
<dd>Stop interpreting an interpolated macro, skipping the remainder of its definition.</dd> 
<dt><b>.return </b><i>input</i></dt> 
<dd>As <b>return</b>, but perform the skip twice—once within the macro being interpreted and once in an enclosing macro.</dd> 
<dt><b>.rfschar </b><i>f c</i>...<i></i></dt> 
<dd>Remove each fallback special character <i>c</i> for font <i>f</i>. Spaces need not separate <i>c</i> arguments. See <b>fschar</b>.</dd> 
<dt><b>.rj</b></dt> 
<dd>Break, right-align the output of the next productive input line without filling, then break again.</dd> 
<dt><b>.rj </b><i>npl</i></dt> 
<dd>Break, right-align the output of the next <i>npl</i> productive input lines without filling, then break again. If <i>npl</i> ≤ 0, stop right-aligning.</dd> 
<dt><b>.rm </b><i>name </i>...<i></i></dt> 
<dd>Remove each request, macro, diversion, or string <i>name</i>.</dd> 
<dt><b>.rn </b><i>old new</i></dt> 
<dd>Rename request, macro, diversion, or string <i>old</i> to <i>new</i>.</dd> 
<dt><b>.rnn </b><i>reg1 reg2</i></dt> 
<dd>Rename register <i>reg1</i> to <i>reg2</i>.</dd> 
<dt><b>.rr </b><i>reg </i>...<i></i></dt> 
<dd>Remove each register <i>reg</i>.</dd> 
<dt><b>.rs</b></dt> 
<dd>Restore spacing; disable no-space mode. See <b>.ns</b>.</dd> 
<dt><b>.rt</b></dt> 
<dd>Return <i>(upward only)</i> to vertical position marked by <b>.mk</b> on the current page.</dd> 
<dt><b>.rt </b><i>N</i></dt> 
<dd>Return <i>(upward only)</i> to vertical position <i>N</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.schar </b><i>c</i></dt> 
<dd>Define global fallback character <i>c</i> as empty.</dd> 
<dt><b>.schar </b><i>c contents</i></dt> 
<dd>Define global fallback character <i>c</i> as <i>contents</i>. As <b>char</b>, but GNU <i>troff</i> locates a character defined with <b>schar</b> after any fonts named as arguments to the “<b>special</b>” request and before any mounted special fonts.</dd> 
<dt><b>.shc</b></dt> 
<dd>Reset the soft hyphen character to <b>\[hy]</b>.</dd> 
<dt><b>.shc </b><i>c</i></dt> 
<dd>Set the soft hyphen character to <i>c</i>.</dd> 
<dt><b>.shift</b></dt> 
<dd>Shift macro or string parameters one place <i>n</i> places: argument <i>i</i> becomes argument <i>i</i>-<i>1</i>; argument 1 becomes unavailable.</dd> 
<dt><b>.shift </b><i>n</i></dt> 
<dd>Shift macro or string parameters <i>n</i> places: argument <i>i</i> becomes argument <i>i</i>-<i>n</i>; arguments 1 to <i>n</i> become unavailable.</dd> 
<dt><b>.sizes </b><i>s1 s2 </i>...<i> sn </i>[<b>0</b>]<b></b></dt> 
<dd>Set available type sizes to the list of values or ranges; each <i>s</i>i is interpreted in units of scaled points (<b>s</b>). GNU <i>troff</i> strips a leading neutral double quote from <i>s1</i>; it reads each <i>s</i>i in copy mode.</dd> 
<dt><b>.so </b><i>file</i></dt> 
<dd>Replace the request's control line with the contents of <i>file</i>, “sourcing” it. GNU <i>troff</i> searches for <i>file</i> in any directories specified by <b>-I</b> command-line options, followed by the current working directory. If <i>file</i> does not exist, the formatter ignores the request. (GNU <i>troff</i> emits a warning in category “<b>file</b>”.)</dd> 
<dt><b>.soquiet </b><i>file</i></dt> 
<dd>As ”<b>so</b>”, but no warning is emitted if <i>file</i> does not exist.</dd> 
<dt><b>.sp</b></dt> 
<dd>Break and move the next text baseline down by one vee, or until springing a page location trap. If invoked with the no-break control character, <b>sp</b> moves the text baseline applicable to the entire pending output line.</dd> 
<dt><b>.sp </b><i>vertical-distance</i></dt> 
<dd>As <b>sp</b>, but move by <i>vertical-distance</i> instead of <b>1v</b>. Inside a diversion, the formatter ignores any argument. A negative <i>vertical-distance</i> cannot reduce the position of the text baseline below zero. Applying the boundary-relative measurement operator <b>|</b> operator to <i>vertical-distance,</i> as in “<b>|</b><i>N</i>”, moves to a position relative to the page top for positive <i>N</i>, and the bottom if <i>N</i> is negative.</dd> 
<dt><b>.special</b></dt> 
<dd>Empty the list of special fonts designated by this request when given arguments.</dd> 
<dt><b>.special </b><i>s </i>...<i></i></dt> 
<dd>Declare each font <i>s</i> as special, irrespective of its description file, populating a list that GNU <i>troff</i> searches, in order, to find the glyph demanded. GNU <i>troff</i> searches fonts specified as arguments to the “<b>special</b>” request after those given as arguments to the <b>fspecial</b> request.</dd> 
<dt><b>.spreadwarn</b></dt> 
<dd>Toggle the spread warning on and off (the default) without changing its value.</dd> 
<dt><b>.spreadwarn </b><i>N</i></dt> 
<dd>Emit a <b>break</b> warning if the additional space inserted for each space between words in an adjusted output line is greater than or equal to <i>N</i>. A negative <i>N</i> is treated as 0. The default scaling unit is <b>m</b>. At startup, <b>spreadwarn</b> is inactive and <i>N</i> is 3 m<b>.</b></dd> 
<dt><b>.ss </b><i>n</i></dt> 
<dd>Set minimum inter-word space and supplemental inter-sentence space sizes to <i>n</i> 12ths of the selected font's <b>spacewidth</b> parameter (default: 12).</dd> 
<dt><b>.ss </b><i>n m</i></dt> 
<dd>As “<b>.ss </b><i>n</i>”, but set supplemental inter-sentence space size to <i>m</i> 12ths of the selected font's <b>spacewidth</b> parameter.</dd> 
<dt><b>.stringdown </b><i>str</i></dt> 
<dd>Replace each byte in the string named <i>str</i> with its lowercase version.</dd> 
<dt><b>.stringup </b><i>str</i></dt> 
<dd>Replace each byte in the string named <i>str</i> with its uppercase version.</dd> 
<dt><b>.sty </b><i>pos style</i></dt> 
<dd>Associate abstract <i>style</i> with non-negative font position <i>pos</i>.</dd> 
<dt><b>.substring </b><i>str start </i>[<i>end</i>]<i></i></dt> 
<dd>Replace the string named <i>str</i> with its substring bounded by the indices <i>start</i> and <i>end</i>, inclusive. Negative indices count backward from the end of the string.</dd> 
<dt><b>.sv</b></dt> 
<dd>As <b>ne</b>, but save 1 v<b></b> for output with <b>os</b> request.</dd> 
<dt><b>.sv </b><i>d</i></dt> 
<dd>As <b>ne</b>, but save distance <i>d</i> for later output with <b>os</b> request (default scaling unit <b>v</b>).</dd> 
<dt><b>.sy </b><i>command</i></dt> 
<dd>Execute <i>command</i> (which is read in copy mode) in the operating environment by passing it to <i><a href="/docs/linux/man/3-system/">system</a></i>(3). See register <b>systat</b>. Unsafe request; disabled by default.</dd> 
<dt><b>.ta</b></dt> 
<dd>Clear tab stops.</dd> 
<dt><b>.ta </b><i>n1 n2 </i>...<i> n</i>n<i> </i><b>T</b><i> r1 r2 </i>...<i> r</i>n<i></i></dt> 
<dd>Set tabs at positions <i>n1</i>, <i>n2</i>, ..., <i>n</i>n, then set tabs at <i>n</i>n+<i>m</i>×<i>r</i>n+<i>r1</i> through <i>n</i>n+<i>m</i>×<i>r</i>n+<i>r</i>n, where <i>m</i> increments from 0, 1, 2, ... to the output line length. Each <i>n</i> argument can be prefixed with a “<b>+</b>” to place the tab stop <i>ni</i> at a distance relative to the previous, <i>n</i>(<i>i</i>-1). Each argument <i>ni</i> or <i>ri</i> can be suffixed with a letter to align text within the tab column bounded by tab stops <i>i</i> and <i>i</i>+1; “<b>L</b>” for left-aligned (the default), “<b>C</b>” for centered, and “<b>R</b>” for right-aligned.</dd> 
<dt><b>.tag</b></dt> 
<dd>Reserved for internal use.</dd> 
<dt><b>.taga</b></dt> 
<dd>Reserved for internal use.</dd> 
<dt><b>.tc</b></dt> 
<dd>Unset tab repetition character.</dd> 
<dt><b>.tc </b><i>c</i></dt> 
<dd>Set tab repetition character to <i>c</i> (default: none).</dd> 
<dt><b>.ti </b><i>±N</i></dt> 
<dd>Temporarily indent next output line (default scaling unit <b>m</b>).</dd> 
<dt><b>.tkf </b><i>font s1 n1 s2 n2</i></dt> 
<dd>Enable track kerning for <i>font</i>.</dd> 
<dt><b>.tl </b><i></i><b>'</b><i>left</i><b>'</b><i>center</i><b>'</b><i>right</i><b>'</b><i></i><b></b></dt> 
<dd>Format three-part title.</dd> 
<dt><b>.tm</b></dt> 
<dd>Write a newline to the standard error stream.</dd> 
<dt><b>.tm </b><i>terminal-message</i></dt> 
<dd>Send <i>terminal-message</i>, followed by a newline, to the standard error stream. The formatter reads the argument to the end of the input line in copy mode, but does <i>not</i> remove a leading double quote; contrast <b>.tm1</b>.</dd> 
<dt><b>.tm1</b></dt> 
<dd>As <b>tm</b>.</dd> 
<dt><b>.tm1 </b><i>message</i></dt> 
<dd>As <b>tm</b>, but removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>message</i>, permitting initial embedded spaces in it, and reads it to the end of the input line in copy mode.</dd> 
<dt><b>.tmc</b></dt> 
<dd>No operation.</dd> 
<dt><b>.tmc </b><i>message</i></dt> 
<dd>As <b>tm1</b>, but does not append a newline.</dd> 
<dt><b>.tr </b><i>abcd</i>...<i></i></dt> 
<dd>Translate ordinary or special characters <i>a</i> to <i>b</i>, <i>c</i> to <i>d</i>, and so on prior to output.</dd> 
<dt><b>.trf </b><i>file</i></dt> 
<dd>Break and copy contents of <i>file</i> as “throughput” to GNU <i>troff</i> output (see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)). Unlike <b>cf</b>, characters invalid as input to GNU <i>troff</i> are discarded. If <i>file</i>'s contents do not end with a newline, <b>trf</b> appends one.</dd> 
<dt><b>.trin </b><i>abcd</i>...<i></i></dt> 
<dd>As <b>tr</b>, except that <b>asciify</b> ignores the translation when a diversion is interpolated.</dd> 
<dt><b>.trnt </b><i>abcd</i>...<i></i></dt> 
<dd>As <b>tr</b>, except that translations are suppressed in the argument to <b>\!</b>.</dd> 
<dt><b>.troff</b></dt> 
<dd>Make the conditional expressions <b>t</b> true and <b>n</b> false.</dd> 
<dt><b>.uf </b><i>font</i></dt> 
<dd>Set underline font used by <b>ul</b> to <i>font.</i></dd> 
<dt><b>.ul</b></dt> 
<dd>Underline (italicize in <i>troff</i> mode) the output of the next productive input line.</dd> 
<dt><b>.ul </b><i>npl</i></dt> 
<dd>Underline (italicize in <i>troff</i> mode) the output of the next <i>npl</i> productive input line. If <i>npl</i>=0, stop underlining.</dd> 
<dt><b>.unformat </b><i>div</i></dt> 
<dd>Unformat space characters and tabs in diversion <i>div</i>, preserving font information.</dd> 
<dt><b>.vpt</b></dt> 
<dd>Enable vertical position traps. They are enabled by default.</dd> 
<dt><b>.vpt </b><i>b</i></dt> 
<dd>Enable or disable vertical position traps per Boolean expression <i>b</i>.</dd> 
<dt><b>.vs</b></dt> 
<dd>Change to previous vertical spacing.</dd> 
<dt><b>.vs </b><i>±N</i></dt> 
<dd>Set vertical spacing to <i>±N</i> (default scaling unit <b>p</b>).</dd> 
<dt><b>.warn</b></dt> 
<dd>Enable all warning categories.</dd> 
<dt><b>.warn 0</b></dt> 
<dd>Disable all warning categories.</dd> 
<dt><b>.warn </b><i>n</i></dt> 
<dd>Enable warnings in categories whose codes sum to <i>n</i>; see <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).</dd> 
<dt><b>.warnscale </b><i>scaling-unit</i></dt> 
<dd>Select scaling unit used in certain warnings (one of <b>u</b>, <b>i</b>, <b>c</b>, <b>p</b>, or <b>P</b>; default: <b>i</b>). Ignored on <i>nroff</i>-mode output devices, for which these diagnostics report the vertical page location in lines, and the horizontal page location in ens.</dd> 
<dt><b>.wh </b><i>vertical-position</i></dt> 
<dd>Remove visible page location trap at <i>vertical-position</i> (default scaling unit <b>v</b>).</dd> 
<dt><b>.wh </b><i>vertical-position mac</i></dt> 
<dd>Plant macro <i>mac</i> as page location trap at <i>vertical-position</i> (default scaling unit <b>v</b>), removing any visible trap already there.</dd> 
<dt><b>.while </b><i>cond-expr</i></dt> 
<dd>Interpolate newlines unless and until <i>cond-expr</i> evaluates false.</dd> 
<dt><b>.while </b><i>cond-expr input</i></dt> 
<dd>Repeatedly execute <i>input</i> unless and until <i>cond-expr</i> evaluates false.</dd> 
<dt><b>.write </b><i>stream character-sequence</i></dt> 
<dd>Write <i>character-sequence</i>, a sequence of ordinary characters, spaces, or tabs, to <i>stream</i>, which must previously have been the subject of an “<b>open</b>” (or <b>opena</b>) request, followed by a newline. GNU <i>troff</i> flushes the stream after writing to it.</dd> 
<dt><b>.writec </b><i>stream character-sequence</i></dt> 
<dd>As ”<b>write</b>”, but does not write a newline to the output.</dd> 
<dt><b>.writem </b><i>stream name</i></dt> 
<dd>Write the contents of the macro or string <i>name</i> to <i>stream</i>, which must previously have been the subject of an “<b>open</b>” (or <b>opena</b>) request. GNU <i>troff</i> reads the contents of <i>name</i> in copy mode.</dd>
</dl> <h2>Escape sequence short reference</h2>
<p>The escape sequences <b>\&quot;</b>, <b>\#</b>, <b>\$</b>, <b>\*</b>, <b>\?</b>, <b>\a</b>, <b>\e</b>, <b>\n</b>, <b>\t</b>, <b>\g</b>, <b>\V</b>, and <b>\</b><i>newline</i> are interpreted even in copy mode.</p>
<p>The escape sequences <b>\f</b>, <b>\F</b>, <b>\H</b>, <b>\m</b>, <b>\M</b>, <b>\R</b>, <b>\s</b>, and <b>\S</b> are not tokenized when GNU <i>troff</i> reads its input. <b>\R</b> updates only the formatter's register dictionary, and does not contribute (directly) to output. The others alter the environment (see section “Environments” below). See the “GNU troff Internals” section of the <i>groff</i> Texinfo manual.</p>
<dl> 
<dt><b>\&quot;</b><i></i></dt> 
<dd>Comment; read everything up to the next newline in copy mode and discard it.</dd> 
<dt><b>\#</b><i></i></dt> 
<dd>Whole-line comment; read everything up to and including the next newline in copy mode and discard it.</dd> 
<dt><b>\*</b><i>s</i></dt> 
<dd>Interpolate string with one-character name <i>s</i>.</dd> 
<dt><b>\*(</b><i>st</i></dt> 
<dd>Interpolate string with two-character name <i>st</i>.</dd> 
<dt><b>\*[</b><i>string</i><b>]</b></dt> 
<dd>Interpolate string with name <i>string</i> (of arbitrary length).</dd> 
<dt><b>\*[</b><i>string arg </i>...<i></i><b>]</b></dt> 
<dd>Interpolate string with name <i>string</i> (of arbitrary length), taking <i>arg</i> ... as arguments.</dd> 
<dt><b>\$0</b><i></i></dt> 
<dd>Interpolate name by which currently executing macro was invoked.</dd> 
<dt><b>\$</b><i>n</i></dt> 
<dd>Interpolate macro or string parameter numbered <i>n</i> (1≤<i>n</i>≤9).</dd> 
<dt><b>\$(</b><i>nn</i></dt> 
<dd>Interpolate macro or string parameter numbered <i>nn</i> (01≤<i>nn</i>≤99).</dd> 
<dt><b>\$[</b><i>nnn</i><b>]</b></dt> 
<dd>Interpolate macro or string parameter numbered <i>nnn</i> (<i>nnn</i>≥1).</dd> 
<dt><b>\$*</b><i></i></dt> 
<dd>Interpolate catenation of all macro or string parameters, separated by spaces.</dd> 
<dt><b>\$@</b><i></i></dt> 
<dd>Interpolate catenation of all macro or string parameters, with each surrounded by double quotes and separated by spaces.</dd> 
<dt><b>\$^</b><i></i></dt> 
<dd>Interpolate catenation of all macro or string parameters as if they were arguments to the <b>ds</b> request.</dd> 
<dt><b>\'</b><i></i></dt> 
<dd>is a synonym for <b>\[aa]</b>, the acute accent special character.</dd> 
<dt><b>\`</b><i></i></dt> 
<dd>is a synonym for <b>\[ga]</b>, the grave accent special character.</dd> 
<dt><b>\-</b><i></i></dt> 
<dd>is a synonym for <b>\[-]</b>, the minus sign special character.</dd> 
<dt><b>\_</b><i></i></dt> 
<dd>is a synonym for <b>\[ul]</b>, the underrule special character.</dd> 
<dt><b>\%</b><i></i></dt> 
<dd>Mark a hyphenation point within a word. At the beginning of a word, prevent it from being otherwise hyphenated.</dd> 
<dt><b>\!</b><i>character-sequence</i></dt> 
<dd><i>Transparently</i> embed <i>character-sequence</i>, up to and including the end of the line, into the current diversion, requests, macro calls, and escape sequences when reading them into a diversion. Doing so prevents them from taking effect until the diverted text is actually output.</dd> 
<dt><b>\?</b><i>character-sequence</i><b>\?</b></dt> 
<dd>Transparently embed <i>character-sequence</i>, up to its own next occurrence on the input line, into a diversion, or unformatted as an output comparand in a conditional expression. Ignored in the top-level diversion.</dd> 
<dt><b>\</b><i>space</i><i></i></dt> 
<dd>Move right one inter-word space.</dd> 
<dt><b>\~</b><i></i></dt> 
<dd>Insert an unbreakable, adjustable space.</dd> 
<dt><b>\0</b><i></i></dt> 
<dd>Move right by the width of a numeral in the current font.</dd> 
<dt><b>\|</b><i></i></dt> 
<dd>Move one-sixth em to the right on typesetters.</dd> 
<dt><b>\^</b><i></i></dt> 
<dd>Move one-twelfth em to the right on typesetters.</dd> 
<dt><b>\&amp;</b><i></i></dt> 
<dd>Interpolate a dummy character.</dd> 
<dt><b>\)</b><i></i></dt> 
<dd>Interpolate a dummy character that is transparent to end-of-sentence recognition.</dd> 
<dt><b>\/</b><i></i></dt> 
<dd>Apply italic correction. Use between an immediately adjacent oblique glyph on the left and an upright glyph on the right.</dd> 
<dt><b>\,</b><i></i></dt> 
<dd>Apply left italic correction. Use between an immediately adjacent upright glyph on the left and an oblique glyph on the right.</dd> 
<dt><b>\:</b><i></i></dt> 
<dd>Non-printing break point (similar to <b>\%</b>, but never produces a hyphen glyph).</dd> 
<dt><b>\</b><i>newline</i></dt> 
<dd>Continue current input line on the next.</dd> 
<dt><b>\{</b><i></i></dt> 
<dd>Begin conditional input.</dd> 
<dt><b>\}</b><i></i></dt> 
<dd>End conditional input.</dd> 
<dt><b>\(</b><i>sc</i></dt> 
<dd>Interpolate glyph of special character with two-character identifier <i>sc</i>.</dd> 
<dt><b>\[</b><i>spchar</i><b>]</b></dt> 
<dd>Interpolate glyph of special character with identifier <i>spchar</i> (of arbitrary length).</dd> 
<dt><b>\[</b><i>base-char comp </i>...<i></i><b>]</b><i></i></dt> 
<dd>Interpolate composite glyph constructed from <i>base-char</i> and each component <i>comp</i>.</dd> 
<dt><b>\[</b><i></i><b>char</b><i>nnn</i><b></b><b>]</b><b></b></dt> 
<dd>Interpolate glyph of eight-bit encoded character <i>nnn</i>, where 0≤<i>nnn</i>≤255.</dd> 
<dt><b>\[</b><i></i><b>u</b><i>nnnn</i>[<i>n</i>[<i>n</i>]]<i></i><b>]</b><i></i></dt> 
<dd>Interpolate glyph of Unicode character with code point <i>nnnn</i>[<i>n</i>[<i>n</i>]] in uppercase hexadecimal.</dd> 
<dt><b>\[</b><i></i><b>u</b><i>base-char</i>[<i></i><b>_</b><i>combining-component</i>]...<i></i><b>]</b><i></i></dt> 
<dd>Interpolate composite glyph from Unicode character <i>base-char</i> and <i>combining-components</i>.</dd> 
<dt><b>\a</b><i></i></dt> 
<dd>Interpolate a leader in copy mode.</dd> 
<dt><b>\A'</b><i>input</i><b>'</b></dt> 
<dd>Interpolate 1 if <i>input</i> is a valid identifier, and 0 otherwise. Because GNU <i>troff</i> ignores any input character with an invalid code when reading it, invalid identifiers are empty or contain spaces, tabs, newlines, or escape sequences that interpolate something other than a sequence of ordinary characters.</dd> 
<dt><b>\b'</b><i>string</i><b>'</b></dt> 
<dd>Build bracket: pile a sequence of glyphs corresponding to each character in <i>string</i> vertically, and center it vertically on the output line.</dd> 
<dt><b>\B'</b><i>input</i><b>'</b></dt> 
<dd>Interpolate 1 if <i>input</i> is a valid numeric expression, and 0 otherwise.</dd> 
<dt><b>\c</b><i></i></dt> 
<dd>Continue output line at next input line.</dd> 
<dt><b>\C'</b><i>glyph</i><b>'</b></dt> 
<dd>As <b>\[</b><i>glyph</i><b>]</b>, but compatible with other <i>troff</i> implementations.</dd> 
<dt><b>\d</b><i></i></dt> 
<dd>Move downward ½ em on typesetters.</dd> 
<dt><b>\D'</b><i>drawing-command</i><b>'</b></dt> 
<dd>See subsection “Drawing commands” below.</dd> 
<dt><b>\e</b><i></i></dt> 
<dd>Interpolate the escape character.</dd> 
<dt><b>\E</b><i></i></dt> 
<dd>As <b>\e</b>, but not interpreted in copy mode.</dd> 
<dt><b>\fP</b><i></i></dt> 
<dd>Select previous font mounting position (abstract style or font); same as “<b>.ft</b>” or “<b>.ft P</b>”.</dd> 
<dt><b>\f</b><i>F</i></dt> 
<dd>Select font mounting position, abstract style, or font with one-character name or one-digit position <i>F</i>. <i>F</i> cannot be <b>P</b>.</dd> 
<dt><b>\f(</b><i>ft</i></dt> 
<dd>Select font mounting position, abstract style, or font with two-character name or two-digit position <i>ft</i>.</dd> 
<dt><b>\f[</b><i>font</i><b>]</b></dt> 
<dd>Select font mounting position, abstract style, or font with arbitrarily long name or position <i>font</i>. <i>font</i> cannot be <b>P</b>.</dd> 
<dt><b>\f[</b><i></i><b>]</b></dt> 
<dd>Select previous font mounting position (abstract style or font).</dd> 
<dt><b>\F</b><i>f</i></dt> 
<dd>Set default font family to that with one-character name <i>f</i>.</dd> 
<dt><b>\F(</b><i>fm</i></dt> 
<dd>Set default font family to that with two-character name <i>fm</i>.</dd> 
<dt><b>\F[</b><i>fam</i><b>]</b></dt> 
<dd>Set default font family to that with arbitrarily long name <i>fam</i>.</dd> 
<dt><b>\F[</b><i></i><b>]</b></dt> 
<dd>Set default font family to previous value.</dd> 
<dt><b>\g</b><i>r</i></dt> 
<dd>Interpolate format of register with one-character name <i>r</i>.</dd> 
<dt><b>\g(</b><i>rg</i></dt> 
<dd>Interpolate format of register with two-character name <i>rg</i>.</dd> 
<dt><b>\g[</b><i>reg</i><b>]</b></dt> 
<dd>Interpolate format of register with arbitrarily long name <i>reg</i>.</dd> 
<dt><b>\h'</b><i>N</i><b>'</b></dt> 
<dd>Horizontally move the drawing position by <i>N</i> ems (or specified units); <b>|</b> may be used. Positive motion is rightward.</dd> 
<dt><b>\H'</b><i>N</i><b>'</b></dt> 
<dd>Set (increment, decrement) the height of the current font, but not its width. If <i>N</i> is zero, the formatter uses the font's inherent height for its type size default scaling unit <b>z</b>).</dd> 
<dt><b>\k</b><i>r</i></dt> 
<dd>Store the horizontal drawing position, relative to that corresponding to the start of the input line (ignoring page offset and indentation), in register name <i>r</i>.</dd> 
<dt><b>\k(</b><i>rg</i></dt> 
<dd>Store the horizontal drawing position, relative to that corresponding to the start of the input line (ignoring page offset and indentation), in register name <i>rg</i>.</dd> 
<dt><b>\k[</b><i>reg</i><b>]</b></dt> 
<dd>Store the horizontal drawing position, relative to that corresponding to the start of the input line (ignoring page offset and indentation), in register name <i>reg</i>.</dd> 
<dt><b>\l'</b><i>N</i>[<i>c</i>]<i></i><b>'</b><i></i></dt> 
<dd>Draw horizontal line of length <i>N</i> with character <i>c</i> (default: <b>\[ru]</b>; default scaling unit <b>m</b>).</dd> 
<dt><b>\L'</b><i>N</i>[<i>c</i>]<i></i><b>'</b><i></i></dt> 
<dd>Draw vertical line of length <i>N</i> with character <i>c</i> (default: <b>\[br]</b>; default scaling unit <b>v</b>).</dd> 
<dt><b>\m</b><i>c</i></dt> 
<dd>Select stroke color with one-character name <i>c</i>.</dd> 
<dt><b>\m(</b><i>cl</i></dt> 
<dd>Select stroke color with two-character name <i>cl</i>.</dd> 
<dt><b>\m[</b><i>color</i><b>]</b></dt> 
<dd>Select stroke color with arbitrarily long name <i>color</i>.</dd> 
<dt><b>\m[</b><i></i><b>]</b></dt> 
<dd>Restore previous stroke color.</dd> 
<dt><b>\M</b><i>c</i></dt> 
<dd>Select fill color with one-character name <i>c</i>.</dd> 
<dt><b>\M(</b><i>cl</i></dt> 
<dd>Select fill color with two-character name <i>cl</i>.</dd> 
<dt><b>\M[</b><i>color</i><b>]</b></dt> 
<dd>Select fill color with arbitrarily long name <i>color</i>.</dd> 
<dt><b>\M[</b><i></i><b>]</b></dt> 
<dd>Restore previous fill color.</dd> 
<dt><b>\n</b><i>r</i></dt> 
<dd>Interpolate value of register with one-character name <i>r</i>.</dd> 
<dt><b>\n(</b><i>rg</i></dt> 
<dd>Interpolate value of register with two-character name <i>rg</i>.</dd> 
<dt><b>\n[</b><i>reg</i><b>]</b></dt> 
<dd>Interpolate value of register with arbitrarily long name <i>reg</i>.</dd> 
<dt><b>\N'</b><i>n</i><b>'</b></dt> 
<dd>Format indexed character numbered <i>n</i> in the current font.</dd> 
<dt><b>\o'</b><i>abc</i>...<i></i><b>'</b></dt> 
<dd>Overstrike centered glyphs of characters <i>a</i>, <i>b</i>, <i>c</i>, and so on.</dd> 
<dt><b>\O0</b><i></i></dt> 
<dd>At the outermost suppression level, disable emission of glyphs and geometric objects to the output driver.</dd> 
<dt><b>\O1</b><i></i></dt> 
<dd>At the outermost suppression level, enable emission of glyphs and geometric objects to the output driver.</dd> 
<dt><b>\O2</b><i></i></dt> 
<dd>At the outermost suppression level, enable glyph and geometric primitive emission to the output driver and write to the standard error stream the page number, four bounding box registers enclosing glyphs written since the previous <b>\O</b> escape sequence, the page offset, line length, image file name (if any), horizontal and vertical device motion quanta, and input file name.</dd> 
<dt><b>\O3</b><i></i></dt> 
<dd>Begin a nested suppression level.</dd> 
<dt><b>\O4</b><i></i></dt> 
<dd>End a nested suppression level.</dd> 
<dt><b>\O[</b><i></i><b>5</b><i>Pfile</i><b></b><b>]</b><b></b></dt> 
<dd>At the outermost suppression level, write the name <i>file</i> to the standard error stream at position <i>P</i>, which must be one of <b>l</b>, <b>r</b>, <b>c</b>, or <b>i</b>.</dd> 
<dt><b>\p</b><i></i></dt> 
<dd>Break output line at next word boundary; adjust if applicable.</dd> 
<dt><b>\r</b><i></i></dt> 
<dd>Move “in reverse” (upward) 1 em.</dd> 
<dt><b>\R'</b><i>name ±N</i><b>'</b></dt> 
<dd>Set, increment, or decrement register <i>name</i> by <i>N</i>.</dd> 
<dt><b>\s</b><i>±N</i></dt> 
<dd>Set/increase/decrease the type size to/by <i>N</i> scaled points. <i>N</i> must be a single digit. If <i>n</i> is an unsigned “0”, restore the previous size. (In compatibility mode only, a non-zero <i>N</i> must be in the range 4–39.) Otherwise, as <b>ps</b> request.</dd> 
<dt><b>\s(</b><i>±N</i></dt> 
 
<dt><b>\s</b><i>±</i><b>(</b><i>N</i></dt> 
<dd>Set/increase/decrease the type size to/by <i>N</i> scaled points; <i>N</i> is a two-digit number ≥1. If <i>n</i> is an unsigned “00”, restore the previous size. Otherwise, as <b>ps</b> request.</dd> 
<dt><b>\s[</b><i>±N</i><b>]</b></dt> 
 
<dt><b>\s</b><i>±</i><b>[</b><i>N</i><b>]</b></dt> 
 
<dt><b>\s'</b><i>±N</i><b>'</b></dt> 
 
<dt><b>\s</b><i>±</i><b>'</b><i>N</i><b>'</b></dt> 
<dd>Set/increase/decrease the type size to/by <i>N</i> scaled points. If <i>n</i> is an unsigned “0” (with any number of leading zeroes), restore the previous size. Otherwise, as <b>ps</b> request.</dd> 
<dt><b>\S'</b><i>N</i><b>'</b></dt> 
<dd>Slant the glyphs of the currently selected font by @var{N} degrees. Positive values slant in the direction of text flow. Only integer values are possible.</dd> 
<dt><b>\t</b><i></i></dt> 
<dd>Interpolate a tab in copy mode.</dd> 
<dt><b>\u</b><i></i></dt> 
<dd>Move upward ½ em on typesetters.</dd> 
<dt><b>\v'</b><i>N</i><b>'</b></dt> 
<dd>Vertically move the drawing position by <i>N</i> vees (or specified units); <b>|</b> may be used. Positive motion is downward.</dd> 
<dt><b>\V</b><i>e</i></dt> 
<dd>Interpolate value of system environment variable with one-character name <i>e</i> as returned by <i><a href="/docs/linux/man/3-getenv/">getenv</a></i>(3).</dd> 
<dt><b>\V(</b><i>ev</i></dt> 
<dd>Interpolate value of system environment variable with two-character name <i>ev</i> as returned by <i><a href="/docs/linux/man/3-getenv/">getenv</a></i>(3).</dd> 
<dt><b>\V[</b><i>env</i><b>]</b></dt> 
<dd>Interpolate value of system environment variable with arbitrarily long name <i>env</i> as returned by <i><a href="/docs/linux/man/3-getenv/">getenv</a></i>(3).</dd> 
<dt><b>\w'</b><i>input</i><b>'</b></dt> 
<dd>Interpolate the width of <i>input</i>, as interpreted, in basic units. This escape sequence allows several properties of formatted output to be measured without writing it out. The formatter processes <i>input</i> in a dummy environment: this means that font and type size changes, for example, may occur within it without affecting subsequent output.</dd> 
<dt><b>\x'</b><i>N</i><b>'</b></dt> 
<dd>Increase vertical spacing of pending output line by <i>N</i> vees (or specified units; negative before, positive after).</dd> 
<dt><b>\X'</b><i>character-sequence</i><b>'</b></dt> 
<dd>Write <i>character-sequence</i> to <i>troff</i> output as a device extension command. The <i>groff</i> special character repertoire is unknown to output drivers outside of glyphs named in a device's fonts, and even then they may not possess complete coverage of the names documented in <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7). Further, escape sequences that produce horizontal or vertical motions, hyphenation breaks, or that are dummy characters may appear in strings or be converted to nodes, particularly in diversions. These are not representable when interpolated directly into device-independent output, as might be done when writing out tag names for PDF bookmarks, which can appear in a viewer's navigation pane. <p>So that documents or macro packages do not have to laboriously “sanitize” strings destined for interpolation in device extension commands, this escape sequence performs certain transformations on its argument. For these transformations, character translations and definitions are ignored.</p> <p>GNU <i>troff</i> converts several ordinary characters that typeset as non-basic Latin code points to code points outside that range so that they are used consistently whether they are formatted as glyphs or used in a device control command argument. These ordinary characters are “<b>'</b>”, “<b>-</b>”, “<b>^</b>”, “<b>`</b>”, and “<b>~</b>”; others are written as-is.</p> <p>Special characters that typeset as Unicode basic Latin characters are translated to basic Latin characters accordingly. So that any Unicode code point can be represented in device extension commands, for example in an author's name in document metadata or as a usefully named bookmark or hyperlink anchor, GNU <i>troff</i> maps other special characters to Unicode special character notation. Special characters without a Unicode representation, and escape sequences that do not interpolate a sequence of ordinary and/or special characters, produce warnings in category “<b>char</b>”.</p> </dd> 
<dt><b>\Y</b><i>n</i></dt> 
<dd>Write contents of macro or string <i>n</i> to <i>troff</i> output as a device extension command.</dd> 
<dt><b>\Y(</b><i>nm</i></dt> 
<dd>Write contents of macro or string <i>nm</i> to <i>troff</i> output as a device extension command.</dd> 
<dt><b>\Y[</b><i>name</i><b>]</b></dt> 
<dd>Write contents of macro or string <i>name</i> to <i>troff</i> output as a device extension command.</dd> 
<dt><b>\z</b><i>c</i></dt> 
<dd>Format character <i>c</i> with zero width—without advancing the drawing position.</dd> 
<dt><b>\Z'</b><i>input</i><b>'</b></dt> 
<dd>Save the drawing position, format <i>input</i>, then restore it. GNU <i>troff</i> ignores tabs and leaders in <i>input</i> with an error diagnostic.</dd>
</dl> <h3>Drawing commands</h3>
<p>Drawing commands direct the output device to render geometrical objects rather than glyphs. Specific devices may support only a subset, or may feature additional ones; consult the man page for the output driver in use. Terminals in particular implement almost none.</p>
<p>Rendering starts at the drawing position; when finished, the drawing position is left at the rightmost point of the object, even for closed figures, except where noted. GNU <i>troff</i> draws stroked (outlined) objects with the stroke color, and shades filled ones with the fill color. See section “Colors” above. Coordinates <i>h</i> and <i>v</i> are horizontal and vertical motions relative to the drawing position or previous point in the command. The default scaling unit for horizontal measurements (and diameters of circles) is <b>m</b>; for vertical ones, <b>v</b>.</p>
<p>Circles, ellipses, and polygons can be drawn stroked or filled. These are independent properties; if you want a filled, stroked figure, you must draw the same figure twice using each drawing command. A filled figure is always smaller than an outlined one because the former is drawn only within its defined area, whereas strokes have a line thickness (set with <b>\D't'</b>).</p>
<dl> 
<dt><b>\D'~ </b><i>h1 v1</i><b> </b>... <i>hn vn</i><b>'</b></dt> 
<dd>Draw B-spline to each point in sequence, leaving drawing position at (<i>hn</i>, <i>vn</i>).</dd> 
<dt><b>\D'a </b><i>hc vc h v</i><b>'</b></dt> 
<dd>Draw circular arc centered at (<i>hc</i>, <i>vc</i>) counterclockwise from the drawing position to a point (<i>h</i>, <i>v</i>) relative to the center. (<i>hc</i>, <i>vc</i>) is adjusted to the point nearest the perpendicular bisector of the arc's chord.</dd> 
<dt><b>\D'c </b><i>d</i><b>'</b></dt> 
<dd>Draw circle of diameter <i>d</i> with its leftmost point at the drawing position.</dd> 
<dt><b>\D'C </b><i>d</i><b>'</b></dt> 
<dd>As <b>\D'C'</b>, but the circle is filled.</dd> 
<dt><b>\D'e </b><i>h v</i><b>'</b></dt> 
<dd>Draw ellipse of width <i>h</i> and height <i>v</i> with its leftmost point at the drawing position.</dd> 
<dt><b>\D'E </b><i>h v</i><b>'</b></dt> 
<dd>As <b>\D'e'</b>, but the ellipse is filled.</dd> 
<dt><b>\D'l </b><i>h v</i><b>'</b></dt> 
<dd>Draw line from the drawing position to (<i>h</i>, <i>v</i>).</dd> 
<dt><b>\D'p </b><i>h1 v1</i><b> </b>... <i>hn vn</i><b>'</b></dt> 
<dd>Draw polygon with vertices at the drawing position and each point in sequence. GNU <i>troff</i> closes the polygon by drawing a line from (<i>hn</i>, <i>vn</i>) back to the initial drawing position. Afterward, the drawing position is left at (<i>hn</i>, <i>vn</i>).</dd> 
<dt><b>\D'P </b><i>h1 v1</i><b> </b>... <i>hn vn</i><b>'</b></dt> 
<dd>As <b>\D'p'</b>, but the polygon is filled.</dd> 
<dt><b>\D't </b><i>n</i><b>'</b></dt> 
<dd>Set stroke thickness of geometric objects to to <i>n</i> basic units. A zero <i>n</i> selects the minimum supported thickness. A negative <i>n</i> selects a thickness proportional to the type size; this is the default.</dd>
</dl> <h2>Strings</h2>
<p><i>groff</i> supports strings primarily for user convenience. Conventionally, if one would define a macro only to interpolate a small amount of text, without invoking requests or calling any other macros, one defines a string instead. Only one string is predefined by the language.</p>
<dl> 
<dt>\*[<b>.T</b>]</dt> 
<dd>Contains the name of the output device (for example, “<b>utf8</b>” or “<b>pdf</b>”<b>).</b></dd>
</dl>
<p>The <b>ds</b> request creates a string with a specified name and contents. If the identifier named by <b>ds</b> already exists as an alias, the target of the alias is redefined. If <b>ds</b> is invoked with only one argument, the named string becomes empty. The formatter removes a leading neutral double quote ‘<b>&quot;</b>’ from <i>contents</i> to permit the embedding of leading spaces. It interprets any other ‘<b>&quot;</b>’ literally, but the wise author uses the special character escape sequence <b>\[dq]</b> instead if the string might be interpolated as part of a macro argument; see section “Calling macros” above.</p>
<p>The <b>\*</b> escape sequence dereferences a string's name, interpolating its contents. If the name does not exist, the formatter defines it as empty, interpolates nothing, and emits a warning in category “<b>mac</b>”. See section “Warnings” in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1). The bracketed interpolation form accepts arguments that are handled as macro arguments are; see section “Calling macros” above. In contrast to macro calls, an argument containing a closing bracket <b>]</b> must be enclosed in double quotes. When defining strings, argument interpolations must be escaped if they are to reference parameters from the calling context; see section “Parameters” below. Any non-initial neutral double quote <b>&quot;</b> is interpreted literally, but it is wise to use the special character escape sequence <b>\[dq]</b> instead if the string might be interpolated as part of a macro argument; see section “Calling macros” above. Strings are not limited to a single input line of text. <b>\</b><i>newline</i> works just as it does elsewhere. The resulting string is stored <i>without</i> the newlines. When filling is disabled, care is required to avoid overrunning the line length when interpolating strings. Conversely, when filling is enabled, it is not necessary to append <b>\c</b> to a string interpolation to prevent a break afterward, as might be required in a macro argument. Nor does a string require use of the GNU <i>troff</i> <b>chop</b> request to excise a trailing newline as is often done with diversions. It is not possible to embed a newline in a string that will be interpreted as such when the string is interpolated. To achieve that effect, use <b>\*</b> to interpolate a macro instead; see section “Punning names” below.</p>
<p>The “<b>as</b>” request is similar to <b>ds</b> but appends to a string instead of redefining it. If “<b>as</b>” is invoked with only one argument, no operation is performed (beyond dereferencing the string).</p>
<p>Because strings are similar to macros, they too can be defined to suppress AT&amp;T <i>troff</i> compatibility mode enablement when interpolated; see section “Compatibility mode” below. The <b>ds1</b> request defines a string that suspends compatibility mode when the string is later interpolated. <b>as1</b> is likewise similar to “<b>as</b>”, with compatibility mode suspended when the appended portion of the string is later interpolated.</p>
<p><i>Caution:</i> These requests treat the remainder of the input line as their second argument, including any spaces, up to a newline or comment escape sequence. Ending string definitions (and appendments) with a comment, even an empty one, prevents unwanted space from creeping into them during source document maintenance. This rule and suggestion also applies to the second argument of the “<b>length</b>” request, to requests that define characters (<b>char</b>, <b>fchar</b>, <b>fschar</b>, and <b>schar</b>), and to the file name or command arguments of the <b>cf</b>, <b>hpf</b>, <b>hpfa</b>, <b>mso</b>, <b>msoquiet</b>, <b>nx</b>, “<b>open</b>”, <b>opena</b>, <b>pi</b>, <b>pso</b>, “<b>so</b>”, <b>soquiet</b>, and <b>trf</b> requests. <br/>
</p>
<p>Several requests exist to perform rudimentary string operations. Strings can be queried (<b>length</b>) and modified (<b>chop</b>, <b>substring</b>, <b>stringup</b>, <b>stringdown</b>), and their names can be manipulated through renaming, removal, and aliasing (<b>rn</b>, <b>rm</b>, <b>als).</b> <br/>
</p>
<p>Redefinitions and appendments “write through” request, macro, string, and diversion names. To replace an aliased object with a separately defined one, you must use the <b>rm</b> request on its name first.</p> <h2>Registers</h2>
<p>In the <i>roff</i> language, numbers and measurements can be stored in <i>registers.</i> Many built-in registers exist, supplying anything from components of the date to details of formatting parameters; some of these are read-only. You can also define your own. See section “Identifiers” above regarding the construction of valid names for registers.</p>
<p>Each register (except read-only ones) can be assigned a <i>format</i>, causing its value to interpolate with leading zeroes, in Roman numerals, or alphabetically. Some read-only registers are string-valued, meaning that they interpolate text and lack a format.</p>
<p>Define registers and update their values with the <b>nr</b> request or the <b>\R</b> escape sequence.</p>
<p>User-defined registers can also be incremented or decremented by a configured amount at the time they are interpolated. The value of the increment is specified with a third argument to the <b>nr</b> request, and a special interpolation syntax, <b>\n</b><i>±</i>, alters and then retrieves the register's value. Together, these features are called <i>auto-increment</i>. (A negative auto-increment can be considered an “auto-decrement”.)</p>
<p>Many predefined registers are available. The following presentation uses register interpolation syntax <b>\n[</b><i>name</i><b>]</b> to refer to a register <i>name</i> to clearly distinguish it from a string or request <i>name</i>; the symbols <b>\n[]</b> are <i>not</i> part of the register name. The register name space is separate from that used for requests, macros, strings, and diversions.</p> <h3>Read-only registers</h3>
<p>Predefined registers whose identifiers start with a dot are read-only. Many are Boolean-valued.</p>
<p><i>Caution:</i> Built-in registers are subject to removal like others; once removed, they can be recreated only as normal writable registers and will not otherwise reflect the configuration of the formatter.</p>
<p>A register name is often associated with a request of the same name (without the dot); exceptions are noted.</p>
<dl> 
<dt>\n[<b>.$</b>]</dt> 
<dd>Count of arguments passed to currently interpolated macro or string.</dd> 
<dt>\n[<b>.a</b>]</dt> 
<dd>Amount of extra post-vertical line space; see <b>\x</b>.</dd> 
<dt>\n[<b>.A</b>]</dt> 
<dd>Approximate output is being formatted (Boolean-valued); see <i>troff</i> <b>-a</b> option.</dd> 
<dt>\n[<b>.b</b>]</dt> 
<dd>Font emboldening offset; see <b>bd</b>.</dd> 
<dt>\n[<b>.br</b>]</dt> 
<dd>The normal control character was used to call the macro being interpreted (Boolean-valued).</dd> 
<dt>\n[<b>.c</b>]</dt> 
<dd>Input line number; see <b>lf</b> and register <b>“c.”</b>.</dd> 
<dt>\n[<b>.C</b>]</dt> 
<dd>AT&amp;T <i>troff</i> compatibility mode is enabled (Boolean-valued); see <b>cp</b>. Always false when processing ”<b>do</b>”; see register <b>.cp</b>.</dd> 
<dt>\n[<b>.cdp</b>]</dt> 
<dd>Depth of last glyph formatted in the environment; positive if glyph extends below the baseline.</dd> 
<dt>\n[<b>.ce</b>]</dt> 
<dd>Count of input lines remaining to be centered in the environment.</dd> 
<dt>\n[<b>.cht</b>]</dt> 
<dd>Height of last glyph formatted in the environment; positive if glyph extends above the baseline.</dd> 
<dt>\n[<b>.color</b>]</dt> 
<dd>Color output is enabled (Boolean-valued).</dd> 
<dt>\n[<b>.cp</b>]</dt> 
<dd>Within ”<b>do</b>”, the saved value of compatibility mode; see register <b>.C</b>.</dd> 
<dt>\n[<b>.csk</b>]</dt> 
<dd>Skew of the last glyph formatted in the environment; see register <b>skw</b>.</dd> 
<dt>\n[<b>.d</b>]</dt> 
<dd>Vertical drawing position in diversion.</dd> 
<dt>\n[<b>.ev</b>]</dt> 
<dd>Name of environment (string-valued).</dd> 
<dt>\n[<b>.f</b>]</dt> 
<dd>Mounting position of selected font; see <b>ft</b> and <b>\f</b>.</dd> 
<dt>\n[<b>.F</b>]</dt> 
<dd>Name of input file (string-valued); see <b>lf</b>.</dd> 
<dt>\n[<b>.fam</b>]</dt> 
<dd>Name of the environment's default font family (string-valued).</dd> 
<dt>\n[<b>.fn</b>]</dt> 
<dd>Resolved name of font selected in the environment (string-valued); see <b>ft</b> and <b>\f</b>.</dd> 
<dt>\n[<b>.fp</b>]</dt> 
<dd>Next non-zero free font mounting position index.</dd> 
<dt>\n[<b>.g</b>]</dt> 
<dd>Always true in GNU <i>troff</i> (Boolean-valued).</dd> 
<dt>\n[<b>.h</b>]</dt> 
<dd>Text baseline high-water mark on page or in diversion.</dd> 
<dt>\n[<b>.H</b>]</dt> 
<dd>Horizontal motion quantum of output device in basic units.</dd> 
<dt>\n[<b>.height</b>]</dt> 
<dd>Height of the environment's selected font; see <b>\H</b>.</dd> 
<dt>\n[<b>.hla</b>]</dt> 
<dd>Hyphenation language in environment (string-valued).</dd> 
<dt>\n[<b>.hlc</b>]</dt> 
<dd>Count of immediately preceding consecutive hyphenated lines in environment.</dd> 
<dt>\n[<b>.hlm</b>]</dt> 
<dd>Maximum quantity of consecutive hyphenated lines allowed in environment.</dd> 
<dt>\n[<b>.hy</b>]</dt> 
<dd>Automatic hyphenation mode in environment.</dd> 
<dt>\n[<b>.hydefault</b>]</dt> 
<dd>Hyphenation mode default in environment.</dd> 
<dt>\n[<b>.hym</b>]</dt> 
<dd>Hyphenation margin in environment.</dd> 
<dt>\n[<b>.hys</b>]</dt> 
<dd>Hyphenation space adjustment threshold in environment.</dd> 
<dt>\n[<b>.i</b>]</dt> 
<dd>Environment's indentation amount; see ”<b>in</b>”.</dd> 
<dt>\n[<b>.in</b>]</dt> 
<dd>Indentation amount applicable to the output line pending in the environment; see <b>ti</b>.</dd> 
<dt>\n[<b>.int</b>]</dt> 
<dd>The text most recently formatted in the environment was “interrupted” or continued with <b>\c</b> (Boolean-valued).</dd> 
<dt>\n[<b>.it</b>]</dt> 
<dd>Count of input lines remaining in the environment's pending input trap.</dd> 
<dt>\n[<b>.itc</b>]</dt> 
<dd>The environment's pending input trap honors output line continuation with <b>\c</b> (Boolean-valued).</dd> 
<dt>\n[<b>.itm</b>]</dt> 
<dd>Name of the macro associated with the pending input trap (string-valued).</dd> 
<dt>\n[<b>.j</b>]</dt> 
<dd>The environment's adjustment mode encoded as an integer; see <b>ad</b> and <b>na</b>. Do not interpret or perform arithmetic on its value.</dd> 
<dt>\n[<b>.k</b>]</dt> 
<dd>The environment's horizontal drawing position relative to indentation.</dd> 
<dt>\n[<b>.kern</b>]</dt> 
<dd>Pairwise kerning is enabled (Boolean-valued).</dd> 
<dt>\n[<b>.l</b>]</dt> 
<dd>Line length; see <b>ll</b>.</dd> 
<dt>\n[<b>.L</b>]</dt> 
<dd>Line spacing; see <b>ls</b>.</dd> 
<dt>\n[<b>.lg</b>]</dt> 
<dd>Ligature mode.</dd> 
<dt>\n[<b>.linetabs</b>]</dt> 
<dd>Line-tabs mode is enabled in the environment (Boolean-valued).</dd> 
<dt>\n[<b>.ll</b>]</dt> 
<dd>Line length applicable to the environment's pending output line.</dd> 
<dt>\n[<b>.lt</b>]</dt> 
<dd>Environment's title line length.</dd> 
<dt>\n[<b>.m</b>]</dt> 
<dd>Stroke color (string-valued); see <b>gcolor</b> and <b>\m</b>. The default stroke color is named “<b>default</b>”.</dd> 
<dt>\n[<b>.M</b>]</dt> 
<dd>Fill color (string-valued); see <b>fcolor</b> and <b>\M</b>. The default fill color is named “<b>default</b>”.</dd> 
<dt>\n[<b>.n</b>]</dt> 
<dd>Length of formatted output on previous output line.</dd> 
<dt>\n[<b>.ne</b>]</dt> 
<dd>Amount of vertical space required by last <b>ne</b> that caused a trap to be sprung; also see register <b>.trunc</b>.</dd> 
<dt>\n[<b>.nm</b>]</dt> 
<dd>Output line numbering is enabled in the environment (Boolean-valued).</dd> 
<dt>\n[<b>.nn</b>]</dt> 
<dd>Count of lines remaining in the environment for which numbering is suppressed while output line numbering is enabled.</dd> 
<dt>\n[<b>.ns</b>]</dt> 
<dd>No-space mode is enabled (Boolean-valued).</dd> 
<dt>\n[<b>.o</b>]</dt> 
<dd>Page offset; see <b>po</b>.</dd> 
<dt>\n[<b>.O</b>]</dt> 
<dd>Output suppression nesting level; see <b>\O</b>.</dd> 
<dt>\n[<b>.p</b>]</dt> 
<dd>Page length; see <b>pl</b>.</dd> 
<dt>\n[<b>.P</b>]</dt> 
<dd>The page is selected for output (Boolean-valued); see <i>troff</i> <b>-o</b> option.</dd> 
<dt>\n[<b>.pe</b>]</dt> 
<dd>Page ejection is in progress (Boolean-valued).</dd> 
<dt>\n[<b>.pn</b>]</dt> 
<dd>Number of the next page.</dd> 
<dt>\n[<b>.ps</b>]</dt> 
<dd>The environment's type size in scaled points.</dd> 
<dt>\n[<b>.psr</b>]</dt> 
<dd>The environment's most recently requested type size in scaled points; see <b>ps</b> and <b>\s</b>.</dd> 
<dt>\n[<b>.pvs</b>]</dt> 
<dd>The environment's post-vertical line spacing.</dd> 
<dt>\n[<b>.R</b>]</dt> 
<dd>Maximum representable integer in GNU <i>troff</i>.</dd> 
<dt>\n[<b>.rj</b>]</dt> 
<dd>Count of input lines remaining to be right-aligned in the environment.</dd> 
<dt>\n[<b>.s</b>]</dt> 
<dd>The environment's type size in points as a decimal fraction (string-valued); see <b>ps</b> and <b>\s</b>.</dd> 
<dt>\n[<b>.S</b>]</dt> 
<dd>Reserved. Plan 9 <i>troff</i> uses this name for roughly the same purpose as GNU <i>troff</i>'s \n[<b>.tabs</b>]</dd> 
<dt>\n[<b>.slant</b>]</dt> 
<dd>Slant in degrees of the environment's selected font; see <b>\S</b>.</dd> 
<dt>\n[<b>.sr</b>]</dt> 
<dd>The environment's most recently requested type size in points as a decimal fraction (string-valued); see <b>ps</b> and <b>\s</b>.</dd> 
<dt>\n[<b>.ss</b>]</dt> 
<dd>Size of the environment's minimum inter-word space in twelfths of the space width of the selected font.</dd> 
<dt>\n[<b>.sss</b>]</dt> 
<dd>Size of the environment's supplemental inter-sentence space in twelfths of the space width of the selected font.</dd> 
<dt>\n[<b>.sty</b>]</dt> 
<dd>The environment's selected abstract style (string-valued); see <b>ft</b> and <b>\f</b>.</dd> 
<dt>\n[<b>.t</b>]</dt> 
<dd>Distance to next vertical position trap; see <b>wh</b> and <b>ch</b>. If no such traps exist between the drawing position and the bottom of the page, <i>troff</i> interpolates the distance to the page bottom. Within a diversion, in the absence of a diversion trap, this distance is the maximum possible vertical position supported by the output device.</dd> 
<dt>\n[<b>.T</b>]</dt> 
<dd>An output device was explicitly selected (Boolean-valued); see <i>troff</i> <b>-T</b> option.</dd> 
<dt>\n[<b>.tabs</b>]</dt> 
<dd>The environment's tab stop settings (if any) suitable for use as argument to <b>ta</b> (string-valued).</dd> 
<dt>\n[<b>.trap</b>]</dt> 
<dd>Name of the next vertical position trap after the vertical drawing position. (string-valued); see <b>wh</b>, <b>ch</b>, and <b>dt</b>.</dd> 
<dt>\n[<b>.trunc</b>]</dt> 
<dd>Amount of vertical space truncated by the most recently sprung vertical position trap, or, if the trap was sprung by an <b>ne</b>, minus the amount of vertical motion produced by <b>ne</b>; also see register <b>.ne</b>.</dd> 
<dt>\n[<b>.u</b>]</dt> 
<dd>Filling is enabled in the environment (Boolean-valued); see <b>fi</b> and <b>nf</b>.</dd> 
<dt>\n[<b>.U</b>]</dt> 
<dd>Unsafe mode is enabled (Boolean-valued); see <i>troff</i> <b>-U</b> option.</dd> 
<dt>\n[<b>.v</b>]</dt> 
<dd>The environment's vertical line spacing; see <b>vs</b>.</dd> 
<dt>\n[<b>.V</b>]</dt> 
<dd>Vertical motion quantum of the output device in basic units.</dd> 
<dt>\n[<b>.vpt</b>]</dt> 
<dd>Vertical position traps are enabled (Boolean-valued).</dd> 
<dt>\n[<b>.w</b>]</dt> 
<dd>Width of last glyph formatted in the environment.</dd> 
<dt>\n[<b>.warn</b>]</dt> 
<dd>Sum of the numeric codes of enabled warning categories.</dd> 
<dt>\n[<b>.x</b>]</dt> 
<dd>Major version number of the running <i>troff</i> formatter.</dd> 
<dt>\n[<b>.y</b>]</dt> 
<dd>Minor version number of the running <i>troff</i> formatter.</dd> 
<dt>\n[<b>.Y</b>]</dt> 
<dd>Revision number of the running <i>troff</i> formatter.</dd> 
<dt>\n[<b>.z</b>]</dt> 
<dd>Name of diversion (string-valued). Empty if output is directed to the top-level diversion.</dd> 
<dt>\n[<b>.zoom</b>]</dt> 
<dd>Magnification of the environment's selected font (in thousandths; zero if no magnification); see <b>fzoom</b>.</dd>
</dl> <h3>Writable predefined registers</h3>
<p>Several registers are predefined but also modifiable; some are updated upon interpretation of certain requests or escape sequences. Date- and time-related registers are set to the local time as determined by <i><a href="/docs/linux/man/3-localtime/">localtime</a></i>(3) when the formatter launches. This initialization can be overridden by <i>SOURCE_DATE_EPOCH</i> and <i>TZ</i>; see section “Environment” of <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1).</p>
<dl> 
<dt>\n[<b>$$</b>]</dt> 
<dd>Process ID of <i>troff</i>.</dd> 
<dt>\n[<b>%</b>]</dt> 
<dd>Page number.</dd> 
<dt>\n[<b>c.</b>]</dt> 
<dd>Input line number.</dd> 
<dt>\n[<b>ct</b>]</dt> 
<dd>Union of character types of each glyph rendered into dummy environment by <b>\w</b>.</dd> 
<dt>\n[<b>dl</b>]</dt> 
<dd>Width of last closed diversion.</dd> 
<dt>\n[<b>dn</b>]</dt> 
<dd>Height of last closed diversion.</dd> 
<dt>\n[<b>dw</b>]</dt> 
<dd>Day of the week (1–7; 1 is Sunday).</dd> 
<dt>\n[<b>dy</b>]</dt> 
<dd>Day of the month (1–31).</dd> 
<dt>\n[<b>hours</b>]</dt> 
<dd>Count of hours elapsed since midnight (0–23).</dd> 
<dt>\n[<b>hp</b>]</dt> 
<dd>Horizontal drawing position relative to that at the start of the input line.</dd> 
<dt>\n[<b>llx</b>]</dt> 
<dd>Lower-left <i>x</i> coordinate (in PostScript units) of PostScript image; see <b>psbb</b>.</dd> 
<dt>\n[<b>lly</b>]</dt> 
<dd>Lower-left <i>y</i> coordinate (in PostScript units) of PostScript image; see <b>psbb</b>.</dd> 
<dt>\n[<b>ln</b>]</dt> 
<dd>Output line number; see <b>nm</b>.</dd> 
<dt>\n[<b>lsn</b>]</dt> 
<dd>Count of leading spaces on input line.</dd> 
<dt>\n[<b>lss</b>]</dt> 
<dd>Amount of horizontal space corresponding to leading spaces on input line.</dd> 
<dt>\n[<b>minutes</b>]</dt> 
<dd>Count of minutes elapsed in the hour (0–59).</dd> 
<dt>\n[<b>mo</b>]</dt> 
<dd>Month of the year (1–12).</dd> 
<dt>\n[<b>nl</b>]</dt> 
<dd>Vertical drawing position.</dd> 
<dt>\n[<b>opmaxx</b>]</dt> 
 
<dt>\n[<b>opmaxy</b>]</dt> 
 
<dt>\n[<b>opminx</b>]</dt> 
 
<dt>\n[<b>opminy</b>]</dt> 
<dd>These four registers mark the top left- and bottom right-hand corners of a rectangle encompassing all formatted output on the page. They are reset to -1 by <b>\O0</b> or <b>\O1</b>.</dd> 
<dt>\n[<b>rsb</b>]</dt> 
<dd>As register <b>sb</b>, adding maximum glyph height to measurement.</dd> 
<dt>\n[<b>rst</b>]</dt> 
<dd>As register <b>st</b>, adding maximum glyph depth to measurement.</dd> 
<dt>\n[<b>sb</b>]</dt> 
<dd>Maximum displacement of text baseline below its original position after rendering into dummy environment by <b>\w</b>.</dd> 
<dt>\n[<b>seconds</b>]</dt> 
<dd>Count of seconds elapsed in the minute (0–60).</dd> 
<dt>\n[<b>skw</b>]</dt> 
<dd>Skew of last glyph rendered into dummy environment by <b>\w</b>.</dd> 
<dt>\n[<b>slimit</b>]</dt> 
<dd>The maximum depth of <i>troff</i>'s internal input stack. If ≤0, there is no limit: recursion can continue until available memory is exhausted. The default is 1,000.</dd> 
<dt>\n[<b>ssc</b>]</dt> 
<dd>Subscript correction of last glyph rendered into dummy environment by <b>\w</b>.</dd> 
<dt>\n[<b>st</b>]</dt> 
<dd>Maximum displacement of text baseline above its original position after rendering into dummy environment by <b>\w</b>.</dd> 
<dt>\n[<b>systat</b>]</dt> 
<dd>Return value of <i><a href="/docs/linux/man/3-system/">system</a></i>(3); see <b>sy</b>.</dd> 
<dt>\n[<b>urx</b>]</dt> 
<dd>Upper-right <i>x</i> coordinate (in PostScript units) of PostScript image; see <b>psbb</b>.</dd> 
<dt>\n[<b>ury</b>]</dt> 
<dd>Upper-right <i>y</i> coordinate (in PostScript units) of PostScript image; see <b>psbb</b>.</dd> 
<dt>\n[<b>year</b>]</dt> 
<dd>Gregorian year.</dd> 
<dt>\n[<b>yr</b>]</dt> 
<dd>Gregorian year minus 1900.</dd>
</dl> <h2>Using fonts</h2>
<p>In digital typography, a <i>font</i> is a collection of characters in a specific typeface that a device can render as glyphs at a desired size. (Terminals and some typesetters have fonts that render at only one or two sizes. As examples, take the <i>groff</i> <b>lj4</b> device's Lineprinter, and <b>lbp</b>'s Courier and Elite faces.) A <i>roff</i> formatter can change typefaces at any point in the text. The basic faces are a set of <i>styles</i> combining upright and slanted shapes with normal and heavy stroke weights: “<b>R</b>”, “<b>I</b>”, “<b>B</b>”, and “<b>BI</b>”—these stand for <i>roman,</i> <i>bold,</i> <i>italic,</i> and <i>bold-italic.</i> For linguistic text, GNU <i>troff</i> groups typefaces into <i>families</i> containing each of these styles. (Font designers prepare families such that the styles share esthetic properties.) A <i>text font</i> is thus often a family combined with a style, but it need not be: consider the <b>ps</b> and <b>pdf</b> devices' <b>ZCMI</b> (Zapf Chancery Medium italic)—often, no other style of Zapf Chancery Medium is provided. On typesetters, at least one <i>special font</i> is available, comprising <i>unstyled</i> glyphs for mathematical operators and other purposes.</p>
<p>Like the AT&amp;T <i>troff</i> formatter, GNU <i>troff</i> does not itself load or manipulate a digital font file; instead it works with a <i>font description file</i> that characterizes it, including its glyph repertoire and the <i>metrics</i> (dimensions) of each glyph. This information permits the formatter to accurately place glyphs with respect to each other. Before using a font description, the formatter associates it with a <i>mounting position,</i> a place in an ordered list of available typefaces. So that a document need not be strongly coupled to a specific font family, in GNU <i>troff</i> an output device can associate a style in the abstract sense with a mounting position. Thus the default family can be combined with a style dynamically, producing a <i>resolved font name.</i> A user-specified font name that combines family and style, or refers to a font that is not a member of a family, is already “resolved”.</p>
<p>Fonts often have trademarked names, and even Free Software fonts can require renaming upon modification. <i>groff</i> maintains a convention that a device's serif font family is given the name <b>T</b> (“Times”), its sans-serif family <b>H</b> (“Helvetica”), and its monospaced family <b>C</b> (“Courier”). Historical inertia has driven <i>groff</i>'s font identifiers to short uppercase abbreviations of font names, as with <b>TR</b>, <b>TB</b>, <b>TI</b>, <b>TBI</b>, and a special font <b>S</b>.</p>
<p>The default family used with abstract styles can be changed at any time; initially, it is <b>T</b>. Typically, abstract styles are arranged in the first four mounting positions in the order shown above. The default mounting position, and therefore style, is always <b>1</b> (<b>R</b>). By issuing appropriate formatter instructions, you can override these defaults before your document writes its first glyph.</p>
<p>Terminals cannot change font families and lack special fonts. They support style changes by overstriking, or by altering ISO 6429/ECMA-48 <i>graphic renditions</i> (character cell attributes).</p>
<p>The <b>ft</b> request and <b>\f</b> escape sequence select a typeface by name, abstract style, or mounting position. The <b>fam</b> request and <b>\F</b> escape sequence set the default font family. The <b>ftr</b> request translates one font name to another; <b>fzoom</b> magnifies or reduces the typeface corresponding to a resolved one. <b>sty</b> and <b>fp</b> associate abstract styles and font names with mounting positions.</p> <h3>Characters and glyphs</h3>
<p>A glyph is a graphical representation of a character. Whereas a <i>character</i> is an abstraction of semantic information, a <i>glyph</i> is an intelligible mark visible on screen or paper. A character has many possible representation forms; for example, the character “A” can be written in an upright or slanted typeface, producing distinct glyphs. Sometimes, a sequence of characters map to a single glyph:@: this is a <i>ligature</i>—the most common is `fi'.</p>
<p>Space characters never become glyphs in GNU <i>troff</i>. If not discarded (as when trailing text lines), horizontal motions represent them in the output.</p>
<p>The formatter supports three kinds of character. An ordinary character (see section “Identifiers” above) is the most commonly used, has no special syntax, and typically represents itself. (Depending on the breadth of the output device's glyph repertoire, the characters <b>'</b>, <b>-</b>, <b>^</b>, <b>`</b>, and <b>~</b> can be exceptions to this rule. <b>&quot;</b> and <b>\</b> are not exceptions, but because they are syntactically meaningful to the formatter, access to their glyphs may require use of special characters (or changing or disabling the escape character). See <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7). Interpolate a <i>special character</i> with the “<b>\[</b><i>xxx</i><b>]</b> or “<b>\C'</b><i>xxx</i><b>'</b>” escape sequence syntax, where <i>xxx</i> is an identifier. An <i>indexed character</i> bypasses most character-to-glyph resolution logic, uses the “<b>\N'</b><i>i</i><b>'</b>syntax, and selects a glyph from the currently selected font by its integer-valued position <i>i</i> in the output device's representation of that font. (A device's fonts do not necessarily arrange their glyphs according to a standard character encoding.)</p>
<p><i>User-defined characters</i> are similar to string definitions (see section “Strings” above) and permit extension of or substitution within the character repertoire. Any ordinary, special, or indexed character can be user-defined. The <b>char</b>, <b>fchar</b>, <b>schar</b>, and <b>fschar</b> requests create user-defined characters employed at various stages of the character-to-glyph resolution process.</p>
<p>In a <i>troff</i> system, a font description file lists all of the glyphs a particular font provides. If the user requests a glyph not available in the currently selected font, the formatter looks it up an ordered list of <i>special fonts.</i> By default, the “<b>ps</b>” (PostScript) and “<b>pdf</b>” output devices support the two special fonts “<b>SS</b>” (slanted symbol) and “<b>S</b>” (symbol); and these devices' <i>DESC</i> files arrange them such that the formatter searches the former before the latter. Other output devices use different names for special fonts. Fonts mounted with the <b>fonts</b> keyword in the <i>DESC</i> file are globally available. GNU <i>troff</i>'s <b>special</b> and <b>fspecial</b> requests alter the list of fonts treated as special on a general basis, or only when a certain font is currently selected, respectively.</p>
<p>GNU <i>troff</i> employs the following procedure to resolve an input character into a glyph. User-defined characters make this resolution process recursive. The first step that succeeds ends the resolution procedure for the character being formatted, which may not be the last in the sequence interpolated by a user-defined character.</p>
<dl> 
<dt>•</dt> 
<dd>Interpolate the definition of any character defined by the <b>char</b> request and apply this procedure to each character in its definition.</dd> 
<dt>•</dt> 
<dd>Check the current font for a glyph corresponding to the character.</dd> 
<dt>•</dt> 
<dd>Interpolate the definition of any user-defined character matching defined by the <b>fchar</b> request and apply this procedure to each character in its definition.</dd> 
<dt>•</dt> 
<dd>Check whether the current font has a font-specific list of special fonts; if so, check the each font therein, in the order determined by the last applicable <b>fspecial</b> request, for a glyph corresponding to the character.</dd> 
<dt>•</dt> 
<dd>Interpolate the definition of any character defined by the <b>fschar</b> request for the currently selected font, and apply this procedure to each character in its definition.</dd> 
<dt>•</dt> 
<dd>Check each font in the list configured by the most recently issued <b>special</b> request for a glyph corresponding to the character.</dd> 
<dt>•</dt> 
<dd>Interpolate the definition of any character defined by the <b>sschar</b> request and apply this procedure to each character in its definition.</dd> 
<dt>•</dt> 
<dd>Finally, iterate through the list of mounted fonts by position. For each mounted font, if that font bears the <b>special</b> directive (see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)), check it for a glyph corresponding to the character. This stage of the resolution process can sometimes lead to surprising results since the <b>fonts</b> directive in the <i>DESC</i> file often contains empty positions that are filled by a macro file or document employing the <b>fp</b> request after the formatter initializes.</dd>
</dl> <h3>Special fonts</h3>
<p>Special fonts are those that the formatter searches, in mounting position order, when it cannot find a requested glyph in the selected font. Typically, they are declared as such in their description files (see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)), and contain unstyled glyphs. The “Symbol” and “Zapf Dingbats” fonts of the PostScript and PDF standards are examples. Ordinarily, only typesetters have special fonts.</p>
<p>GNU <i>troff</i>'s <b>special</b> and <b>fspecial</b> requests permit a document to supplement the set of fonts the device configures for glyph search without having to use the <b>fp</b> request to manipulate the list of mounting positions, which can be tedious—by default, GNU <i>troff</i> mounts 40 fonts at startup when using the <b>ps</b> device.</p> <h2>Hyphenation</h2>
<p>When filling, <i>groff</i> hyphenates words as needed at user-specified and automatically determined hyphenation points. Explicitly hyphenated words such as “mother-in-law” are always eligible for breaking after each of their hyphens. The hyphenation character <b>\%</b> and non-printing break point <b>\:</b> escape sequences may be used to control the hyphenation and breaking of individual words. The <b>hw</b> request sets user-defined hyphenation points for specified words at any subsequent occurrence. Otherwise, <i>groff</i> determines hyphenation points automatically by default.</p>
<p>Several requests influence automatic hyphenation. Because conventions vary, a variety of hyphenation modes is available to the <b>hy</b> request; these determine whether hyphenation will apply to a word prior to breaking a line at the end of a page (more or less; see below for details), and at which positions within that word automatically determined hyphenation points are permissible. The localization macro files loaded by <i>troffrc</i> configure a default hyphenation mode appropriate to the language. <br/>
</p>
<dl> 
<dt><b>0</b></dt> 
<dd>disables hyphenation.</dd> 
<dt><b>1</b></dt> 
<dd>enables hyphenation except after the first and before the last character of a word.</dd>
</dl>
<p>The remaining values “imply” <b>1</b>; that is, they enable hyphenation under the same conditions as “<b>.hy 1</b>”, and then apply or lift restrictions relative to that basis.</p>
<dl> 
<dt><b>2</b></dt> 
<dd>disables hyphenation of the last word on a page or column, even for explicitly hyphenated words. (Hyphenation is prevented if the next page location trap is closer to the vertical drawing position than the next text baseline would be. See section “Traps” below.)</dd> 
<dt><b>4</b></dt> 
<dd>disables hyphenation before the last two characters of a word.</dd> 
<dt><b>8</b></dt> 
<dd>disables hyphenation after the first two characters of a word.</dd> 
<dt><b>16</b></dt> 
<dd>enables hyphenation before the last character of a word.</dd> 
<dt><b>32</b></dt> 
<dd>enables hyphenation after the first character of a word.</dd>
</dl>
<p>Apart from value 2, restrictions imposed by the hyphenation mode are <i>not</i> respected for words whose hyphenations have been specified with the hyphenation character (“<b>\%</b>” by default) or the <b>.hw</b> request.</p>
<p>Nonzero values are additive. For example, mode 12 causes <i>groff</i> to hyphenate neither the last two nor the first two characters of a word. Some values cannot be used together because they contradict; for instance, values 4 and 16, and values 8 and 32. As noted, it is superfluous to add 1 to any non-zero even mode. <br/>
</p>
<p>The places within a word that are eligible for hyphenation are determined by language-specific data (<b>hla</b>, <b>hpf</b>, and <b>hpfa</b>) and lettercase relationships (<b>hcode</b> and <b>hpfcode</b>). Furthermore, hyphenation of a word might be suppressed due to a limit on consecutive hyphenated lines (<b>hlm</b>), a minimum line length threshold (<b>hym</b>), or because the line can instead be adjusted with additional inter-word space (<b>hys</b>).</p> <h2>Localization</h2>
<p>GNU <i>troff</i> ties the set of hyphenation patterns to the hyphenation language code selected by the <b>hla</b> request. The <b>hpf</b> request is usually invoked by a localization file loaded by the <i>troffrc</i> file. <i>groff</i> provides localization files for several languages; See subsection “Localization packages” of <i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5). For Western languages, the localization file sets the default hyphenation mode and loads hyphenation patterns and exceptions. By default, <i>troffrc</i> loads the localization file for English.</p> <h2>Writing macros</h2>
<p>The <b>.de</b> request defines a macro named for its argument. If that name already exists as an alias, the target of the alias is redefined; see section “Strings” above. <i>troff</i> enters “copy mode” (see below), storing subsequent input lines as the definition. If the optional second argument is not specified, the definition ends with the control line “<b>..</b>” (two dots). Tabs and spaces are permitted between the dots. Alternatively, a second argument to <b>.de</b> names a macro whose call (or request whose invocation) syntax ends the definition; this <i>end macro</i> is then interpreted normally. Spaces or tabs are permitted after the first control character in the line containing this ending token, but a tab immediately after the token prevents its recognition as the end of a macro definition. Macro definitions can be nested if they use distinct end macros or if their ending tokens are sufficiently escaped. An end macro need not be defined until it is called. This fact enables a nested macro definition to begin inside one macro and end inside another.</p>
<p>Variants of <b>.de</b> disable compatibility mode and/or indirect the names of the macros specified for definition or termination: these are <b>.de1</b>, <b>.dei</b>, and <b>.dei1</b>. Append to macro definitions with <b>.am</b>, <b>.am1</b>, <b>.ami</b>, and <b>.ami1</b>. The <b>.als</b>, <b>.rm</b>, and <b>.rn</b> requests create an alias of, remove, and rename a macro, respectively. <b>.return</b> stops the execution of a macro immediately, returning to the enclosing context.</p> <h3>Parameters</h3>
<p>Macro call and string interpolation parameters can be accessed using escape sequences starting with “<b>\$</b>”. The <b>\n[.$]</b> read-only register stores the count of parameters available to a macro or string; change its value with the <b>.shift</b> request, which dequeues parameters from the current list. The <b>\$0</b> escape sequence interpolates the name by which a macro was called. Applying string interpolation to a macro does not change this name.</p> <h3>Copy mode</h3>
<p>GNU <i>troff</i> processes certain requests in <i>copy mode:</i> it copies ordinary, special, and indexed characters as-is; interpolates the escape sequences <b>\n</b>, <b>\g</b>, <b>\$</b>, <b>\*</b>, <b>\V</b>, and <b>\?</b> normally; discards comments <b>\&quot;</b> and <b>\#</b>; interpolates <b>\a</b>, <b>\e</b>, and <b>\t</b>, as the current leader, escape, or tab character with respectively; represents <b>\</b><i>newline</i><b></b>, <b>\&amp;</b>, <b>\_</b>, <b>\|</b>, <b>\^</b>, <b>\{</b>, <b>\}</b>, <b>\`</b>, <b>\'</b>, <b>\-</b>, <b>\!</b>, <b>\c</b>, <b>\%</b>, <b>\</b><i>space</i><b></b>, <b>\E</b>, <b>\)</b>, <b>\~</b>, and <b>\:</b> in an encoded form, and copies other escape sequences as-is. The term “copy mode” reflects its most visible application in requests that populate macros and strings, but other requests also use it when interpreting arguments that can't meaningfully represent typesetting operations. For example, a font selection escape sequence has no meaning in a hyphenation pattern file name (<b>hpf</b>) or a diagnostic message written to the terminal (<b>tm</b>). The complement of copy mode—a <i>roff</i> formatter's behavior when not defining or appending to a macro, string, or diversion—where all macros are interpolated, requests invoked, and valid escape sequences processed immediately upon recognition, can be termed <i>interpretation mode</i>.</p>
<p>The escape character (<b>\</b> by default) when used before itself <i>quotes</i> an escape character for later interpretation in an enclosing context. Escape character quotation enables you to control whether the formatter interprets a given <b>\n</b>, <b>\g</b>, <b>\$</b>, <b>\*</b>, <b>\V</b>, or <b>\?</b> escape sequence at the time the macro containing it is defined, or later when the macro is called.</p>
<p>You can think of <b>\\</b> as a “delayed” backslash; it is the escape character followed by a backslash from which the escape character has removed its special meaning. Consequently, <b>\\</b> is not best considered an escape sequence, but a quoted escape character. In any escape sequence <b>\</b><i>X</i> that <i>troff</i> does not recognize, the formatter discards the escape character and outputs <i>X.</i> An unrecognized escape sequence causes a warning in category “<b>escape</b>”, with two exceptions, <b>\\</b> being one. The other is <b>\.</b>, which quotes the control character. It is used to permit nested macro definitions to end without a named macro call to conclude them. Without a syntax for quoting the control character, this would not be possible. Outside of copy mode, <i>roff</i> documents should not use the <b>\\</b> or <b>\.</b> character sequences; they serve only to obfuscate the input. Use <b>\e</b> to represent the escape character, <b>\[rs]</b> to obtain a backslash glyph, and <b>\&amp;</b> before <b>.</b> and <b>'</b> where <i>troff</i> expects them as control characters if you mean to use them literally. <br/>
</p>
<p>Macro definitions can be nested to arbitrary depth. Given the input character sequence “<b>\\</b>” in a macro or string definition, the formatter interprets each escape character in multiple contexts; once, when populating the macro or string, where the first “<b>\</b>” serves its quotation function—thus only one “<b>\</b>” is stored in the definition. (Verify this fact with the <b>pm</b> request.) The formatter interprets the second “<b>\</b>” as an escape character (assuming the escape character hasn't been changed in the meantime) each time it interpolates the macro or string definition. This fact leads to exponential growth in the quantity of escape characters required to quote and thereby delay interpolation of <b>\n</b>, <b>\g</b>, <b>\$</b>, <b>\*</b>, <b>\V</b>, and <b>\?</b> at each nesting level. An alternative is to use <b>\E</b>, which represents an escape character that is not interpreted in copy mode. Because <b>\.</b> is not a true escape sequence, we can't use <b>\E</b> to keep “<b>..</b>” from ending a macro definition prematurely. If the multiplicity of backslashes complicates maintenance, use end macros.</p> <h2>Traps</h2>
<p><i>Traps</i> are locations in the output, or conditions on the input that, when reached or fulfilled, call a specified macro. A <i>vertical position trap</i> calls a macro when the formatter's vertical drawing position reaches or passes, in the downward direction, a certain location on the output page or in a diversion. Its applications include setting page headers and footers, body text in multiple columns, and footnotes. These traps can occur at a given location either on the page (<b>wh</b>, <b>ch</b>) or in the current diversion (<b>dt</b>)—together, these are known as vertical position traps, which can be disabled and renabled (<b>vpt</b>).</p>
<p>A diversion is not formatted in the context of a page, so it lacks page location traps; instead it can have a <i>diversion trap.</i> There can exist at most one such vertical position trap per diversion.</p>
<p>Other kinds of trap can be planted at a blank line (<b>blm</b>); at a line with leading space characters (<b>lsm</b>); after a certain number of productive input lines (<b>it</b>, <b>itc</b>); or at the end of input (<b>em</b>).</p>
<p>Setting a trap is also called <i>planting</i> one. It is said that a trap is <i>sprung</i> if its condition is fulfilled.</p>
<p>The formatter passes no arguments to macros called by traps. <br/>
</p>
<p>Registers associated with trap management include vertical position trap enablement status (<b>\n[.vpt]</b>), distance to the next trap (<b>\n[.t]</b>), and the name of that trap (<b>\n[.trap]</b>); the count of lines remaining in the pending input trap (<b>\n[.it]</b>), the name of the macro associated with it (<b>\n[.itm]</b>), and whether that input trap honors the <b>\c</b> output line continuation escape sequence (<b>\n[.itc]</b>); amount of needed (<b>.ne</b>-requested) space that caused the most recent vertical position trap to be sprung (<b>\n[.ne]</b>), amount of needed space truncated from the amount requested (<b>\n[.trunc]</b>); page ejection status (<b>\n[.pe]</b>); and leading space count (<b>\n[lsn]</b>) with its corresponding amount of motion (<b>\n[lss]</b>).</p> <h3>Page location traps</h3>
<p>A <i>page location trap</i> is a vertical position trap that applies to the page; that is, to the top-level diversion. Many can be present; manage them with the <b>wh</b> and <b>ch</b> requests. Non-negative page locations given to these requests set the trap relative to the top of the page; negative values set the trap relative to the bottom of the page. It is not possible to plant a trap less than one basic unit from the page bottom: a location of “-0” is interpreted as “0”, the top of the page. An existing <i>visible</i> trap (see below) at the same location is removed; this is <b>wh</b>'s sole function if its second argument is missing.</p>
<p>A trap is sprung only if it is <i>visible,</i> meaning that its location is reachable on the page and it is not hidden by another trap at the same location already planted there. (A trap planted at “20i” or “-30i” will not be sprung on a page of length “11i”.)</p>
<p>A trap above the top or at or below the bottom of the page can be made visible by either moving it into the page area or increasing the page length so that the trap is on the page. A negative trap value always uses the <i>current</i> page length; the formatter does not convert it to an absolute vertical position. We can use the <b>pwh</b> request to dump page location traps to the standard error stream; see section “Debugging” below. GNU <i>troff</i> reports their positions in basic units, and includes empty slots in the list, where a trap had been planted but subsequently (re)moved, because they can affect the visibility of subsequently planted traps. <br/>
</p> <h3>The implicit page trap</h3>
<p>An <i>implicit page trap</i> always exists in the top-level diversion (see below); its purpose is to eject the current page and start the next one. It works like a trap in some ways but not others. It has no name, so it cannot be moved or deleted with <b>wh</b> or <b>ch</b> requests. You cannot hide it by placing another trap at its location, and can move it only by redefining the page length with <b>pl</b>. Its operation is suppressed when vertical page traps are disabled with GNU <i>troff's</i> <b>vpt</b> request.</p> <h2>Diversions</h2>
<p>In <i>roff</i> systems it is possible to format text as if for output, but instead of writing it immediately, one can <i>divert</i> the formatted text into a named storage area. It is retrieved later by specifying its name after a control character. The formatter uses the same name space for such <i>diversions</i> as for strings and macros; see section “Identifiers” above. Such text is sometimes said to be “stored in a macro”, but this coinage obscures the important distinction between macros and strings on one hand and diversions on the other; the former store <i>unformatted</i> input text, and the latter capture <i>formatted</i> output. Diversions also do not interpret arguments. Applications of diversions include footnotes, tables of contents, indices, and “keeps” (preventing a page break from occurring at an inconvenient place by forcing a set of output lines to be set as a group). For orthogonality it is said that GNU <i>troff</i> populates the <i>top-level diversion</i> if no diversion is active (that is, formatted output is being “diverted” directly to the output device). The top-level diversion has no name.</p>
<p>Dereferencing an undefined diversion creates an empty one of that name. (GNU <i>troff</i> also emits a warning in category “mac”; see section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).) A diversion does not exist for the purpose of testing with the <b>d</b> conditional expression operator until its initial definition ends; see subsection “Conditional expressions” above.</p>
<p>The <b>di</b> request creates a diversion, including any partially collected line. <b>da</b> appends to a diversion, creating one if it does not already exist. If the diversion's name already exists as an alias, the target of the alias is replaced or appended to; see section “Strings” above. The pending output line is diverted as well. Switching to another environment (with the <b>ev</b> request) before invoking <b>di</b> or <b>da</b> avoids including any pending output line in the diversion. (See section “Environments[” below.)</p>
<p>Invoking <b>di</b> or <b>da</b> without an argument stops diverting output to the diversion named by the most recent corresponding request. Invoking <b>di</b> or <b>da</b> without an argument when no diversion is being populated does nothing. (GNU <i>troff</i> emits a warning in category “di”; see section “Warnings” of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1).)</p>
<p><b>box</b> and <b>boxa</b> work similarly, but ignore partially collected lines. Call any of these macros again without an argument to end the diversion. <br/>
</p>
<p>Diversion requests can be nested. The registers <b>.d</b> and <b>.z</b> report information about the current diversion, and <b>dn</b> and <b>dl</b> about the most recently closed one. <b>.h</b> is meaningful in diversions, including the top-level one.</p>
<p>After output to a (named) diversion stops, the formatter stores its vertical and horizontal sizes, to the writable registers <b>dn</b> and <b>dl</b>, respectively. Only the lines just processed are counted: for the computation of <b>dn</b> and <b>dl</b>, the requests <b>da</b> and <b>boxa</b> are handled as if <b>di</b> and <b>box</b> had been used, respectively—lines that have been already stored in the diversion (box) are not taken into account.</p>
<p>The <b>\!</b> and <b>\?</b> escape sequences and <b>output</b> request escape from a diversion, the first two to the enclosing level and the last to the top level. This facility is termed <i>transparent embedding</i>.</p>
<p>The <b>asciify</b> and “<b>unformat</b>” requests reprocess diversions.</p> <h2>Punning names</h2>
<p>Macros, strings, and diversions share a name space; see section “Identifiers” above. Internally, the same mechanism is used to store them. You can thus call a macro with string interpolation syntax and vice versa. Interpolating a string does not hide existing macro arguments. Place the sequence <b>\\</b> at the end of a line in a macro definition or, within a macro definition, immediately after the interpolation of a macro as a string, to suppress the effect of a newline.</p> <h2>Environments</h2>
<p>Environments store most of the parameters that control text processing. A default environment named “<b>0</b>” (zero) exists when exists when the formatter starts up; formatting-related requests and escape sequences modify its properties.</p>
<p>You can create new environments and switch among them. Only one is current at any given time. Active environments are managed using a <i>stack,</i> a data structure supporting “push” and “pop” operations. The current environment is at the top of the stack. The same environment name can be pushed onto the stack multiple times, possibly interleaved with others. Popping the environment stack does not destroy the current environment; it remains accessible by name and can be made current again by pushing it at any time. Environments cannot be renamed or deleted, and can only be modified when current. To inspect the environment stack, use the <b>pev</b> request; see section “Debugging” below.</p>
<p>Environments store the following information.</p>
<dl> 
<dt>•</dt> 
<dd>a partially collected line, if any</dd> 
<dt>•</dt> 
<dd>data about the most recently output glyph and line (registers <b>.cdp</b>, <b>.cht</b>, <b>.csk</b>, <b>.n</b>, <b>.w</b>)</dd> 
<dt>•</dt> 
<dd>typeface parameters (size, family, style, height and slant, inter-word and inter-sentence space sizes)</dd> 
<dt>•</dt> 
<dd>page parameters (line length, title length, vertical spacing, line spacing, indentation, line numbering, centering, right-alignment, underlining, hyphenation parameters)</dd> 
<dt>•</dt> 
<dd>filling enablement; adjustment enablement and mode</dd> 
<dt>•</dt> 
<dd>tab stops; tab, leader, escape, control, no-break control, hyphenation, and margin characters</dd> 
<dt>•</dt> 
<dd>input line traps</dd> 
<dt>•</dt> 
<dd>stroke and fill colors</dd>
</dl>
<p>The <b>ev</b> request (with an argument) pushes to and (without) pops from the environment stack, while <b>evc</b> copies a named environment's parameters to the current one.</p> <h2>Postprocessor access</h2>
<p>Beyond the <b>cf</b> and <b>trf</b> requests, two escape sequences and two requests enable documents to pass information directly to a postprocessor. These are useful for exercising device-specific capabilities that the <i>groff</i> language does not abstract or generalize; examples include the embedding of hyperlinks and image files. Device-specific functions are documented in each output driver's man page, such as <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1), <i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), or <i><a href="/docs/linux/man/1-grotty/">grotty</a></i>(1).</p>
<p>The “<b>device</b>” request and <b>\X</b> escape sequence embed their arguments into GNU <i>troff</i> output as parameters to an “<b>x X</b>” device extension command (see <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)). The interpretation of such parameters is determined by the output driver or other postprocessor.</p>
<p>GNU <i>troff</i> also permits the interpolation of macro or string contents as a device extension command. The <b>devicem</b> request and <b>\Y</b> escape sequence correspond to “<b>.device \*[</b><i>name</i><b>]</b>” and “<b>\X'\*[</b><i>name</i><b>]</b>”, respectively. They differ from their counterparts in that GNU <i>troff</i> does not interpret the contents of the string or macro <i>name</i>; further, <i>name</i> may be a macro and thus contain newlines. (There is no way to embed a newline in the arguments to “<b>device</b>” or <b>\X</b>.) The inclusion of newlines requires an extension to the AT&amp;T <i>troff</i> device-independent page description language, and their presence confuses drivers that do not know about it (see subsection “Device control commands” of <i><a href="/docs/linux/man/5-groff_out/">groff_out</a></i>(5)).</p>
<p>Use of device extension commands early in a document (before the first text is formatted) can interfere with processing of page location traps. If you experience problems when placing them early, precede the first with a dummy character escape sequence “<b>\&amp;</b>”; recall section “Dummy Characters” above.</p>
<p>The <b>tag</b> and <b>taga</b> requests are reserved for internal use.</p> <h2>Underlining</h2>
<p>In <i>RUNOFF</i> (see <i><a href="/docs/linux/man/7-roff/">roff</a></i>(7)), underlining, even of lengthy passages, was straightforward because only fixed-pitch printing devices were targeted. Typesetter output posed a greater challenge. There exists a <i>groff</i> request <b>.ul</b> (see above) that underlines subsequent source lines on terminals, but on typesetters, it selects an italic font style instead. The <i>ms</i> macro package (see <i><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></i>(7)) offers a macro <b>.UL</b>, but it too produces the desired effect only on typesetters, and has other limitations.</p>
<p>One could adapt <i>ms</i>'s approach to the construction of a macro as follows.</p> <pre>.de UNDERLINE
. ie n \\$1\f[I]\\$2\f[P]\\$3
. el \\$1\Z'\\$2'\v'.25m'\D'l \w'\\$2'u 0'\v'-.25m'\\$3
..
</pre><p>If <i>doclifter</i>(1) makes trouble, change the macro name <b>UNDERLINE</b> into some 2-letter word, like <b>Ul</b>. Moreover, change the form of the font selection escape sequence from <b>\f[P]</b> to <b>\fP</b>.</p><h3>Underlining without macro definitions</h3>
<p>If one does not want to use macro definitions, e.g., when <i>doclifter</i> gets lost, use the following.</p> <pre>.ds u1 before
.ds u2 in
.ds u3 after
.ie n \*[u1]\f[I]\*[u2]\f[P]\*[u3]
.el \*[u1]\Z'\*[u2]'\v'.25m'\D'l \w'\*[u2]'u 0'\v'-.25m'\*[u3]
</pre><p>When using <i>doclifter</i>, it might be necessary to change syntax forms such as <b>\[xy]</b> and <b>\*[xy]</b> to those supported by AT&amp;T <i>troff</i>: <b>\*(xy</b> and <b>\(xy</b>, and so on.</p><p>Then these lines could look like</p> <pre>.ds u1 before
.ds u2 in
.ds u3 after
.ie n \*[u1]\fI\*(u2\fP\*(u3
.el \*(u1\Z'\*(u2'\v'.25m'\D'l \w'\*(u2'u 0'\v'-.25m'\*(u3
</pre> <p>The result looks like</p>
<p>before in after</p> <h3>Underlining by overstriking with \(ul</h3>
<p>The <b>\z</b> escape sequence writes a glyph without advancing the drawing position, enabling overstriking. Thus, <b>\z</b><i>c</i><b>\(ul</b> formats <i>c</i> with an underrule glyph on top of it. Video terminals implement the underrule by setting a character cell's underline attribute, so this technique works in both <i>nroff</i> and <i>troff</i> modes.</p>
<p>Long words may then look intimidating in the input; a clarifying approach might be to use the input line continuation escape sequence <b>\</b><i>newline</i> to place each underlined character on its own input line. Thus,</p> <pre>.nf
\&amp;\fB: ${\fIvar\fR\c
\zo\(ul\
\zp\(ul\c
\&amp;\fIvalue\fB}
.fi
</pre><p>produces</p><pre><b>: ${</b><i>var</i><b></b>
__
<i>value</i><b>}</b>
</pre><p>as output.</p><h2>Compatibility mode</h2>
<p><i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7) documents differences between the <i>roff</i> language recognized by GNU <i>troff</i> and that of AT&amp;T <i>troff</i>, as well as the device, font, and device-independent page description formats described by CSTR #54. GNU <i>troff</i> provides an AT&amp;T <i>troff</i> compatibility mode. The <b>cp</b> request and registers <b>.C</b> and <b>.cp</b> set and test the enablement of this mode.</p> <h2>Debugging</h2>
<p>Preprocessors use the <b>lf</b> request to preserve the identities of line numbers and names of input files. <i>groff</i> emits a variety of error diagnostics and supports several categories of warning; the output of these can be selectively suppressed with “<b>warn</b>” (and see the <b>-E</b>, <b>-w</b>, and <b>-W</b> options of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)). A trace of the formatter's input processing stack can be emitted when errors or warnings occur by means of <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)'s <b>-b</b> option, or produced on demand with the <b>backtrace</b> request. <b>tm</b>, <b>tmc</b>, and <b>tm1</b> can be used to emit customized diagnostic messages or for instrumentation while troubleshooting. <b>ex</b> and <b>ab</b> cause early termination with successful and error exit codes respectively, to halt further processing when continuing would be fruitless. Examine the state of the formatter with requests that write lists of defined names—macros, strings, and diversions—(<b>pm</b>); characters (<b>pchar</b>; experimental); colors (<b>pcolor</b>); composite character mappings (<b>pcomposite</b>); environments (<b>pev</b>); occupied font mounting positions (<b>pfp</b>); font translations (<b>pftr</b>); automatic hyphenation codes (<b>pchar</b>) and exceptions (<b>phw</b>); registers (<b>pnr</b>); open streams (<b>pstream</b>); and page location traps (<b>pwh</b>). Requests can also disclose to the standard error stream the internal properties and representations of characters and classes (<b>pchar</b>), macros (and strings and diversions) (<b>pm</b>), and the list of output nodes corresponding to the pending input line (<b>pline</b>).</p> <h2>Authors</h2>
<p>This document was written by Trent A. Fisher, <a href="mailto:wl@gnu.org">Werner Lemberg</a>, and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>. Section “Underlining” was primarily written by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a>.</p> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”. <br/>
</p>
<p>“Troff User's Manual” by Joseph F. Ossanna, 1976 (revised by Brian W. Kernighan, 1992), AT&amp;T Bell Laboratories Computing Science Technical Report No. 54, widely called simply “CSTR #54”, documents the language, device and font description file formats, and device-independent page description language referred to collectively in <i>groff</i> documentation as “AT&amp;T <i>troff</i>”. <br/>
</p>
<p>“A Typesetter-independent TROFF” by Brian W. Kernighan, 1982, AT&amp;T Bell Laboratories Computing Science Technical Report No. 97 (CSTR #97), provides additional insights into the device and font description file formats and device-independent page description language.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)</dt> 
<dd>is the preferred interface to the <i>groff</i> system; it manages the pipeline that carries a source document through preprocessors, the <i>troff</i> formatter, and an output driver to viewable or printable form. It also exhaustively lists the man pages provided with the GNU <i>roff</i> system.</dd> 
<dt><i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</dt> 
<dd>discusses character encoding issues and escape sequences that produce glyphs.</dd> 
<dt><i><a href="/docs/linux/man/7-groff_diff/">groff_diff</a></i>(7)</dt> 
<dd>covers differences between the GNU <i>troff</i> formatter, its device and font description file formats, its device-independent page description language, and those of AT&amp;T <i>troff</i>.</dd> 
<dt><i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</dt> 
<dd>describes the formats of the files that describe devices (<i>DESC</i>) and fonts.</dd> 
<dt><i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5)</dt> 
<dd>surveys macro packages provided with <i>groff</i>, describes how documents can take advantage of them, offers guidance on writing macro packages and using diversions, and includes historical information.</dd> 
<dt><i><a href="/docs/linux/man/7-roff/">roff</a></i>(7)</dt> 
<dd>presents a detailed history of <i>roff</i> systems and summarizes concepts common to them.</dd>
</dl>
