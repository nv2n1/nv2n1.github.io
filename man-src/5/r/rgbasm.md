---
title: "rgbasm(5)"
name: "rgbasm"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rgbasm/"
description: "rgbasm – language documentation"
---

<p><code>rgbasm</code> – language documentation</p> <h2>DESCRIPTION</h2>
<p>This is the full description of the assembly language used by rgbasm(1). For the full description of instructions in the machine language supported by the Game Boy CPU, see gbz80(7).</p>
<p>It is advisable to have some familiarity with the Game Boy hardware before reading this document. RGBDS is specifically targeted at the Game Boy, and thus a lot of its features tie directly to its concepts. This document is not intended to be a Game Boy hardware reference.</p>
<p>Generally, “the linker” will refer to rgblink(1), but any program that processes RGBDS object files (described in rgbds(5)) can be used in its place.</p> <h2>SYNTAX</h2>
<p>The syntax is line-based, just as in any other assembler. Each line may have components in either of these orders:</p>
<ul> <li>[<var>label</var>:] [<var>directive</var>] [; <var>comment</var>]</li> <li>[<var>label</var>:] [<var>instruction</var> [:: <var>instruction ...</var>]] [; <var>comment</var>]</li>
</ul>
<p>Directives are commands to the assembler itself, such as <code>PRINTLN</code>, <code>SECTION</code>, or <code>OPT</code>.</p>
<p>Labels tie a name to a specific location within a section (see Labels below). Labels are allowed before most directives, but not before <code>IF</code>, <code>ELIF</code>, <code>ELSE</code>, <code>ENDC</code>, <code>REPT</code>, <code>FOR</code>, <code>ENDR</code>, <code>MACRO</code>, or <code>ENDM</code>.</p>
<p>Instructions are assembled into Game Boy opcodes. Multiple instructions on one line, as well as data directives (see Defining constant data in ROM below), can be separated by double colons ‘<code>::</code>’.</p>
<p>The available instructions are documented in gbz80(7).</p>
<p>Note that where an instruction requires an 8-bit register <var>r8</var>, <code>rgbasm</code> can interpret <code>HIGH</code>(<var>r16</var>) as the top 8-bit register of the given <var>r16</var>, for example, <code>HIGH</code>(<code>HL</code>) for <code>H</code>; and <code>LOW</code>(<var>r16</var>) as the bottom one, for example, <code>LOW</code>(<code>HL</code>) for <code>L</code> (except for <code>LOW</code>(<code>AF</code>), since <code>F</code> is not a valid register).</p>
<p>Note also that where an instruction requires a condition code <var>cc</var>, <code>rgbasm</code> can interpret !<var>cc</var> as the opposite condition code; for example, <code>!nz</code> for <code>z</code>.</p>
<p>All reserved keywords (directives, instructions, registers, built-in functions, etc.) are case-insensitive; all identifiers (labels, variables, etc) are case-sensitive.</p>
<p>Comments are used to give humans information about the code, such as explanations. The assembler <i>always</i> ignores comments and their contents.</p>
<p>There are two kinds of comments, inline and block. Inline comments are anything that follows a semicolon ‘<code>;</code>’ not inside a string, until the end of the line. Block comments, beginning with ‘<code>/*</code>’ and ending with ‘<code>*/</code>’, can be split across multiple lines, or occur in the middle of an expression.</p>
<p>An example demonstrating these syntax features:</p> <pre>SECTION &quot;My Code&quot;, ROM0  ; a directive
MyFunction:              ; a label
    push hl              ; an instruction
    /* ...and multiple instructions,
       with mixed case */
    ld a, [hli] :: LD H, [HL] :: Ld l, a
    pop /*wait for it*/ hl
    ret</pre> <p>Sometimes lines can be too long and it may be necessary to split them. To do so, put a backslash at the end of the line:</p> <pre>    DB 1, 2, 3, \
       4, 5, 6, \ ; Put it before any comments
       7, 8, 9
    DB &quot;Hello, \  ; Space before the \ is included
world!&quot;           ; Any leading space is included</pre> <h3>Symbol interpolation</h3>
<p>Symbols with string or numeric values can be “interpolated” by writing them inside ‘<code>{braces}</code>’. This will paste the symbol's contents as if they were part of the source file. If it is a string symbol, its characters are simply inserted as-is. If it is a numeric symbol, its value is converted to hexadecimal notation with a dollar sign ‘$’ prepended.</p>
<p>Symbol interpolations can be nested, too.</p> <pre>DEF topic EQUS &quot;life, the universe, and \&quot;everything\&quot;&quot;
DEF meaning EQUS &quot;answer&quot;
; Defines answer = 42
DEF {meaning} = 42
; Prints &quot;The answer to life, the universe, and &quot;everything&quot; is $2A&quot;
PRINTLN &quot;The {meaning} to {topic} is {{meaning}}&quot;
PURGE topic, meaning, {meaning}</pre> <p>Symbols can be interpolated even in contexts that disable automatic expansion of string constants: that is, ‘<code>name</code>’ will be expanded in all of ‘<code>DEF({name})</code>’, ‘<code>DEF {name} EQU/=/EQUS/etc ...</code>’, ‘<code>REDEF {name} EQU/=/EQUS/etc ...</code>’, ‘<code>FOR {name}, ...</code>’, ‘<code>PURGE {name}</code>’, and ‘<code>MACRO {name}</code>’, even though it won't be in ‘<code>DEF(name)</code>’, ‘<code>PURGE {name}</code>’, etc.</p>
<p>It's possible to change the way symbols are printed by specifying a print format like so: ‘<code>{fmt:symbol}</code>’. The ‘<code>fmt</code>’ specifier consists of parts, which must be in the following order: ‘<code>&lt;sign&gt;&lt;exact&gt;&lt;align&gt;&lt;pad&gt;&lt;width&gt;&lt;frac&gt;&lt;prec&gt;&lt;type&gt;</code>’. All the parts are optional except the required ‘<code>&lt;type&gt;</code>’. These parts are:</p>
<table> <tr> <td><b>Part</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>‘<code>&lt;sign&gt;</code>’</td> <td>May be ‘<code>+</code>’ or ‘<code> </code>’. If specified, prints this character in front of non-negative numbers.</td> </tr> <tr> <td>‘<code>&lt;exact&gt;</code>’</td> <td>May be ‘<code>#</code>’ (only allowed for non-decimal types). If specified, prints the value in an &quot;exact&quot; format: with a base prefix (‘$’, ‘&amp;’, or ‘%’) for non-decimal integer types (‘x’ / ‘X’, ‘o’, or ‘b’); with a ‘<code>q</code>’ precision suffix for fixed-point numbers; or with ‘<code>\</code>’ escape characters (but no enclosing quotes) for strings.</td> </tr> <tr> <td>‘<code>&lt;align&gt;</code>’</td> <td>May be ‘<code>-</code>’. If specified, aligns left instead of right.</td> </tr> <tr> <td>‘<code>&lt;pad&gt;</code>’</td> <td>May be ‘<code>0</code>’. If specified, pads right-aligned numbers with zeros instead of spaces.</td> </tr> <tr> <td>‘<code>&lt;width&gt;</code>’</td> <td>May be one or more ‘<code>0</code>’ – ‘<code>9</code>’. If specified, pads the value to this width, right-aligned with spaces by default.</td> </tr> <tr> <td>‘<code>&lt;frac&gt;</code>’</td> <td>May be ‘<code>.</code>’ followed by zero or more ‘<code>0</code>’ – ‘<code>9</code>’. If specified, prints this many fractional digits of a fixed-point number. Defaults to 5 digits, maximum 255 digits. (A ‘<code>.</code>’ followed by zero ‘<code>0</code>’ – ‘<code>9</code>’ prints zero fractional digits and no decimal point.)</td> </tr> <tr> <td>‘<code>&lt;prec&gt;</code>’</td> <td>May be ‘<code>q</code>’ followed by one or more ‘<code>0</code>’ – ‘<code>9</code>’. If specified, prints a fixed-point number at this precision. Defaults to the current <code>-Q</code> option.</td> </tr> <tr> <td>‘<code>&lt;type&gt;</code>’</td> <td>Specifies the type of value.</td> </tr>
</table>
<p>Valid types are:</p>
<table> <tr> <td><b>Type</b></td> <td><b>Format</b></td> <td><b>Example</b></td> </tr> <tr> <td>‘<code>d</code>’</td> <td>Signed decimal</td> <td>-42</td> </tr> <tr> <td>‘<code>u</code>’</td> <td>Unsigned decimal</td> <td>4294967254</td> </tr> <tr> <td>‘<code>x</code>’</td> <td>Lowercase hexadecimal</td> <td>2a</td> </tr> <tr> <td>‘<code>X</code>’</td> <td>Uppercase hexadecimal</td> <td>2A</td> </tr> <tr> <td>‘<code>b</code>’</td> <td>Binary</td> <td>101010</td> </tr> <tr> <td>‘<code>o</code>’</td> <td>Octal</td> <td>52</td> </tr> <tr> <td>‘<code>f</code>’</td> <td>Fixed-point</td> <td>1234.56789</td> </tr> <tr> <td>‘<code>s</code>’</td> <td>String</td> <td>string contents</td> </tr>
</table>
<p>Examples:</p> <pre>SECTION &quot;Test&quot;, ROM0[2]
X:                 ; This works with labels **whose address is known**
DEF Y = 3          ; This also works with variables
DEF SUM EQU X + Y  ; And likewise with numeric constants
; Prints &quot;%0010 + $3 == 5&quot;
PRINTLN &quot;{#05b:X} + {#x:Y} == {d:SUM}&quot;

rsset 32
DEF PERCENT rb 1   ; Same with offset constants
DEF VALUE = 20
DEF RESULT = MUL(20.0, 0.32)
; Prints &quot;32% of 20 = 6.40&quot;
PRINTLN &quot;{d:PERCENT}% of {d:VALUE} = {f:RESULT}&quot;

DEF WHO EQUS STRLWR(&quot;WORLD&quot;)
; Prints &quot;Hello world!&quot;
PRINTLN &quot;Hello {s:WHO}!&quot;</pre> <p>Although, for these examples, <code>STRFMT</code> would be more appropriate; see String expressions below.</p> <h2>EXPRESSIONS</h2>
<p>There are two types of expressions: numeric and string.</p>
<p>Numeric expressions are always evaluated using signed 32-bit math. In Boolean logic contexts, zero is considered to be the only &quot;false&quot; number, and all non-zero numbers (including negative) are &quot;true&quot;.</p>
<p>An expression is said to be &quot;constant&quot; if <code>rgbasm</code> knows its value. This is generally always the case, unless a label is involved, as explained in the SYMBOLS section. However, some operators can be constant even with non-constant operands, as explained in Operators below.</p>
<p>Directives generally require constant expressions: for example, <code>REPT</code> requires the number of repetitions to be known at assembly time.</p> <h3>Numeric literals</h3>
<p><code>rgbasm</code> supports a variety of numeric literals.</p>
<table> <tr> <td><b>Format type</b></td> <td><b>Prefixes</b></td> <td><b>Accepted characters</b></td> </tr> <tr> <td>Decimal</td> <td>none</td> <td>0123456789</td> </tr> <tr> <td>Hexadecimal</td> <td><code>$</code>, <code>0x</code>, <code>0X</code></td> <td>0123456789ABCDEF</td> </tr> <tr> <td>Octal</td> <td><code>&amp;</code>, <code>0o</code>, <code>0O</code></td> <td>01234567</td> </tr> <tr> <td>Binary</td> <td><code>%</code>, <code>0b</code>, <code>0B</code></td> <td>01</td> </tr> <tr> <td>Fixed-point</td> <td>none</td> <td>01234.56789</td> </tr> <tr> <td>Precise fixed-point</td> <td>none</td> <td>12.34q8</td> </tr> <tr> <td>Character constant</td> <td>none</td> <td>'A'</td> </tr> <tr> <td>Game Boy graphics</td> <td><code>`</code></td> <td>0123</td> </tr>
</table>
<p>Underscores are also accepted in numbers, except at the beginning of one. This can be useful for grouping digits, like ‘<code>123_456</code>’ or ‘<code>%1100_1001</code>’.</p>
<p>The &quot;character constant&quot; form yields the value the character maps to in the current charmap. For example, by default (refer to <a href="/docs/linux/man/7-ascii/">ascii</a>(7)) ‘'A'’ yields 65. A character constant must represent a single value, so it cannot include multiple characters, or characters which map to multiple values. See Character maps for information on charmaps, and String expressions for information on escape characters allowed in character constants.</p>
<p>The last one, Game Boy graphics, expects up to eight digits between 0 and 3, corresponding to pixels' two-bit shade values. The resulting numeric value is the two bytes of tile data which would produce that row of pixels. For example, ‘`01012323’ is equivalent to ‘$0F55’.</p>
<p>In place of a numeric literal, you can also use a numeric symbol's name, which is implicitly replaced with its value.</p> <h3>Operators</h3>
<p>You can use these operators in numeric expressions (listed from highest to lowest precedence):</p>
<table> <tr> <td><b>Operator</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>( )</code></td> <td>Grouping</td> </tr> <tr> <td><code>FUNC()</code></td> <td>Built-in function call</td> </tr> <tr> <td><code>**</code></td> <td>Exponentiation</td> </tr> <tr> <td><code>+ - ~ !</code></td> <td>Unary plus, unary minus (negation), complement (bitwise negation), and Boolean negation</td> </tr> <tr> <td><code>* / %</code></td> <td>Multiplication, division (rounding down), and modulo (remainder)</td> </tr> <tr> <td><code>&lt;&lt; &gt;&gt; &gt;&gt;&gt;</code></td> <td>Bit shifts (left, sign-extended right, zero-extended right)</td> </tr> <tr> <td><code>&amp; | ^</code></td> <td>Bitwise AND/OR/XOR</td> </tr> <tr> <td><code>+ -</code></td> <td>Addition and subtraction</td> </tr> <tr> <td><code>== != &lt; &gt; &lt;= &gt;=</code></td> <td>Comparisons</td> </tr> <tr> <td><code>&amp;&amp;</code></td> <td>Boolean AND</td> </tr> <tr> <td><code>||</code></td> <td>Boolean OR</td> </tr>
</table>
<p>‘**’ raises a number to a non-negative power. It is the only <i>right-associative</i> operator, meaning that ‘<code>p ** q ** r</code>’ is equal to ‘<code>p ** (q ** r)</code>’, not ‘<code>(p ** q) ** r</code>’. All other binary operators are left-associative.</p>
<p>‘~’ complements a value by inverting all 32 of its bits.</p>
<p>‘%’ is used to get the remainder of the corresponding division, so that ‘<code>x / y * y + x % y == x</code>’ is always true. The result has the same sign as the divisor. This makes ‘<code>x % y</code>’ equal to ‘<code>(x + y) % y</code>’ or ‘<code>(x - y) % y</code>’.</p>
<p>Shifting works by shifting all bits in the left operand either left (‘&lt;&lt;’) or right (‘&gt;&gt;’) by the right operand's amount. When shifting left, all newly-inserted bits are reset; when shifting right, they are copies of the original most significant bit instead. This makes ‘a &lt;&lt; b’ and ‘a &gt;&gt; b’ equivalent to multiplying and dividing by 2 to the power of b, respectively.</p>
<p>Comparison operators return 0 if the comparison is false, and 1 otherwise.</p>
<p>Unlike in many other languages, and for technical reasons, <code>rgbasm</code> still evaluates both operands of ‘&amp;&amp;’ and ‘||’.</p>
<p>The operators ‘&amp;&amp;’ and ‘&amp;’ with a zero constant as either operand will be constant 0, and ‘||’ with a non-zero constant as either operand will be constant 1, even if the other operand is non-constant.</p>
<p>‘!’ returns 1 if the operand was 0, and 0 otherwise. Even a non-constant operand with any non-zero bits will return 0.</p> <h3>Integer functions</h3>
<p>Besides operators, there are also some functions which have more specialized uses:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Operation</b></td> </tr> <tr> <td><code>HIGH</code>(<var>n</var>)</td> <td>Equivalent to ‘<code>(<var>n</var> &amp; $FF00) &gt;&gt; 8</code>’.</td> </tr> <tr> <td><code>LOW</code>(<var>n</var>)</td> <td>Equivalent to ‘<code><var>n</var> &amp; $FF</code>’.</td> </tr> <tr> <td><code>BITWIDTH</code>(<var>n</var>)</td> <td>Returns the number of bits necessary to represent <var>n</var>. Some useful formulas: <code>BITWIDTH</code>(<var>n</var>) - 1 equals <math> <mrow><mo>⌊</mo><msub><mi>log</mi><mn>2</mn></msub><mo>(</mo><mi>n</mi><mo>)</mo><mo>⌋</mo></mrow> </math> ; <code>BITWIDTH</code>(<var>n</var> - 1) equals <math> <mrow><mo>⌈</mo><msub><mi>log</mi><mn>2</mn></msub><mo>(</mo><mi>n</mi><mo>)</mo><mo>⌉</mo></mrow> </math> ; and 32 - <code>BITWIDTH</code>(<var>n</var>) equals <math> <mrow><mrow><mi>clz</mi></mrow><mo>(</mo><mi>n</mi><mo>)</mo></mrow> </math> , the count of leading zero bits in the binary representation of <var>n</var>.</td> </tr> <tr> <td><code>TZCOUNT</code>(<var>n</var>)</td> <td>Returns <math> <mrow><mrow><mi>ctz</mi></mrow><mo>(</mo><mi>n</mi><mo>)</mo></mrow> </math> , the count of trailing zero bits in the binary representation of <var>n</var>.</td> </tr>
</table> <h3>Fixed-point expressions</h3>
<p>Fixed-point numbers are technically just integers, but conceptually they have a decimal point at a fixed location (hence the name). This gives them increased precision, at the cost of a smaller range, while remaining far cheaper to manipulate than floating-point numbers (which <code>rgbasm</code> does not support).</p>
<p>The default precision of all fixed-point numbers is 16 bits, meaning the lower 16 bits are used for the fractional part; so they count in 65536ths of 1.0. This precision can be changed with the <code>-Q</code> command-line option, and/or by <code>OPT Q</code> (see Changing options while assembling). An individual fixed-point literal can specify its own precision, overriding the current default, by appending a “q” followed by the number of fractional bits: for example, ‘<code>789.25q8</code>’ is equal to $000315_40 ( <math> <mrow><mo>=</mo><mn>789.25</mn><mo>*</mo><msup><mn>2</mn><mn>8</mn></msup></mrow> </math> ).</p>
<p>Since fixed-point values are still just integers, you can use them in normal integer expressions. You can easily truncate a fixed-point number into an integer by shifting it right by the number of fractional bits, or by dividing it by 1.0. It follows that you can convert an integer to a fixed-point number by shifting it left that same amount, or by multiplying it by 1.0. For example, ‘<code>123.0 / 1.0 == 123</code>’, and ‘<code>123 * 1.0 == 123.0</code>’.</p>
<p>Note that the current number of fractional bits can be computed as <code>TZCOUNT</code>(1.0).</p>
<p>The following functions are designed to operate with fixed-point numbers (which must be known constant):</p>
<table> <tr> <td><b>Name</b></td> <td><b>Operation</b></td> </tr> <tr> <td><code>DIV</code>(<var>x</var>, <var>y</var>)</td> <td>Fixed-point division</td> </tr> <tr> <td><code>MUL</code>(<var>x</var>, <var>y</var>)</td> <td>Fixed-point multiplication</td> </tr> <tr> <td><code>FMOD</code>(<var>x</var>, <var>y</var>)</td> <td>Fixed-point modulo</td> </tr> <tr> <td><code>POW</code>(<var>x</var>, <var>y</var>)</td> <td> <math> <mrow><msup><mi>x</mi><mi>y</mi></msup></mrow> </math> </td> </tr> <tr> <td><code>LOG</code>(<var>x</var>, <var>y</var>)</td> <td>Logarithm of <math> <mrow><mi>x</mi></mrow> </math> to the base <math> <mrow><mi>y</mi></mrow> </math> </td> </tr> <tr> <td><code>ROUND</code>(<var>x</var>)</td> <td>Round <math> <mrow><mi>x</mi></mrow> </math> half away from zero to the nearest integer</td> </tr> <tr> <td><code>CEIL</code>(<var>x</var>)</td> <td>Round <math> <mrow><mi>x</mi></mrow> </math> up to the nearest integer</td> </tr> <tr> <td><code>FLOOR</code>(<var>x</var>)</td> <td>Round <math> <mrow><mi>x</mi></mrow> </math> down to the nearest integer</td> </tr> <tr> <td><code>SIN</code>(<var>x</var>)</td> <td>Sine of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>COS</code>(<var>x</var>)</td> <td>Cosine of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>TAN</code>(<var>x</var>)</td> <td>Tangent of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>ASIN</code>(<var>x</var>)</td> <td>Inverse sine of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>ACOS</code>(<var>x</var>)</td> <td>Inverse cosine of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>ATAN</code>(<var>x</var>)</td> <td>Inverse tangent of <math> <mrow><mi>x</mi></mrow> </math> </td> </tr> <tr> <td><code>ATAN2</code>(<var>y</var>, <var>x</var>)</td> <td>Angle between <math> <mrow><mo>(</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo>)</mo></mrow> </math> and <math> <mrow><mo>(</mo><mn>1</mn><mo>,</mo><mn>0</mn><mo>)</mo></mrow> </math> </td> </tr>
</table>
<p>There are no functions for fixed-point addition and subtraction, because the ‘+’ and ‘-’ operators can add and subtract pairs of fixed-point operands.</p>
<p>Note that some operators or functions are meaningful when combining integers and fixed-point values. For example, ‘<code>2.0 * 3</code>’ is equivalent to ‘<code>MUL(2.0, 3.0)</code>’, and ‘<code>6.0 / 2</code>’ is equivalent to ‘<code>DIV(6.0, 2.0)</code>’. Be careful and think about what the operations mean when doing this sort of thing.</p>
<p>All of these fixed-point functions can take an optional final argument, which is the precision to use for that one operation. For example, ‘<code>MUL(6.0q8, 7.0q8, 8)</code>’ will evaluate to ‘<code>42.0q8</code>’ no matter what value is set as the current <code>Q</code> option. <code>rgbasm</code> <i>does not check precisions for consistency</i>, so nonsensical input like ‘<code>MUL(4.2q8, 6.9q12, 16)</code>’ will produce a nonsensical (but technically correct) result: “garbage in, garbage out”.</p>
<p>The <code>FMOD</code> function is used to get the remainder of the corresponding fixed-point division. The result has the same sign as the <i>dividend</i>; this is the opposite of how the integer modulo operator ‘%’ works!</p>
<p>The trigonometry functions (<code>SIN</code>, <code>COS</code>, <code>TAN</code>, etc) are defined in terms of a circle divided into 1.0 “turns” (equal to <math> <mrow><mn>2</mn><mo>π</mo></mrow> </math> radians, or 360 degrees).</p>
<p>These functions are useful for automatic generation of various tables. For example:</p> <pre>; Generate a table of 128 sine values
; from sin(0.0) included to sin(0.5) excluded,
; with amplitude scaled from [-1.0, 1.0] to [0.0, 128.0],
; then divided by 1.0 to round down to integer values.
FOR angle, 0.0, 0.5, 0.5 / 128
    db MUL(SIN(angle) + 1.0, 128.0 / 2) / 1.0
ENDR</pre> <h3>String expressions</h3>
<p>The most basic string expression is a string literal: any number of characters contained in double quotes (‘<code>&quot;for instance&quot;</code>’). The backslash character ‘<code>\</code>’ is special in that it causes the character following it to be “escaped”, meaning that it is treated differently from normal. There are a number of escape sequences you can use within a string:</p>
<table> <tr> <td><b>Sequence</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>‘<code>\\</code>’</td> <td>Backslash (escapes the escape character itself)</td> </tr> <tr> <td>‘<code>\&quot;</code>’</td> <td>Double quote (does not terminate a string)</td> </tr> <tr> <td>‘<code>\'</code>’</td> <td>Single quote (does not terminate a character literal)</td> </tr> <tr> <td>‘<code>\{</code>’</td> <td>Open curly brace (does not start interpolation)</td> </tr> <tr> <td>‘<code>\}</code>’</td> <td>Close curly brace (does not end interpolation)</td> </tr> <tr> <td>‘<code>\n</code>’</td> <td>Newline (ASCII $0A)</td> </tr> <tr> <td>‘<code>\r</code>’</td> <td>Carriage return (ASCII $0D)</td> </tr> <tr> <td>‘<code>\t</code>’</td> <td>Tab (ASCII $09)</td> </tr> <tr> <td>‘<code>\0</code>’</td> <td>Null (ASCII $00)</td> </tr>
</table>
<p>Multi-line string literals are contained in triple quotes (‘<code>&quot;&quot;&quot;for instance&quot;&quot;&quot;</code>’). Escape sequences work the same way in multi-line strings; however, literal newline characters will be included as-is, without needing to escape them with ‘<code>\r</code>’ or ‘<code>\n</code>’.</p>
<p>Raw string literals are prefixed by a hash ‘#’. Inside them, backslashes and braces are treated like regular characters, so they will not be expanded as macro arguments, interpolated symbols, or escape sequences. For example, the raw string ‘<code>#&quot;\t\1{s}\&quot;</code>’ is equivalent to the regular string ‘<code>&quot;\\t\\1\{s}\\&quot;</code>’. (Note that this prevents raw strings from including the double quote character.) Raw strings also may be contained in triple quotes for them to be multi-line, so they can include literal newline or quote characters (although still not three quotes in a row).</p>
<p>You can use the ‘++’ operator to concatenate two strings. ‘<code>&quot;str&quot; ++ &quot;ing&quot;</code>’ is equivalent to ‘<code>&quot;string&quot;</code>’, or to ‘<code>STRCAT(&quot;str&quot;, &quot;ing&quot;)</code>’.</p>
<p>You can use the ‘===’ and ‘!==’ operators to compare two strings. ‘<code>&quot;str&quot; === &quot;ing&quot;</code>’ is equivalent to ‘<code>STRCMP(&quot;str&quot;, &quot;ing&quot;) == 0</code>’, and ‘<code>&quot;str&quot; !== &quot;ing&quot;</code>’ is equivalent to ‘<code>STRCMP(&quot;str&quot;, &quot;ing&quot;) != 0</code>’.</p>
<p>The following functions operate on string expressions, and return strings themselves:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Operation</b></td> </tr> <tr> <td><code>STRCAT</code>(<var>strs...</var>)</td> <td>Concatenates <var>strs</var>.</td> </tr> <tr> <td><code>STRUPR</code>(<var>str</var>)</td> <td>Returns <var>str</var> with all ASCII letters (‘<code>a-z</code>’) in uppercase.</td> </tr> <tr> <td><code>STRLWR</code>(<var>str</var>)</td> <td>Returns <var>str</var> with all ASCII letters (‘<code>A-Z</code>’) in lowercase.</td> </tr> <tr> <td><code>STRSLICE</code>(<var>str</var>, <var>start</var>, <var>stop</var>)</td> <td>Returns a substring of <var>str</var> starting at <var>start</var> and ending at <var>stop</var> (exclusive). If <var>stop</var> is not specified, the substring continues to the end of <var>str</var>.</td> </tr> <tr> <td><code>STRRPL</code>(<var>str</var>, <var>old</var>, <var>new</var>)</td> <td>Returns <var>str</var> with each occurrence of the substring <var>old</var> replaced with <var>new</var>.</td> </tr> <tr> <td><code>STRFMT</code>(<var>fmt</var>, <var>args...</var>)</td> <td>Returns the string <var>fmt</var> with each ‘<code>%spec</code>’ pattern replaced by interpolating the format <var>spec</var> (using the same syntax as Symbol interpolation) with its corresponding argument in <var>args</var> (‘%%’ is replaced by the ‘%’ character).</td> </tr> <tr> <td><code>STRCHAR</code>(<var>str</var>, <var>idx</var>)</td> <td>Returns the substring of <var>str</var> for the charmap entry at <var>idx</var> with the current charmap. (<var>idx</var> counts charmap entries, not characters.)</td> </tr>
</table>
<p>The following functions take varying operands, and return strings:</p>
<table> <tr> <td><code>REVCHAR</code>(<var>vals...</var>)</td> <td>Returns the string that is mapped to <var>vals</var> with the current charmap. If there is no unique charmap entry for <var>vals</var>, an error occurs.</td> </tr> <tr> <td><code>READFILE</code>(<var>name</var>, <var>max</var>)</td> <td>Returns the contents of the file <var>name</var> as a string. Reads up to <var>max</var> bytes, or the entire contents if <var>max</var> is not specified. If the file isn't found in the current directory, the include-path list passed to rgbasm(1)'s <code>-I</code> option on the command line will be searched.</td> </tr>
</table>
<p>The following functions operate on string expressions, but return integers:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Operation</b></td> </tr> <tr> <td><code>STRLEN</code>(<var>str</var>)</td> <td>Returns the number of characters in <var>str</var>.</td> </tr> <tr> <td><code>STRCMP</code>(<var>str1</var>, <var>str2</var>)</td> <td>Compares <var>str1</var> and <var>str2</var> according to ASCII ordering of their characters. Returns -1 if <var>str1</var> is lower than <var>str2</var>, 1 if <var>str1</var> is greater than <var>str2</var>, or 0 if they match.</td> </tr> <tr> <td><code>STRFIND</code>(<var>str</var>, <var>sub</var>)</td> <td>Returns the first index of <var>sub</var> in <var>str</var>, or -1 if it's not present.</td> </tr> <tr> <td><code>STRRFIND</code>(<var>str</var>, <var>sub</var>)</td> <td>Returns the last index of <var>sub</var> in <var>str</var>, or -1 if it's not present.</td> </tr> <tr> <td><code>BYTELEN</code>(<var>str</var>)</td> <td>Returns the number of bytes in <var>str</var>. (Non-ASCII characters can be multiple bytes.)</td> </tr> <tr> <td><code>STRBYTE</code>(<var>str</var>, <var>idx</var>)</td> <td>Returns the byte value at <var>idx</var> in <var>str</var>.</td> </tr> <tr> <td><code>INCHARMAP</code>(<var>str</var>)</td> <td>Returns 1 if <var>str</var> has an entry in the current charmap, or 0 otherwise.</td> </tr> <tr> <td><code>CHARLEN</code>(<var>str</var>)</td> <td>Returns the number of charmap entries in <var>str</var> with the current charmap.</td> </tr> <tr> <td><code>CHARCMP</code>(<var>str1</var>, <var>str2</var>)</td> <td>Compares <var>str1</var> and <var>str2</var> according to their charmap entry values with the current charmap. Returns -1 if <var>str1</var> is lower than <var>str2</var>, 1 if <var>str1</var> is greater than <var>str2</var>, or 0 if they match.</td> </tr> <tr> <td><code>CHARSIZE</code>(<var>char</var>)</td> <td>Returns how many values are in the charmap entry for <var>char</var> with the current charmap.</td> </tr> <tr> <td><code>CHARVAL</code>(<var>char</var>, <var>idx</var>)</td> <td>Returns the value at <var>idx</var> of the charmap entry for <var>char</var>. <var>If</var> <var>idx</var> is not specified, <var>char</var> must have a single value, which is returned.</td> </tr>
</table>
<p>Note that indexes count starting from 0 at the beginning, or from -1 at the end. The characters of a string are counted by ‘<code>STRLEN</code>’; the charmap entries of a string are counted by ‘<code>CHARLEN</code>’; and the values of a charmap entry are counted by ‘<code>CHARSIZE</code>’.</p> <h3>Character maps</h3>
<p>When writing text strings that are meant to be displayed on the Game Boy, the character encoding in the ROM may need to be different than the source file encoding. For example, the tiles used for uppercase letters may be placed starting at tile index 128, which differs from ASCII starting at 65.</p>
<p>Character maps allow mapping strings or character literals to arbitrary sequences of numbers:</p> <pre>CHARMAP &quot;A&quot;, 42
CHARMAP ':)', 39
CHARMAP &quot;&lt;br&gt;&quot;, 13, 10
CHARMAP '&amp;euro;', $20ac</pre> <p>This would result in ‘<code>db &quot;Amen :)&lt;br&gt;&quot;</code>’ being equivalent to ‘<code>db 42, 109, 101, 110, 32, 39, 13, 10</code>’, and ‘<code>dw &quot;25&amp;euro;&quot;</code>’ being equivalent to ‘<code>dw 50, 53, $20ac</code>’.</p>
<p>Character mappings are matched greedily, so the longest applicable one will be mapped in a string. Any characters in the string without defined mappings will be copied directly, using the source file's encoding of characters to bytes.</p>
<p>It is possible to create multiple character maps and then switch between them as desired. This can be used to encode debug information in ASCII and use a different encoding for other purposes, for example. Initially, there is one character map called ‘main’ and it is automatically selected as the current character map from the beginning. There is also a character map stack that can be used to save and restore which character map is currently active.</p>
<table> <tr> <td><b>Command</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>NEWCHARMAP</code> <var>name</var></td> <td>Creates a new, empty character map called <var>name</var> and switches to it.</td> </tr> <tr> <td><code>NEWCHARMAP</code> <var>name</var>, <var>basename</var></td> <td>Creates a new character map called <var>name</var>, copied from character map <var>basename</var>, and switches to it.</td> </tr> <tr> <td><code>SETCHARMAP</code> <var>name</var></td> <td>Switch to character map <var>name</var>.</td> </tr> <tr> <td><code>PUSHC</code></td> <td>Push the current character map onto the stack.</td> </tr> <tr> <td><code>PUSHC</code> <var>name</var></td> <td>Push the current character map onto the stack and switch to character map <var>name</var>.</td> </tr> <tr> <td><code>POPC</code></td> <td>Pop a character map off the stack and switch to it.</td> </tr>
</table>
<p><b>Note</b>: Modifications to a character map take effect immediately from that point onward.</p> <h3>Other functions</h3>
<p>There are a few other functions that do things beyond numeric or string operations:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Operation</b></td> </tr> <tr> <td><code>DEF</code>(<var>symbol</var>)</td> <td>Returns 1 if <var>symbol</var> has been defined, 0 otherwise. String constants are not expanded within the parentheses.</td> </tr> <tr> <td><code>ISCONST</code>(<var>arg</var>)</td> <td>Returns 1 if <var>arg</var>'s value is known by RGBASM (e.g. if it can be an argument to <code>IF</code>), or 0 if only RGBLINK can compute its value.</td> </tr> <tr> <td><code>BANK</code>(<var>arg</var>)</td> <td>Returns a bank number. If <var>arg</var> is the symbol <code>@</code>, this function returns the bank of the current section. If <var>arg</var> is a string, it returns the bank of the section that has that name. If <var>arg</var> is a label, it returns the bank number the label is in. The result may be constant if <code>rgbasm</code> is able to compute it.</td> </tr> <tr> <td><code>SECTION</code>(<var>symbol</var>)</td> <td>Returns the name of the section that <var>symbol</var> is defined in. <var>symbol</var> must have been defined already. If <var>arg</var> is the symbol <code>@</code>, this function returns the name of the current section.</td> </tr> <tr> <td><code>SIZEOF</code>(<var>arg</var>)</td> <td>If <var>arg</var> is a string, this function returns the size of the section named <var>arg</var>. If <var>arg</var> is a section type keyword, it returns the size of that section type. The result is not constant, since only RGBLINK can compute its value. If <var>arg</var> is an 8-bit or 16-bit register, it returns the size of that register.</td> </tr> <tr> <td><code>STARTOF</code>(<var>arg</var>)</td> <td>If <var>arg</var> is a string, this function returns the starting address of the section named <var>arg</var>. If <var>arg</var> is a section type keyword, it returns the starting address of that section type. The result is not constant, since only RGBLINK can compute its value.</td> </tr>
</table> <h2>SECTIONS</h2>
<p>Before you can start writing code, you must define a section. This tells the assembler what kind of information follows and where to put it.</p>

<p><code>SECTION <var>name</var>, <var>type</var></code></p>
<p><code>SECTION <var>name</var>, <var>type</var>, <var>options</var></code></p>
<p><code>SECTION <var>name</var>, <var>type</var>[<var>addr</var>]</code></p>
<p><code>SECTION <var>name</var>, <var>type</var>[<var>addr</var>], <var>options</var></code></p>
<p><var>name</var> is a string enclosed in double quotes, which is the name of the section. If the type doesn't match, an error occurs. Each section must have a unique name, even across different source files, or the linker will treat it as an error.</p>
<p>Possible section <var>type</var>s are as follows:</p>
<dl> 
<dt><code>ROM0</code></dt> 
<dd>A ROM section. <var>addr</var> can range from $0000 to $3FFF, or $0000 to $7FFF if tiny ROM mode is enabled in the linker.</dd> 
<dt><code>ROMX</code></dt> 
<dd>A banked ROM section. <var>addr</var> can range from $4000 to $7FFF. Becomes an alias for <code>ROM0</code> if tiny ROM mode is enabled in the linker.</dd> 
<dt><code>VRAM</code></dt> 
<dd>A banked video RAM section. <var>addr</var> can range from $8000 to $9FFF. <var>bank</var> can be 0 or 1, but bank 1 is unavailable if DMG mode is enabled in the linker.</dd> 
<dt><code>SRAM</code></dt> 
<dd>A banked external (save) RAM section. <var>addr</var> can range from $A000 to $BFFF.</dd> 
<dt><code>WRAM0</code></dt> 
<dd>A general-purpose RAM section. <var>addr</var> can range from $C000 to $CFFF, or $C000 to $DFFF if WRAM0 mode is enabled in the linker.</dd> 
<dt><code>WRAMX</code></dt> 
<dd>A banked general-purpose RAM section. <var>addr</var> can range from $D000 to $DFFF. <var>bank</var> can range from 1 to 7. Becomes an alias for <code>WRAM0</code> if WRAM0 mode is enabled in the linker.</dd> 
<dt><code>OAM</code></dt> 
<dd>An object attribute RAM section. <var>addr</var> can range from $FE00 to $FE9F.</dd> 
<dt><code>HRAM</code></dt> 
<dd>A high RAM section. <var>addr</var> can range from $FF80 to $FFFE.</dd>
</dl>
<p>RGBDS produces ROMs, which means that code and data can only be placed in <code>ROM0</code> and <code>ROMX</code> sections. The other RAM section types are for statically allocated labels. If you need code or data in RAM, you will need to copy it from ROM to RAM yourself. See RAM code for an example of how to conveniently do that with a <code>LOAD</code> block.</p>
<p><var>option</var>s are comma-separated and may include:</p>
<dl> 
<dt><code>BANK</code>[<var>bank</var>]</dt> 
<dd>Specify which <var>bank</var> for the linker to place the section in. See above for possible values for <var>bank</var>, depending on <var>type</var>.</dd> 
<dt><code>ALIGN</code>[<var>align</var>, <var>offset</var>]</dt> 
<dd>Place the section at an address whose <var>align</var> least-significant bits are equal to <var>offset</var>. Note that <code>ALIGN</code>[<var>align</var>] is a shorthand for <code>ALIGN</code>[<var>align</var>, 0]. This option can be used with [<var>addr</var>], as long as they don't contradict each other. It's also possible to request alignment in the middle of a section; see Requesting alignment below.</dd>
</dl>
<p>If [<var>addr</var>] is not specified, the section is considered “floating”; the linker will automatically calculate an appropriate address for the section. Similarly, if <code>BANK</code>[<var>bank</var>] is not specified, the linker will automatically find a bank with enough space.</p>
<p>Sections can also be placed by using a linker script file. The format is described in rgblink(5). They allow the user to place floating sections in the desired bank in the order specified in the script. This is useful if the sections can't be placed at an address manually because the size may change, but they have to be together.</p>
<p>Section examples:</p>
<ul> <li> <pre>SECTION &quot;Cool Stuff&quot;, ROMX</pre> <p>This switches to the section called “CoolStuff”, creating it if it doesn't already exist. It can end up in any ROM bank. Code and data may follow.</p> </li> <li>If it is needed, the base address of the section can be specified: <pre>SECTION &quot;Cool Stuff&quot;, ROMX[$4567]</pre> </li> <li>An example with a fixed bank: <pre>SECTION &quot;Cool Stuff&quot;, ROMX[$4567], BANK[3]</pre> </li> <li>And if you want to force only the section's bank, and not its position within the bank, that's also possible: <pre>SECTION &quot;Cool Stuff&quot;, ROMX, BANK[7]</pre> </li> <li>Alignment examples: The first one could be useful for defining an OAM buffer to be DMA'd, since it must be aligned to 256 bytes. The second could also be appropriate for GBC HDMA, or for an optimized copy code that requires alignment. <pre>SECTION &quot;OAM Data&quot;, WRAM0, ALIGN[8] ; align to 256 bytes
SECTION &quot;VRAM Data&quot;, ROMX, BANK[2], ALIGN[4] ; align to 16 bytes</pre> </li>
</ul>
<p>The current section can be ended without starting a new section by using <code>ENDSECTION</code>. This directive will clear the section context, so you can no longer write code until you start another section. It can be useful to avoid accidentally defining code or data in the wrong section.</p> <h3>Section stack</h3>
<p><code>POPS</code> and <code>PUSHS</code> provide the interface to the section stack. The number of entries in the stack is limited only by the amount of memory in your machine.</p>
<p><code>PUSHS</code> will push the current section context on the section stack. <code>POPS</code> can then later be used to restore it. Useful for defining sections in included files when you don't want to override the section context at the point the file was included.</p>
<p><code>PUSHS</code> can also take the same arguments as <code>SECTION</code>, in order to push the current section context and define a new section at the same time:</p> <pre>SECTION &quot;Code&quot;, ROM0
Function:
    ld a, 42
    PUSHS &quot;Variables&quot;, WRAM0
        wAnswer: db
    POPS
    ld [wAnswer], a</pre> <h3>RAM code</h3>
<p>Sometimes you want to have some code (or data) in RAM, e.g. for self-modifying code. But you can't just put it directly in a RAM section; you have to store it in ROM and copy it to RAM at some point. This means that the code will be executed at a different address range than where it's defined, which can be inconvenient for references to labels within that code. This situation is what <code>LOAD</code> blocks are designed for. Here's an example of how to use them:</p> <pre>SECTION &quot;LOAD example&quot;, ROMX
CopyCode:
    ld de, RAMCode
    ld hl, RAMLocation
    ld c, RAMCode.end - RAMCode
.loop
    ld a, [de]
    inc de
    ld [hli], a
    dec c
    jr nz, .loop
    ret

RAMCode:
  LOAD &quot;RAM code&quot;, WRAM0
RAMLocation:
    ld hl, .string
    ld de, $9864
.copy
    ld a, [hli]
    ld [de], a
    inc de
    and a
    jr nz, .copy
    ret

.string
    db &quot;Hello World!\0&quot;
  ENDL
.end</pre> <p>A <code>LOAD</code> block feels similar to a <code>SECTION</code> declaration because it creates a new one. All data and code generated within such a block is placed in the current section like usual, but all labels are created as if they were placed in this newly-created section.</p>
<p>In the example above, all of the code and data will end up in the “LOAD example” section. You will notice the ‘RAMCode’ and ‘RAMLocation’ labels. The former is situated in ROM, where the code is stored, the latter in RAM, where the code will be loaded.</p>
<p>You cannot nest <code>LOAD</code> blocks, nor can you change or stop the current section within them.</p>
<p>The current <code>LOAD</code> block can be ended by using <code>ENDL</code>. This directive is only necessary if you want to resume writing code in its containing ROM section. Any of <code>LOAD</code>, <code>SECTION</code>, <code>ENDSECTION</code>, or <code>POPS</code> will end the current <code>LOAD</code> block before performing its own function.</p>
<p><code>LOAD</code> blocks can use the <code>UNION</code> or <code>FRAGMENT</code> modifiers as described in Unionized sections below.</p> <h3>Unionized sections</h3>
<p>When you're tight on RAM, you may want to define overlapping static memory allocations, as explained in the Allocating overlapping spaces in RAM section. However, a <code>UNION</code> only works within a single file, so it can't be used e.g. to define temporary variables across several files, all of which use the same statically allocated memory. Unionized sections solve this problem. To declare a unionized section, add a <code>UNION</code> keyword after the <code>SECTION</code> one; the declaration is otherwise not different. Unionized sections follow some different rules from normal sections:</p>
<ul> <li>The same unionized section (i.e. having the same name) can be declared several times per <code>rgbasm</code> invocation, and across several invocations. Different declarations are treated and merged identically whether within the same invocation, or different ones.</li> <li>If one section has been declared as unionized, all sections with the same name must be declared unionized as well.</li> <li>All declarations must have the same type. For example, even if rgblink(1)'s <code>-w</code> flag is used, <code>WRAM0</code> and <code>WRAMX</code> types are still considered different.</li> <li>Different constraints (alignment, bank, etc.) can be specified for each unionized section declaration, but they must all be compatible. For example, alignment must be compatible with any fixed address, all specified banks must be the same, etc.</li> <li>Unionized sections cannot have type <code>ROM0</code> or <code>ROMX</code>.</li>
</ul>
<p>Different declarations of the same unionized section are not appended, but instead overlaid on top of each other, just like Allocating overlapping spaces in RAM. Similarly, the size of an unionized section is the largest of all its declarations.</p> <h3>Section fragments</h3>
<p>Section fragments are sections with a small twist: when several fragments with the same name are encountered, they are concatenated into one section instead of producing an error, even across multiple object files. This works within the same file (paralleling the behavior &quot;plain&quot; sections has in previous versions), but also across object files. To declare a section fragment, add a <code>FRAGMENT</code> keyword after the <code>SECTION</code> one; the declaration is otherwise not different. However, similarly to Unionized sections, some rules must be followed:</p>
<ul> <li>If one section has been declared as fragment, all sections with the same name must be declared fragments as well.</li> <li>All declarations must have the same type. For example, even if rgblink(1)'s <code>-w</code> flag is used, <code>WRAM0</code> and <code>WRAMX</code> types are still considered different.</li> <li>Different constraints (alignment, bank, etc.) can be specified for each section fragment declaration, but they must all be compatible. For example, alignment must be compatible with any fixed address, all specified banks must be the same, etc.</li> <li>A section fragment may not be unionized; after all, that wouldn't make much sense.</li>
</ul>
<p>When RGBASM merges two fragments, the one encountered later is appended to the one encountered earlier.</p>
<p>When RGBLINK merges two fragments, the one whose file was specified last is appended to the one whose file was specified first. For example, assuming ‘<code>bar.o</code>’, ‘<code>baz.o</code>’, and ‘<code>foo.o</code>’ all contain a fragment with the same name, the command</p>
<p><code>rgblink -o rom.gb baz.o foo.o bar.o</code></p><p>would produce the fragment from ‘<code>baz.o</code>’ first, followed by the one from ‘<code>foo.o</code>’, and the one from ‘<code>bar.o</code>’ last.</p><h3>Fragment literals</h3>
<p>Fragment literals are useful for short blocks of code or data that are only referenced once. They are section fragments created by surrounding instructions or directives with ‘<code>[[</code>’ double brackets ‘<code>]]</code>’, without a separate <code>SECTION FRAGMENT</code> declaration.</p>
<p>The content of a fragment literal becomes a <code>SECTION FRAGMENT</code>, sharing the same name and bank as its parent ROM section, but without any other constraints. The parent section also becomes a <code>FRAGMENT</code> if it was not one already, so that it can be merged with its fragment literals. RGBLINK merges the fragments in no particular order.</p>
<p>A fragment literal can take the place of any 16-bit integer constant ‘<code>n16</code>’ from the gbz80(7) documentation, as well as a <code>DW</code> item. The fragment literal then evaluates to its starting address. For example, you can <code>CALL</code> or <code>JP</code> to a fragment literal.</p>
<p>This code using named labels:</p> <pre>DataTable:
    dw First
    dw Second
    dw Third
First:  db 1
Second: db 4
Third:  db 9
Routine:
    push hl
    ld hl, Left
    jr z, .got_it
    ld hl, Right
.got_it
    call .print
    pop hl
    ret
.print:
    ld de, $1003
    ld bc, STARTOF(VRAM)
    jp Print
Left:  db &quot;left\0&quot;
Right: db &quot;right\0&quot;</pre> <p>is equivalent to this code using fragment literals:</p> <pre>DataTable:
    dw [[ db 1 ]]
    dw [[ db 4 ]]
    dw [[ db 9 ]]
Routine:
    push hl
    ld hl, [[ db &quot;left\0&quot; ]]
    jr z, .got_it
    ld hl, [[ db &quot;right\0&quot; ]]
.got_it
    call [[
        ld de, $1003
        ld bc, STARTOF(VRAM)
        jp Print
    ]]
    pop hl
    ret</pre> <p>The difference is that the example using fragment literals does not declare a particular order for its pieces.</p>
<p>Fragment literals can be arbitrarily nested, so extreme use cases are <i>technically</i> possible. This code using named labels:</p> <pre>dw FortyTwo
FortyTwo:
    call Sub1
    jr Sub2
Sub1:
    ld a, [Twenty]
    ret
Twenty: db 20
Sub2:
    jp Sub3
Sub3:
    call Sub1
    inc a
    add a
    ret</pre> <p>is equivalent to this code using fragment literals:</p> <pre>dw [[
    call [[
        Sub1: ld a, [ [[db 20]] ] :: ret
    ]]
    jr [[
        jp [[ call Sub1 :: inc a :: add a :: ret ]]
    ]]
]]</pre> <h2>SYMBOLS</h2>
<p>RGBDS supports several types of symbols:</p>
<dl> 
<dt><b>Label</b></dt> 
<dd>Numeric symbol designating a memory location. May or may not have a value known at assembly time.</dd> 
<dt><b>Constant</b></dt> 
<dd>Numeric symbol whose value has to be known at assembly time.</dd> 
<dt><b>Macro</b></dt> 
<dd>A block of <code>rgbasm</code> code that can be invoked later.</dd> 
<dt><b>String</b></dt> 
<dd>A text string that can be expanded later, similarly to a macro.</dd>
</dl>
<p>Symbol names can contain ASCII letters, numbers, underscores ‘_’, hashes ‘#’, dollar signs ‘$’, and at signs ‘@’. However, they must begin with either a letter or an underscore. Additionally, label names can contain up to a single dot ‘<code>.</code>’, which may not be the first character.</p>
<p>A symbol cannot have the same name as a reserved keyword, unless its name is a “raw identifier” prefixed by a hash ‘#’. For example, ‘<code>#load</code>’ denotes a symbol named ‘<code>load</code>’, and ‘<code>#LOAD</code>’ denotes a different symbol named ‘<code>LOAD</code>’; in both cases the ‘#’ prevents them from being treated as the keyword <code>LOAD</code>.</p> <h3>Labels</h3>
<p>One of the assembler's main tasks is to keep track of addresses for you, so you can work with meaningful names instead of “magic” numbers. Labels enable just that: a label ties a name to a specific location within a section. A label resolves to a bank and address, determined at the same time as its parent section's (see further in this section).</p>
<p>A label is defined by writing its name at the beginning of a line, followed by one or two colons, without any whitespace between the label name and the colon(s). Declaring a label (global or local) with two colons ‘<code>::</code>’ will define and <code>EXPORT</code> it at the same time. (See Exporting and importing symbols below). When defining a local label, the colon can be omitted, and <code>rgbasm</code> will act as if there was only one.</p>
<p>A label is said to be <i>local</i> if its name contains a dot ‘<code>.</code>’; otherwise, it is said to be <i>global</i> (not to be mistaken with “exported”, explained in Exporting and importing symbols below). More than one dot in label names is not allowed.</p>
<p>For convenience, local labels can use a shorthand syntax: when a symbol name starting with a dot is found (for example, inside an expression, or when declaring a label), then the current “label scope” is implicitly prepended.</p>
<p>Defining a global label sets it as the current “label scope”, until the next global label definition, or the end of the current section.</p>
<p>Here are some examples of label definitions:</p> <pre>GlobalLabel:
AnotherGlobal:
.locallabel ; This defines &quot;AnotherGlobal.locallabel&quot;
.another_local:
AnotherGlobal.with_another_local:
ThisWillBeExported:: ; Note the two colons
ThisWillBeExported.too::</pre> <p>In a numeric expression, a label evaluates to its address in memory. (To obtain its bank, use the ‘<code>BANK()</code>’ function described in Other functions). For example, given the following, ‘<code>ld de, vPlayerTiles</code>’ would be equivalent to ‘<code>ld de, $80C0</code>’ assuming the section ends up at $80C0:</p> <pre>SECTION &quot;Player tiles&quot;, VRAM
vPlayerTiles:
    ds 6 * 16
.end</pre> <p>A label's location (and thus value) is usually not determined until the linking stage, so labels usually cannot be used as constants. However, if the section in which the label is defined has a fixed base address, its value is known at assembly time.</p>
<p>Also, while <code>rgbasm</code> obviously can compute the difference between two labels if both are constant, it is also able to compute the difference between two non-constant labels if they both belong to the same section, such as ‘<code>PlayerTiles</code>’ and ‘<code>PlayerTiles.end</code>’ above.</p> <h3>Anonymous labels</h3>
<p>Anonymous labels are useful for short blocks of code. They are defined like normal labels, but without a name before the colon. Anonymous labels are independent of label scoping, so defining one does not change the scoped label, and referencing one is not affected by the current scoped label.</p>
<p>Anonymous labels are referenced using a colon ‘<code>:</code>’ followed by pluses ‘<code>+</code>’ or minuses ‘<code>-</code>’. Thus <code>:+</code> references the next one after the expression, <code>:++</code> the one after that; <code>:-</code> references the one before the expression; and so on.</p> <pre>    ld hl, :++
:   ld a, [hli] ; referenced by &quot;jr nz&quot;
    ldh [c], a
    dec c
    jr nz, :-
    ret

:   ; referenced by &quot;ld hl&quot;
    dw $7FFF, $1061, $03E0, $58A5</pre> <h3>Variables</h3>
<p>An equal sign ‘=’ is used to define mutable numeric symbols. Unlike the other symbols described below, variables can be redefined. This is useful for internal symbols in macros, for counters, etc.</p> <pre>DEF ARRAY_SIZE EQU 4
DEF COUNT = 2
DEF COUNT = 3
DEF COUNT = ARRAY_SIZE + COUNT
DEF COUNT *= 2
; COUNT now has the value 14</pre> <p>Note that colons ‘<code>:</code>’ following the name are not allowed.</p>
<p>Variables can be conveniently redefined by compound assignment operators like in C:</p>
<table> <tr> <td><b>Operator</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>+= -=</code></td> <td>Compound plus/minus</td> </tr> <tr> <td><code>*= /= %=</code></td> <td>Compound multiply/divide/modulo</td> </tr> <tr> <td><code>&lt;&lt;= &gt;&gt;=</code></td> <td>Compound shift left/right</td> </tr> <tr> <td><code>&amp;= |= ^=</code></td> <td>Compound and/or/xor</td> </tr>
</table>
<p>Examples:</p> <pre>DEF x = 10
DEF x += 1    ; x == 11
DEF y = x - 1 ; y == 10
DEF y *= 2    ; y == 20
DEF y &gt;&gt;= 1   ; y == 10
DEF x ^= y    ; x == 1</pre> <p>Declaring a variable with <code>EXPORT DEF</code> or <code>EXPORT REDEF</code> will define and <code>EXPORT</code> it at the same time. (See Exporting and importing symbols below).</p> <h3>Numeric constants</h3>
<p><code>EQU</code> is used to define numeric constant symbols. Unlike ‘=’ above, constants defined this way cannot be redefined. These constants can be used for unchanging values such as properties of the hardware.</p> <pre>def SCREEN_WIDTH  equ 160 ; In pixels
def SCREEN_HEIGHT equ 144</pre> <p>Note that colons ‘<code>:</code>’ following the name are not allowed.</p>
<p>If you <i>really</i> need to, the <code>REDEF</code> keyword will define or redefine a numeric constant symbol. (It can also be used for variables, although it's not necessary since they are mutable.) This can be used, for example, to update a constant using a macro, without making it mutable in general.</p> <pre>    def NUM_ITEMS equ 0
MACRO add_item
    redef NUM_ITEMS equ NUM_ITEMS + 1
    def ITEM_{02x:NUM_ITEMS} equ \1
ENDM
    add_item 1
    add_item 4
    add_item 9
    add_item 16
    assert NUM_ITEMS == 4
    assert ITEM_04 == 16</pre> <p>Declaring a numeric constant with <code>EXPORT DEF</code> or <code>EXPORT REDEF</code> will define and <code>EXPORT</code> it at the same time. (See Exporting and importing symbols below).</p> <h3>Offset constants</h3>
<p>The RS group of commands is a handy way of defining structure offsets:</p> <pre>               RSRESET
DEF str_pStuff RW   1
DEF str_tData  RB   256
DEF str_bCount RB   1
DEF str_SIZEOF RB   0</pre> <p>The example defines four constants as if by:</p> <pre>DEF str_pStuff EQU 0
DEF str_tData  EQU 2
DEF str_bCount EQU 258
DEF str_SIZEOF EQU 259</pre> <p>There are five commands in the RS group of commands:</p>
<table> <tr> <td><b>Command</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>RSRESET</code></td> <td>Equivalent to ‘<code>RSSET 0</code>’.</td> </tr> <tr> <td><code>RSSET</code> <var>constexpr</var></td> <td>Sets the <code>_RS</code> counter to <var>constexpr</var>.</td> </tr> <tr> <td><code>DEF</code> <var>name</var> <code>RB</code> <var>constexpr</var></td> <td>Sets <var>name</var> to <code>_RS</code> and then adds <var>constexpr</var> to <code>_RS</code>.</td> </tr> <tr> <td><code>DEF</code> <var>name</var> <code>RW</code> <var>constexpr</var></td> <td>Sets <var>name</var> to <code>_RS</code> and then adds <var>constexpr</var> * 2 to <code>_RS</code>.</td> </tr> <tr> <td><code>DEF</code> <var>name</var> <code>RL</code> <var>constexpr</var></td> <td>Sets <var>name</var> to <code>_RS</code> and then adds <var>constexpr</var> * 4 to <code>_RS</code>.</td> </tr>
</table>
<p>If the <var>constexpr</var> argument to <code>RB</code>, <code>RW</code>, or <code>RL</code> is omitted, it's assumed to be 1.</p>
<p>Note that colons ‘<code>:</code>’ following the name are not allowed.</p>
<p>Declaring an offset constant with <code>EXPORT DEF</code> will define and <code>EXPORT</code> it at the same time. (See Exporting and importing symbols below).</p> <h3>String constants</h3>
<p><code>EQUS</code> is used to define string constant symbols. Wherever the assembler reads a string constant, it gets <i>expanded</i>: the symbol's name is replaced with its contents, similarly to <code>#define</code> in the C programming language. This expansion is disabled in a few contexts: ‘<code>DEF(name)</code>’, ‘<code>DEF name EQU/=/EQUS/etc ...</code>’, ‘<code>REDEF name EQU/=/EQUS/etc ...</code>’, ‘<code>FOR name, ...</code>’, ‘<code>PURGE name</code>’, and ‘<code>MACRO name</code>’ will not expand string constants in their names. Expansion is also disabled if the string constant's name is a raw identifier prefixed by a hash ‘#’.</p> <pre>DEF COUNTREG EQUS &quot;[hl+]&quot;
    ld a, COUNTREG

DEF PLAYER_NAME EQUS &quot;\&quot;John\&quot;&quot;
    db PLAYER_NAME</pre> <p>This will be interpreted as:</p> <pre>    ld a, [hl+]
    db &quot;John&quot;</pre> <p>String constants can also be used to define small one-line macros:</p> <pre>DEF pusha EQUS &quot;push af\npush bc\npush de\npush hl\n&quot;</pre> <p>Note that colons ‘<code>:</code>’ following the name are not allowed.</p>
<p>String constants, like numeric constants, cannot be redefined. However, the <code>REDEF</code> keyword will define or redefine a string constant symbol. For example:</p> <pre>DEF s EQUS &quot;Hello, &quot;
REDEF s EQUS &quot;{s}world!&quot;
; prints &quot;Hello, world!&quot;
PRINTLN &quot;{s}\n&quot;</pre> <p>String constants can't be exported or imported.</p>
<p><b>Important note</b>: When a string constant is expanded, its expansion may contain another string constant, which will be expanded as well, and may be recursive. If this creates an infinite loop, <code>rgbasm</code> will error out once a certain depth is reached (see the <code>-r</code> command-line option in rgbasm(1)). The same problem can occur if the expansion of a string constant invokes a macro, which itself expands.</p> <h3>Macros</h3>
<p>One of the best features of an assembler is the ability to write macros for it. Macros can be called with arguments, and can react depending on input using <code>IF</code> constructs.</p> <pre>MACRO my_macro
    ld a, 80
    call MyFunc
ENDM</pre> <p>The example above defines ‘<code>my_macro</code>’ as a new macro. String constants are not expanded within the name of the macro.</p>
<p>Macros can't be exported or imported.</p>
<p>Nesting macro definitions is not possible, so this won't work:</p> <pre>MACRO outer
    MACRO inner
        PRINTLN &quot;Hello!&quot;
    ENDM ; this actually ends the 'outer' macro...
ENDM     ; ...and then this is a syntax error!</pre> <p>But you can work around this limitation using <code>EQUS</code>, so this will work:</p> <pre>MACRO outer
    DEF definition EQUS &quot;MACRO inner\nPRINTLN \&quot;Hello!\&quot;\nENDM&quot;
    definition
    PURGE definition
ENDM</pre> <p>More about how to define and invoke macros is described in THE MACRO LANGUAGE below.</p> <h3>Exporting and importing symbols</h3>
<p>Importing and exporting of symbols is a feature that is very useful when your project spans many source files and, for example, you need to jump to a routine defined in another file.</p>
<p>Exporting of symbols has to be done manually, importing is done automatically if <code>rgbasm</code> finds a symbol it does not know about.</p>
<p>The following will cause <var>symbol1</var>, <var>symbol2</var> and so on to be accessible to other files during the link process:</p>
<p><code><code>EXPORT</code> <var>symbol1</var> [, <var>symbol2</var>, ...]</code></p>
<p>For example, if you have the following three files:</p>
<p>‘<code>a.asm</code>’:</p> <pre>SECTION &quot;a&quot;, WRAM0
LabelA:</pre> <p>‘<code>b.asm</code>’:</p> <pre>SECTION &quot;b&quot;, WRAM0
ExportedLabelB1::
ExportedLabelB2:
    EXPORT ExportedLabelB2</pre> <p>‘<code>c.asm</code>’:</p> <pre>SECTION &quot;C&quot;, ROM0[0]
    dw LabelA
    dw ExportedLabelB1
    dw ExportedLabelB2</pre> <p>Then ‘<code>c.asm</code>’ can use ‘<code>ExportedLabelB1</code>’ and ‘<code>ExportedLabelB2</code>’, but not ‘<code>LabelA</code>’, so linking them together will fail:</p> <pre>$ rgbasm -o a.o a.asm
$ rgbasm -o b.o b.asm
$ rgbasm -o c.o c.asm
$ rgblink a.o b.o c.o
error: Undefined symbol &quot;LabelA&quot;
    at c.asm(2)
Linking failed with 1 error</pre> <h3>Purging symbols</h3>
<p><code>PURGE</code> allows you to completely remove a symbol from the symbol table, as if it had never been defined.</p> <pre>DEF value EQU 42
PURGE value
DEF value EQUS &quot;I'm a string now&quot;
ASSERT DEF(value)
PURGE value
ASSERT !DEF(value)</pre> <p>Be <i>very</i> careful when purging symbols that have been referenced in section data, or that have been exported, because it could result in unpredictable errors if something depends on the missing symbol (for example, expressions the linker needs to calculate). Purging labels at all is <i>not</i> recommended.</p>
<p>String constants are not expanded within the symbol names.</p> <h3>Predeclared symbols</h3>
<p>The following symbols are defined by the assembler:</p>
<table> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Contents</b></td> </tr> <tr> <td><code>@</code></td> <td><code>EQU</code></td> <td>PC value (essentially, the current memory address)</td> </tr> <tr> <td>.</td> <td><code>EQUS</code></td> <td>The current global label scope</td> </tr> <tr> <td><code>..</code></td> <td><code>EQUS</code></td> <td>The current local label scope</td> </tr> <tr> <td><code>__SCOPE__</code></td> <td><code>EQUS</code></td> <td>The innermost current label scope level (empty,., or ..)</td> </tr> <tr> <td><code>_RS</code></td> <td><code>=</code></td> <td>_RS Counter</td> </tr> <tr> <td><code>_NARG</code></td> <td><code>EQU</code></td> <td>Number of arguments passed to macro, updated by <code>SHIFT</code></td> </tr> <tr> <td><code>__ISO_8601_LOCAL__</code></td> <td><code>EQUS</code></td> <td>ISO 8601 timestamp (local)</td> </tr> <tr> <td><code>__ISO_8601_UTC__</code></td> <td><code>EQUS</code></td> <td>ISO 8601 timestamp (UTC)</td> </tr> <tr> <td><code>__UTC_YEAR__</code></td> <td><code>EQU</code></td> <td>Today's year</td> </tr> <tr> <td><code>__UTC_MONTH__</code></td> <td><code>EQU</code></td> <td>Today's month number, 1–12</td> </tr> <tr> <td><code>__UTC_DAY__</code></td> <td><code>EQU</code></td> <td>Today's day of the month, 1–31</td> </tr> <tr> <td><code>__UTC_HOUR__</code></td> <td><code>EQU</code></td> <td>Current hour, 0–23</td> </tr> <tr> <td><code>__UTC_MINUTE__</code></td> <td><code>EQU</code></td> <td>Current minute, 0–59</td> </tr> <tr> <td><code>__UTC_SECOND__</code></td> <td><code>EQU</code></td> <td>Current second, 0–59</td> </tr> <tr> <td><code>__RGBDS_MAJOR__</code></td> <td><code>EQU</code></td> <td>Major version number of RGBDS</td> </tr> <tr> <td><code>__RGBDS_MINOR__</code></td> <td><code>EQU</code></td> <td>Minor version number of RGBDS</td> </tr> <tr> <td><code>__RGBDS_PATCH__</code></td> <td><code>EQU</code></td> <td>Patch version number of RGBDS</td> </tr> <tr> <td><code>__RGBDS_RC__</code></td> <td><code>EQU</code></td> <td>Release candidate ID of RGBDS, not defined for final releases</td> </tr> <tr> <td><code>__RGBDS_VERSION__</code></td> <td><code>EQUS</code></td> <td>Version of RGBDS, as printed by ‘<code>rgbasm --version</code>’</td> </tr>
</table>
<p>The current time values will be taken from the <code>SOURCE_DATE_EPOCH</code> environment variable if that is defined as a UNIX timestamp. Refer to the spec at <a href="https://reproducible-builds.org/docs/source-date-epoch/">reproducible-builds.org</a>.</p> <h2>DEFINING DATA</h2> <h3>Defining constant data in ROM</h3>
<p><code>DB</code> defines a list of bytes that will be stored in the final image. Ideal for tables and text.</p> <pre>DB 1,2,3,4,&quot;This is a string&quot;</pre> <p>Alternatively, you can use <code>DW</code> to store a list of words (16-bit) or <code>DL</code> to store a list of double-words/longs (32-bit). Both of these write their data in little-endian byte order; for example, ‘<code>dw $CAFE</code>’ is equivalent to ‘<code>db $FE, $CA</code>’ and not ‘<code>db $CA, $FE</code>’.</p>
<p>Strings are handled a little specially: they first undergo charmap conversion (see Character maps), then each resulting character is output individually. For example, under the default charmap, the following two lines are identical:</p> <pre>DW &quot;Hello!&quot;
DW &quot;H&quot;, &quot;e&quot;, &quot;l&quot;, &quot;l&quot;, &quot;o&quot;, &quot;!&quot;</pre> <p>If you do not want this special handling, enclose the string in parentheses.</p>
<p><code>DS</code> can also be used to fill a region of memory with some repeated values. For example:</p> <pre>; outputs 3 bytes: $AA, $AA, $AA
DS 3, $AA
; outputs 7 bytes: $BB, $CC, $BB, $CC, $BB, $CC, $BB
DS 7, $BB, $CC</pre> <p>You can also use <code>DB</code>, <code>DW</code> and <code>DL</code> without arguments. This works exactly like <code>DS 1</code>, <code>DS 2</code> and <code>DS 4</code> respectively. Consequently, no-argument <code>DB</code>, <code>DW</code> and <code>DL</code> can be used in a <code>WRAM0</code> / <code>WRAMX</code> / <code>HRAM</code> / <code>VRAM</code> / <code>SRAM</code> section.</p> <h3>Including binary data files</h3>
<p>You probably have some graphics, level data, etc. you'd like to include. Use <code>INCBIN</code> to include a raw binary file as it is. If the file isn't found in the current directory, the include-path list passed to rgbasm(1)'s <code>-I</code> option on the command line will be searched.</p> <pre>INCBIN &quot;titlepic.bin&quot;
INCBIN &quot;sprites/hero.bin&quot;</pre> <p>You can also include only part of a file with <code>INCBIN</code>. The example below includes 256 bytes from data.bin, starting from byte 78.</p> <pre>INCBIN &quot;data.bin&quot;, 78, 256</pre> <p>The length argument is optional. If only the start position is specified, the bytes from the start position until the end of the file will be included.</p> <h3>Statically allocating space in RAM</h3>
<p><code>DS</code> statically allocates a number of empty bytes. This is the preferred method of allocating space in a RAM section. You can also use <code>DB</code>, <code>DW</code> and <code>DL</code> without any arguments instead (see Defining constant data in ROM below).</p> <pre>DS 42 ; Allocates 42 bytes</pre> <p>Empty space in RAM sections will not be initialized. In ROM sections, it will be filled with the value passed to the <code>-p</code> command-line option, except when using overlays with <code>-O</code>.</p>
<p>Instead of an exact number of bytes, you can specify <code>ALIGN</code>[<var>align</var>, <var>offset</var>] to allocate however many bytes are required to align the subsequent data. Thus, ‘<code>DS ALIGN</code>[<var>align</var>, <var>offset</var>], ...’ is equivalent to ‘<code>DS</code> <var>n</var>, ...’ followed by ‘<code>ALIGN</code>[<var>align</var>, <var>offset</var>]’, where <var>n</var> is the minimum value needed to satisfy the <code>ALIGN</code> constraint (see Requesting alignment below). Note that <code>ALIGN</code>[<var>align</var>] is a shorthand for <code>ALIGN</code>[<var>align</var>, 0].</p> <h3>Allocating overlapping spaces in RAM</h3>
<p>Unions allow multiple static memory allocations to overlap, like unions in C. This does not increase the amount of memory available, but allows re-using the same memory region for different purposes.</p>
<p>A union starts with a <code>UNION</code> keyword, and ends at the corresponding <code>ENDU</code> keyword. <code>NEXTU</code> separates each block of allocations, and you may use it as many times within a union as necessary.</p> <pre>; Let's say PC == $C0DE here
UNION
    ; Here, PC == $C0DE
    wName:: ds 10
    ; Now, PC == $C0E8
    wNickname:: ds 10
    ; PC == $C0F2
NEXTU
    ; PC is back to $C0DE
    wHealth:: dw
    ; PC == $C0E0
    wLives:: db
    ; PC == $C0E1
    ds 7
    ; PC == $C0E8
    wBonus:: db
    ; PC == $C0E9
NEXTU
    ; PC is back to $C0DE again
    wVideoBuffer: ds 16
    ; PC == $C0EE
ENDU
; Afterward, PC == $C0F2</pre> <p>In the example above, ‘wName, wHealth’, and ‘wVideoBuffer’ all have the same value; so do ‘wNickname’ and ‘wBonus’. Thus, keep in mind that ‘<code>ld [wHealth], a</code>’ assembles to the exact same instruction as ‘<code>ld [wName], a</code>’.</p>
<p>This whole union's total size is 20 bytes, the size of the largest block (the first one, containing ‘wName’ and ‘wNickname’).</p>
<p>Unions may be nested, with each inner union's size being determined as above, and affecting its outer union like any other allocation.</p>
<p>Unions may be used in any section, but they may only contain space-allocating directives like <code>DS</code> (see Statically allocating space in RAM).</p> <h3>Requesting alignment</h3>
<p>While <code>ALIGN</code> as presented in SECTIONS is often useful as-is, sometimes you instead want a particular piece of data (or code) in the middle of the section to be aligned. This is made easier through the use of mid-section <code>ALIGN</code> <var>align</var>, <var>offset</var>. It will retroactively alter the section's attributes to ensure that the location the <code>ALIGN</code> directive is at, has its <var>align</var> lower bits equal to <var>offset</var>.</p>
<p>If the constraint cannot be met (for example because the section is fixed at an incompatible address), an error is produced. Note that <code>ALIGN</code> <var>align</var> is a shorthand for <code>ALIGN</code> <var>align</var>, 0.</p>
<p>There may be times when you don't just want to specify an alignment constraint at the current location, but also skip ahead until the constraint can be satisfied. In that case, you can use <code>DS ALIGN</code>[<var>align</var>, <var>offset</var>] to allocate however many bytes are required to align the subsequent data.</p>
<p>If the constraint cannot be met by skipping any amount of space, an error is produced. Note that <code>ALIGN</code>[<var>align</var>] is a shorthand for <code>ALIGN</code>[<var>align</var>, 0].</p> <h2>THE MACRO LANGUAGE</h2> <h3>Invoking macros</h3>
<p>A macro is invoked by using its name at the beginning of a line, like a directive, followed by any comma-separated arguments.</p> <pre>    add a, b
    ld sp, hl
    my_macro      ; This will be expanded
    sub a, 87
    my_macro 42   ; So will this
    ret c
    my_macro 1, 2 ; And this</pre> <p>After <code>rgbasm</code> has read the macro invocation line, it will expand the body of the macro (the lines between <code>MACRO</code> and <code>ENDM</code>) in its place.</p>
<p><b>Important note</b>: When a macro body is expanded, its expansion may contain another macro invocation, which will be expanded as well, and may be recursive. If this creates an infinite loop, <code>rgbasm</code> will error out once a certain depth is reached (see the <code>-r</code> command-line option in rgbasm(1)). The same problem can occur if the expansion of a macro then expands a string constant, which itself expands.</p>
<p>It's possible to pass arguments to macros as well!</p> <pre>MACRO lb
    ld \1, (\2) &lt;&lt; 8 | (\3)
ENDM
    lb hl, 20, 18        ; Expands to &quot;ld hl, ((20) &lt;&lt; 8) | (18)&quot;
    lb de, 3 + 1, NUM**2 ; Expands to &quot;ld de, ((3 + 1) &lt;&lt; 8) | (NUM**2)&quot;</pre> <p>You expand the arguments inside the macro body by using the escape sequences <code>\1</code> through <code>\9</code>, <code>\1</code> being the first argument, <code>\2</code> being the second, and so on. Since there are only nine digits, you can only use the first nine macro arguments that way. To use the rest, you put the argument number in angle brackets, like <code>\&lt;10&gt;</code>.</p>
<p>This bracketed syntax supports decimal numbers and numeric symbols, where negative values count from the last argument. For example, ‘<code>\&lt;_NARG&gt;</code>’ or ‘<code>\&lt;-1&gt;</code>’ will get the last argument.</p>
<p>Other macro arguments and symbol interpolations will also be expanded inside the angle brackets. For example, if ‘<code>\1</code>’ is ‘<code>13</code>’, then ‘<code>\&lt;\1&gt;</code>’ inside the macro body will expand to ‘<code>\&lt;13&gt;</code>’. Or if ‘<code>DEF v10 = 42</code>’ and ‘<code>DEF x = 10</code>’, then ‘<code>\&lt;v{d:x}&gt;</code>’ will expand to ‘<code>\&lt;42&gt;</code>’.</p>
<p>Macro arguments are passed as string constants, although there's no need to enclose them in quotes. Thus, arguments are not evaluated as expressions, but instead are expanded directly inside the macro body. This means that they support all the escape sequences of strings (see String expressions above), as well as some of their own:</p>
<table> <tr> <td><b>Sequence</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>‘<code>\,</code>’</td> <td>Comma (does not terminate the argument)</td> </tr> <tr> <td>‘<code>\(</code>’</td> <td>Open parenthesis (does not start enclosing argument contents)</td> </tr> <tr> <td>‘<code>\)</code>’</td> <td>Close parenthesis (does not end enclosing argument contents)</td> </tr>
</table>
<p>Line continuations work as usual inside macros or lists of macro arguments. However, some characters need to be escaped, as in the following example:</p> <pre>MACRO PrintMacro1
    PRINTLN STRCAT(\1)
ENDM
    PrintMacro1 &quot;Hello &quot;\, \
                &quot;world&quot;
MACRO PrintMacro2
    PRINT \1
ENDM
    PrintMacro2 STRCAT(&quot;Hello &quot;, \
                       &quot;world\n&quot;)</pre> <p>The comma in ‘<code>PrintMacro1</code>’ needs to be escaped to prevent it from starting another macro argument. The comma in ‘<code>PrintMacro2</code>’ does not need escaping because it is inside parentheses, similar to macro arguments in the C programming language. The backslash in ‘<code>\n</code>’ also does not need escaping because quoted string literals work as usual inside macro arguments.</p>
<p>Since macro arguments are expanded directly, it's often a good idea to put parentheses around them if they're meant as part of a numeric expression. For instance, consider the following:</p> <pre>MACRO print_double
    PRINTLN \1 * 3
ENDM
    print_double 1 + 2</pre> <p>The body will expand to ‘<code>PRINTLN 1 + 2 * 3</code>’, which will print 7 and not 9 as you might have expected.</p>
<p>The <code>SHIFT</code> directive is only available inside macro bodies. It shifts the argument numbers by one to the left, so what was <code>\2</code> is now <code>\1</code>, what was <code>\3</code> is now <code>\2</code>, and so forth. (What was <code>\1</code> is no longer accessible, so <code>_NARG</code> is decreased by 1.)</p>
<p><code>SHIFT</code> can also take an integer parameter to shift that many times instead of once. A negative parameter will shift the arguments to the right, which can regain access to previously shifted ones.</p>
<p><code>SHIFT</code> is especially useful in <code>REPT</code> loops to iterate over different arguments, evaluating the same loop body each time.</p>
<p>There are some escape sequences which are only valid inside the body of a macro:</p>
<table> <tr> <td><b>Sequence</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>‘\1’ – ‘\9’</td> <td>The 1st–9th macro argument</td> </tr> <tr> <td>‘<code>\&lt;...&gt;</code>’</td> <td>Further macro arguments</td> </tr> <tr> <td>‘<code>\#</code>’</td> <td>All <code>_NARG</code> macro arguments, separated by commas</td> </tr> <tr> <td>‘<code>\@</code>’</td> <td>Unique symbol name affix (see below)</td> </tr>
</table>
<p>The <code>\@</code> escape sequence is often useful in macros which define symbols. Suppose your macro expands to a loop of assembly code:</p> <pre>MACRO loop_c_times
    xor a, a
.loop
    ld [hl+], a
    dec c
    jr nz, .loop
ENDM</pre> <p>If you use this macro more than once in the same label scope, it will define ‘<code>.loop</code>’ twice, which is an error. To work around this problem, you can use <code>\@</code> as a label suffix:</p> <pre>MACRO loop_c_times_fixed
    xor a, a
.loop\@
    ld [hl+], a
    dec c
    jr nz, .loop\@
ENDM</pre> <p>This will expand to a different value in each invocation, similar to <code>gensym</code> in the Lisp programming language.</p>
<p><code>\@</code> also works in <code>REPT</code> blocks, expanding to a different value in each iteration.</p> <h3>Automatically repeating blocks of code</h3>
<p>Suppose you want to unroll a time-consuming loop without copy-pasting it. <code>REPT</code> is here for that purpose. Everything between <code>REPT</code> and the matching <code>ENDR</code> will be repeated a number of times just as if you had done a copy/paste operation yourself. The following example will assemble ‘<code>add a, c</code>’ four times:</p> <pre>REPT 4
    add a, c
ENDR</pre> <p>You can also use <code>REPT</code> to generate tables on the fly:</p> <pre>; Generate a table of square values from 0**2 = 0 to 100**2 = 10000
DEF x = 0
REPT 101
    dw x * x
    DEF x += 1
ENDR</pre> <p>As in macros, you can also use the escape sequence <code>\@</code>. <code>REPT</code> blocks can be nested.</p>
<p>A common pattern is to repeat a block for each value in some range. <code>FOR</code> is simpler than <code>REPT</code> for that purpose. Everything between <code>FOR</code> and the matching <code>ENDR</code> will be repeated for each value of a given symbol. String constants are not expanded within the symbol name. For example, this code will produce a table of squared values from 0 to 255:</p> <pre>FOR N, 256
    dw N * N
ENDR</pre> <p>It acts just as if you had done:</p> <pre>DEF N = 0
    dw N * N
DEF N = 1
    dw N * N
DEF N = 2
    dw N * N
; ...
DEF N = 255
    dw N * N
DEF N = 256</pre> <p>You can customize the range of <code>FOR</code> values, similarly to the ‘<code>range</code>’ function in the Python programming language:</p>
<table> <tr> <td><b>Code</b></td> <td><b>Range</b></td> </tr> <tr> <td><code>FOR</code> <var>V</var>, <var>stop</var></td> <td><var>V</var> increments from 0 to <var>stop</var></td> </tr> <tr> <td><code>FOR</code> <var>V</var>, <var>start</var>, <var>stop</var></td> <td><var>V</var> increments from <var>start</var> to <var>stop</var></td> </tr> <tr> <td><code>FOR</code> <var>V</var>, <var>start</var>, <var>stop</var>, <var>step</var></td> <td><var>V</var> goes from <var>start</var> to <var>stop</var> by <var>step</var></td> </tr>
</table>
<p>The <code>FOR</code> value will be updated by <var>step</var> until it reaches or exceeds <var>stop</var>, i.e. it covers the half-open range from <var>start</var> (inclusive) to <var>stop</var> (exclusive). The variable <var>V</var> will be assigned this value at the beginning of each new iteration; any changes made to it within the <code>FOR</code> loop's body will be overwritten. So the symbol <var>V</var> need not be already defined before any iterations of the <code>FOR</code> loop, but it must be a variable (Variables) if so. For example:</p> <pre>FOR V, 4, 25, 5
    PRINT &quot;{d:V} &quot;
    DEF V *= 2
ENDR
    PRINTLN &quot;done {d:V}&quot;</pre> <p>This will print:</p> <pre>4 9 14 19 24 done 29</pre> <p>Just like with <code>REPT</code> blocks, you can use the escape sequence <code>\@</code> inside of <code>FOR</code> blocks, and they can be nested.</p>
<p>You can stop a repeating block with the <code>BREAK</code> command. A <code>BREAK</code> inside of a <code>REPT</code> or <code>FOR</code> block will interrupt the current iteration and not repeat any more. It will continue running code after the block's <code>ENDR</code>. For example:</p> <pre>FOR V, 1, 100
    PRINT &quot;{d:V}&quot;
    IF V == 5
        PRINT &quot; stop! &quot;
        BREAK
    ENDC
    PRINT &quot;, &quot;
ENDR
    PRINTLN &quot;done {d:V}&quot;</pre> <p>This will print:</p> <pre>1, 2, 3, 4, 5 stop! done 5</pre> <h3>Conditionally assembling blocks of code</h3>
<p>The four commands <code>IF</code>, <code>ELIF</code>, <code>ELSE</code>, and <code>ENDC</code> let you have <code>rgbasm</code> skip over parts of your code depending on a condition. This is a powerful feature commonly used in macros.</p> <pre>IF NUM &lt; 0
  PRINTLN &quot;NUM &lt; 0&quot;
ELIF NUM == 0
  PRINTLN &quot;NUM == 0&quot;
ELSE
  PRINTLN &quot;NUM &gt; 0&quot;
ENDC</pre> <p>The <code>ELIF</code> (standing for &quot;else if&quot;) and <code>ELSE</code> blocks are optional. <code>IF</code> / <code>ELIF</code> / <code>ELSE</code> / <code>ENDC</code> blocks can be nested.</p>
<p>Note that if an <code>ELSE</code> block is found before an <code>ELIF</code> block, the <code>ELIF</code> block will be ignored. All <code>ELIF</code> blocks must go before the <code>ELSE</code> block. Also, if there is more than one <code>ELSE</code> block, all of them but the first one are ignored.</p> <h3>Including other source files</h3>
<p>Use <code>INCLUDE</code> to process another assembler file and then return to the current file when done. If the file isn't found in the current directory, the include-path list passed to rgbasm(1)'s <code>-I</code> option on the command line will be searched. You may nest <code>INCLUDE</code> calls infinitely (or until you run out of memory, whichever comes first).</p> <pre>    INCLUDE &quot;irq.inc&quot;</pre> <p>You may also implicitly <code>INCLUDE</code> a file before the source file with the <code>-P</code> option of rgbasm(1).</p> <h3>Printing things during assembly</h3>
<p>The <code>PRINT</code> and <code>PRINTLN</code> commands print text and values to the standard output. Useful for debugging macros, or wherever you may feel the need to tell yourself some important information.</p> <pre>PRINT &quot;Hello world!\n&quot;
PRINTLN &quot;Hello world!&quot;
PRINT _NARG, &quot; arguments\n&quot;
PRINTLN &quot;sum: &quot;, 2+3, &quot; product: &quot;, 2*3
PRINTLN STRFMT(&quot;E = %f&quot;, 2.718)</pre> <dl> 
<dt><code>PRINT</code></dt> 
<dd>prints out each of its comma-separated arguments. Numbers are printed as unsigned uppercase hexadecimal with a leading ‘$’. For different formats, use <code>STRFMT</code>.</dd> 
<dt><code>PRINTLN</code></dt> 
<dd>prints out each of its comma-separated arguments, if any, followed by a newline (‘<code>\n</code>’).</dd>
</dl> <h3>Aborting the assembly process</h3>
<p><code>FAIL</code> and <code>WARN</code> can be used to print errors and warnings respectively during the assembly process. This is especially useful for macros that get an invalid argument. <code>FAIL</code> and <code>WARN</code> take a string as the only argument and they will print this string out as a normal error with a line number.</p>
<p><code>FAIL</code> stops assembling immediately while <code>WARN</code> shows the message but continues afterwards.</p>
<p>If you need to ensure some assumption is correct when compiling, you can use <code>ASSERT</code> and <code>STATIC_ASSERT</code>. Syntax examples are given below:</p> <pre>Function:
    xor a
ASSERT LOW(MyByte) == 0
    ld h, HIGH(MyByte)
    ld l, a
    ld a, [hli]
; You can also indent this!
    ASSERT BANK(OtherFunction) == BANK(Function)
    call OtherFunction
; Lowercase also works
    ld hl, FirstByte
    ld a, [hli]
assert FirstByte + 1 == SecondByte
    ld b, [hl]
    ret
.end
    ; If you specify one, a message will be printed
    STATIC_ASSERT .end - Function &lt; 256, &quot;Function is too large!&quot;</pre> <p>First, the difference between <code>ASSERT</code> and <code>STATIC_ASSERT</code> is that the former is evaluated by RGBASM if it can, otherwise by RGBLINK; but the latter is only ever evaluated by RGBASM. If RGBASM cannot compute the value of the argument to <code>STATIC_ASSERT</code>, it will produce an error.</p>
<p>Second, as shown above, a string can be optionally added at the end, to give insight into what the assertion is checking.</p>
<p>Finally, you can add one of <code>WARN</code>, <code>FAIL</code> or <code>FATAL</code> as the first optional argument to either <code>ASSERT</code> or <code>STATIC_ASSERT</code>. If the assertion fails, <code>WARN</code> will cause a simple warning (controlled by rgbasm(1) flag <code>-Wassert</code>) to be emitted; <code>FAIL</code> (the default) will cause a non-fatal error; and <code>FATAL</code> immediately aborts.</p> <h2>MISCELLANEOUS</h2> <h3>Changing options while assembling</h3>
<p><code>OPT</code> can be used to change some of the options during assembling from within the source, instead of defining them on the command-line. (See rgbasm(1)).</p>
<p><code>OPT</code> takes a comma-separated list of options as its argument:</p> <pre>PUSHO
    OPT g.oOX, Wdiv       ; acts like command-line `-g.oOX -Wdiv`
    OPT -Wdiv             ; dashes before the options are optional
    DW `..ooOOXX          ; uses the graphics constant characters from OPT g
    PRINTLN $80000000/-1  ; prints a warning about division
POPO
    DW `00112233          ; uses the default graphics constant characters
    PRINTLN $80000000/-1  ; no warning by default</pre> <p><code>OPT</code> can modify the options <code>b</code>, <code>g</code>, <code>p</code>, <code>Q</code>, <code>r</code>, and <code>W</code>.</p>
<p><code>POPO</code> and <code>PUSHO</code> provide the interface to the option stack. <code>PUSHO</code> will push the current set of options on the option stack. <code>POPO</code> can then later be used to restore them. Useful if you want to change some options in an include file and you don't want to destroy the options set by the program that included your file. The stack's number of entries is limited only by the amount of memory in your machine.</p>
<p><code>PUSHO</code> can also take a comma-separated list of options, to push the current set and apply the argument set at the same time:</p> <pre>PUSHO b.#, g.oO#
    DB %..####..
    DW `..ooOO##
POPO</pre> <h3>Excluding locations from backtraces</h3>
<p>Errors and warnings print <i>backtraces</i> showing the location in the source file where the problem occurred, tracing the origin of the problem even through a chain of <code>REPT</code>, <code>FOR</code>, <code>MACRO</code>, and <code>INCLUDE</code> locations. Sometimes there are locations you would like to ignore; for example, a common utility macro when you only care about the line where the macro is used, or an <code>INCLUDE</code> file that only serves to include other files and is just filler in the backtrace.</p>
<p>In those cases, you can <i>silence</i> a location with a question mark ‘?’ after the token: all of the locations created by a ‘REPT?’, ‘FOR?’, or ‘MACRO?’ will not be printed, and any location created by a ‘INCLUDE?’, or a macro invocation whose name is immediately followed by a ‘?’, will not be printed. For example, if this were assembled as ‘<code>example.asm</code>’:</p> <pre>MACRO lb
    assert -128 &lt;= (\2) &amp;&amp; (\2) &lt; 256, &quot;\2 is not a byte&quot;
    assert -128 &lt;= (\3) &amp;&amp; (\3) &lt; 256, &quot;\3 is not a byte&quot;
    ld \1, (LOW(\2) &lt;&lt; 8) | LOW(\3)
ENDM
SECTION &quot;Code&quot;, ROM0
    lb hl, $123, $45</pre> <p>This would print an error backtrace:</p> <pre>error: Assertion failed: $123 is not a byte
    at example.asm::lb(2)
    &lt;- example.asm(7)</pre> <p>But if ‘<code>MACRO</code>’ were changed to ‘<code>MACRO?</code>’, or ‘<code>lb hl</code>’ were changed to ‘<code>lb? hl</code>’, then the error backtrace would not mention the location within the ‘<code>lb</code>’ macro:</p> <pre>error: Assertion failed: $123 is not a byte
    at example.asm(7)</pre> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgblink(1), rgblink(5), rgbfix(1), rgbgfx(1), gbz80(7), rgbasm-old(5), rgbds(5), rgbds(7)</p> <h2>HISTORY</h2>
<p>rgbasm(1) was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
