---
title: "rgbasm-old(5)"
name: "rgbasm-old"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rgbasm-old/"
description: "rgbasm-old – obsolete language documentation"
---

<p><code>rgbasm-old</code> – obsolete language documentation</p> <h2>DESCRIPTION</h2>
<p>This is the list of features that have been removed from the rgbasm(5) assembly language over its decades of evolution, along with their modern alternatives. Its goal is to be a reference for backwards incompatibility, when upgrading an old assembly codebase to work with the latest RGBDS release. It does <i>not</i> attempt to list every syntax bug that was ever fixed (with some notable exceptions), nor new reserved keywords that may conflict with old identifiers.</p> <h2>REMOVED</h2>
<p>These are features which have been completely removed, without any direct alternatives. Usually these features were limiting the addition of other features, or had awkward limits on their own intended effects.</p> <h3>Automatic LD to LDH conversion (rgbasm -l)</h3>
<p>Deprecated in 0.7.0, removed in 0.8.0.</p>
<p>rgbasm(1) used to automatically treat ‘<code>LD</code>’ as ‘<code>LDH</code>’ if the address was known to be in the $FF00-$FFFF range, with the <code>-L</code> flag to opt out. rgbasm(1) 0.6.0 added a <code>-l</code> flag to opt in instead.</p>
<p>Instead, use ‘<code>LDH</code>’, and remove the <code>-L</code> and <code>-l</code> flags from rgbasm(1).</p> <h3>Automatic NOP after HALT (rgbasm -H)</h3>
<p>Deprecated in 0.7.0, removed in 0.8.0.</p>
<p>rgbasm(1) used to automatically insert a ‘<code>NOP</code>’ after ‘<code>HALT</code>’, with the <code>-h</code> flag to opt out. rgbasm(1) 0.6.0 added a <code>-H</code> flag to opt in instead.</p>
<p>Instead, use an explicit ‘<code>NOP</code>’ after ‘<code>HALT</code>’, and remove the <code>-h</code> and <code>-H</code> flags from rgbasm(1).</p> <h3>Nested macro definitions</h3>
<p>Removed in 0.4.2.</p>
<p>Instead, put the nested macro definition inside a quoted string (making sure that none of its lines start with <code>ENDM</code>), then interpolate that string. For example:</p> <pre>MACRO outer
    DEF definition EQUS &quot;&quot;&quot;
        MACRO inner
            println (\1) - (\\1)
        \nENDM&quot;&quot;&quot;
    {definition}
    PURGE definition
ENDM
    outer 10
    inner 3 ; prints 7</pre> <h3>Negative DS</h3>
<p>Removed in 0.3.2.</p>
<p>This was used to &quot;rewind&quot; the value of <code>@</code> in RAM sections, allowing labeled space allocations to overlap.</p>
<p>Instead, use <code>UNION</code>.</p> <h3>Section-local charmaps</h3>
<p>Deprecated in 0.3.9, removed in 0.4.0.</p>
<p>Defining a <code>CHARMAP</code> inside a <code>SECTION</code> when the current global charmap was the ‘main’ one used to only define that character mapping within that <code>SECTION</code>.</p>
<p>Instead, use <code>PUSHC</code> and <code>POPC</code> and switch to a different character mapping for that section.</p> <h3>__FILE__ and __LINE__</h3>
<p>Deprecated in 0.6.0, removed in 0.7.0.</p>
<p>Instead, use <code>WARN</code> or <code>FAIL</code> to print a complete trace of filenames and line numbers.</p> <h3>_PI</h3>
<p>Deprecated in 0.5.0, removed in 0.6.0.</p>
<p>Instead, use ‘<code>3.141592653</code>’.</p> <h3>__DATE__ and __TIME__</h3>
<p>Deprecated in 1.0.0.</p>
<p>Instead, use ‘<code>__ISO_8601_LOCAL__</code>’.</p> <h3>Treating multi-character strings as numbers</h3>
<p>Deprecated in 0.9.0, removed in 1.0.0.</p>
<p>Instead, use a multi-value <code>CHARMAP</code>, or explicitly combine the values of individual characters.</p>
<p>For example, instead of a multi-character string like:</p> <pre>    CHARMAP &quot;X&quot;, $12
    CHARMAP &quot;Y&quot;, $34
    LD BC, &quot;XY&quot;</pre> <p>Either use a multi-value <code>CHARMAP</code>:</p> <pre>    CHARMAP &quot;X&quot;, $12
    CHARMAP &quot;Y&quot;, $34
    CHARMAP &quot;&lt;XY&gt;&quot;, 'X', 'Y'
    LD BC, CHARVAL(&quot;&lt;XY&gt;&quot;, 0) &lt;&lt; 8 | CHARVAL(&quot;&lt;XY&gt;&quot;, 1)</pre> <p>Or combine the individual characters:</p> <pre>    CHARMAP &quot;X&quot;, $12
    CHARMAP &quot;Y&quot;, $34
    LD BC, 'X' &lt;&lt; 8 | 'Y'</pre> <p>Or use a single-value character:</p> <pre>    CHARMAP &quot;X&quot;, $12
    CHARMAP &quot;Y&quot;, $34
    CHARMAP &quot;&lt;XY&gt;&quot;, 'X' &lt;&lt; 8 | 'Y'
    LD BC, '&lt;XY&gt;'</pre> <h3>Treating strings as numbers</h3>
<p>Deprecated in 1.0.0.</p>
<p>Instead, use character constants or the <code>CHARVAL</code> function.</p>
<p>For example, instead of a string literal like ‘<code>LD A, &quot;R&quot;</code>’, use a numeric character literal ‘<code>LD A, 'R'</code>’.</p>
<p>And instead of a string expression like ‘<code>CP STRUPR(&quot;\1&quot;)</code>’, use a numeric <code>CHARVAL</code> expression ‘<code>CP CHARVAL(STRUPR(&quot;\1&quot;))</code>’.</p> <h3>rgbgfx -f/--fix and -F/--fix-and-save</h3>
<p>Removed in 0.6.0.</p>
<p>Instead, use ‘<code>rgbgfx -c/--colors</code>’ to explicitly specify a color palette. If using ‘<code>-c embedded</code>’, arrange the PNG's indexed palette in a separate graphics editor.</p> <h3>rgbgfx -D/--debug</h3>
<p>Removed in 0.6.0.</p> <h2>REPLACED</h2>
<p>These are features whose syntax has been changed without affecting functionality. They can generally be updated with a single search-and-replace.</p> <h3>Defining constants and variables without DEF</h3>
<p>Deprecated in 0.7.0, removed in 0.8.0.</p>
<p><code>EQU</code>, <code>EQUS</code>, <code>=</code>, <code>RB</code>, <code>RW</code>, and <code>RL</code> definitions used to just start with the symbol name, but had to be typed in column 1.</p>
<p>Instead, use <code>DEF</code> before constant and variable definitions. Note that <code>EQUS</code> expansion does not occur for the symbol name, so you have to use explicit ‘<code>{interpolation}</code>’.</p> <h3>Defining macros like labels</h3>
<p>Deprecated in 0.6.0, removed in 0.7.0.</p>
<p>Macros used to be defined as ‘<code>name: MACRO</code>’.</p>
<p>Instead, use ‘<code>MACRO name</code>’. Note that <code>EQUS</code> expansion does not occur for the macro name, so you have to use explicit ‘<code>{interpolation}</code>’.</p> <h3>Defining variables with SET</h3>
<p>Deprecated in 0.5.2, removed in 0.6.0.</p>
<p>Variables used to be defined as ‘<code>name SET value</code>’.</p>
<p>Instead, use ‘<code>DEF name = value</code>’.</p> <h3>Global labels without colons</h3>
<p>Deprecated in 0.4.0, removed in 0.5.0.</p>
<p>Labels used to be definable with just a name, but had to be typed in column 1.</p>
<p>Instead, use explicit colons; for example, ‘<code>Label:</code>’ or exported ‘<code>Label::</code>’.</p> <h3>'\,' in strings within macro arguments</h3>
<p>Deprecated in 0.5.0, removed in 0.7.0.</p>
<p>Macro arguments now handle quoted strings and parenthesized expressions as single arguments, so commas inside them are not argument separators and do not need escaping.</p>
<p>Instead, just use commas without backslashes.</p> <h3>'*' comments</h3>
<p>Deprecated in 0.4.1, removed in 0.5.0.</p>
<p>These comments had to have the ‘<code>*</code>’ typed in column 1.</p>
<p>Instead, use ‘<code>;</code>’ comments.</p> <h3>STRIN, STRRIN, STRSUB, and CHARSUB</h3>
<p>Deprecated in 1.0.0.</p>
<p>These functions used 1-based indexing of string characters, which was inconsistent with the 0-based indexing used more often in programming.</p>
<p>Instead of <code>STRIN</code>, use <code>STRFIND</code>; instead of <code>STRRIN</code>, use <code>STRRFIND</code>; instead of <code>STRSUB</code>, use <code>STRSLICE</code>; and instead of <code>CHARSUB</code>, use <code>STRCHAR</code>.</p>
<p>Note that <code>STRSLICE</code> takes a start and end index instead of a start index and a length.</p> <h3>PRINTT, PRINTI, PRINTV, and PRINTF</h3>
<p>Deprecated in 0.5.0, removed in 0.6.0.</p>
<p>These directives were each specific to one type of value.</p>
<p>Instead, use <code>PRINT</code> and <code>PRINTLN</code>, with <code>STRFMT</code> or ‘<code>{interpolation}</code>’ for type-specific formatting.</p> <h3>IMPORT and XREF</h3>
<p>Removed in 0.4.0.</p>
<p>Symbols are now automatically resolved if they were exported from elsewhere.</p>
<p>Instead, just remove these directives.</p> <h3>GLOBAL and XDEF</h3>
<p>Deprecated in 0.4.2, removed in 0.5.0.</p>
<p>Instead, use <code>EXPORT</code>.</p> <h3>HOME, CODE, DATA, and BSS</h3>
<p>Deprecated in 0.3.0, removed in 0.4.0.</p>
<p>Instead of <code>HOME</code>, use <code>ROM0</code>; instead of <code>CODE</code> and <code>DATA</code>, use <code>ROMX</code>; and instead of <code>BSS</code>, use <code>WRAM0</code>.</p> <h3>JP [HL]</h3>
<p>Deprecated in 0.3.0, removed in 0.4.0.</p>
<p>Instead, use ‘<code>JP HL</code>’.</p> <h3>LDI A, HL and LDD A, HL</h3>
<p>Deprecated in 0.3.0, removed in 0.4.0.</p>
<p>Instead, use ‘<code>LDI A, [HL]</code>’ and ‘<code>LDD A, [HL]</code>’ (or ‘<code>LD A, [HLI]</code>’ and ‘<code>LD A, [HLD]</code>’; or ‘<code>LD A, [HL+]</code>’ and ‘<code>LD A, [HL-]</code>’).</p> <h3>LDIO</h3>
<p>Deprecated in 0.9.0, removed in 1.0.0.</p>
<p>Instead, use ‘<code>LDH</code>’.</p> <h3>LD [C], A and LD A, [C]</h3>
<p>Deprecated in 0.9.0, removed in 1.0.0.</p>
<p>Instead, use ‘<code>LDH [C], A</code>’ and ‘<code>LDH A, [C]</code>’.</p>
<p>Note that ‘<code>LD [$FF00+C], A</code>’ and ‘<code>LD A, [$FF00+C]</code>’ were also deprecated in 0.9.0, but were <i>undeprecated</i> in 0.9.1.</p> <h3>LDH [n8], A and LDH A, [n8]</h3>
<p>Deprecated in 0.9.0, removed in 1.0.0.</p>
<p>‘<code>LDH</code>’ used to treat &quot;addresses&quot; from $00 to $FF as if they were the low byte of an address from $FF00 to $FFFF.</p>
<p>Instead, use ‘<code>LDH [n16], A</code>’ and ‘<code>LDH A, [n16]</code>’.</p> <h3>LD HL, [SP + e8]</h3>
<p>Deprecated in 0.3.0, removed in 0.4.0.</p>
<p>Instead, use ‘<code>LD HL, SP + e8</code>’.</p> <h3>LDHL SP, e8</h3>
<p>Supported in ASMotor, removed in RGBDS.</p>
<p>Instead, use ‘<code>LD HL, SP + e8</code>’.</p> <h3>OPT z</h3>
<p>Deprecated in 0.4.0, removed in 0.5.0.</p>
<p>Instead, use <code>OPT p</code>.</p> <h3>rgbasm -i</h3>
<p>Deprecated in 0.6.0, removed in 0.8.0.</p>
<p>Instead, use <code>-I</code> or <code>--include</code>.</p> <h3>rgbfix -O/--overwrite</h3>
<p>Deprecated in 1.0.0.</p>
<p>Instead, use ‘<code>-Wno-overwrite</code>’.</p> <h3>rgbgfx -h/--horizontal</h3>
<p>Removed in 0.6.0.</p>
<p>Instead, use <code>-Z</code> or <code>--columns</code>.</p> <h3>rgbgfx --output-*</h3>
<p>Deprecated in 0.7.0, removed in 0.8.0.</p>
<p>Instead, use <code>--auto-*</code>.</p> <h2>CHANGED</h2>
<p>These are breaking changes that did not alter syntax, and so could not practically be deprecated.</p> <h3>Trigonometry function units</h3>
<p>Changed in 0.6.0.</p>
<p>Instead of dividing a circle into 65536.0 &quot;binary degrees&quot;, it is now divided into 1.0 &quot;turns&quot;.</p>
<p>For example, previously we had:</p>
<ul> <li>‘<code>SIN(0.25) == 0.00002</code>’, because 0.25 binary degrees = <math> <mrow><mn>0.25</mn><mo>/</mo><mn>65536.0</mn></mrow> </math> turns = <math> <mrow><mn>0.000004</mn><mo>τ</mo></mrow> </math> radians = <math> <mrow><mn>0.000008</mn><mo>π</mo></mrow> </math> radians, and <math> <mrow><mi>sin</mi><mo>(</mo><mn>0.000008</mn><mo>π</mo><mo>)</mo><mo>=</mo><mn>0.00002</mn></mrow> </math> </li> <li>‘<code>SIN(16384.0) == 1.0</code>’, because 16384.0 binary degrees = <math> <mrow><mn>16384.0</mn><mo>/</mo><mn>65536.0</mn></mrow> </math> turns = <math> <mrow><mn>0.25</mn><mo>τ</mo></mrow> </math> radians = <math> <mrow><mo>π</mo><mo>/</mo><mn>2</mn></mrow> </math> radians, and <math> <mrow><mi>sin</mi><mo>(</mo><mo>π</mo><mo>/</mo><mn>2</mn><mo>)</mo><mo>=</mo><mn>1</mn></mrow> </math> </li> <li>‘<code>ASIN(1.0) == 16384.0</code>’</li>
</ul>
<p>Instead, now we have:</p>
<ul> <li>‘<code>SIN(0.25) == 1.0</code>’, because <math> <mrow><mn>0.25</mn></mrow> </math> turns = <math> <mrow><mn>0.25</mn><mo>τ</mo></mrow> </math> radians = <math> <mrow><mo>π</mo><mo>/</mo><mn>2</mn></mrow> </math> radians, and <math> <mrow><mi>sin</mi><mo>(</mo><mo>π</mo><mo>/</mo><mn>2</mn><mo>)</mo><mo>=</mo><mn>1</mn></mrow> </math> </li> <li>‘<code>SIN(16384.0) == 0.0</code>’, because <math> <mrow><mn>16384</mn></mrow> </math> turns = <math> <mrow><mn>16384</mn><mo>τ</mo></mrow> </math> radians = <math> <mrow><mn>32768</mn><mo>π</mo></mrow> </math> radians, and <math> <mrow><mi>sin</mi><mo>(</mo><mn>32768</mn><mo>π</mo><mo>)</mo><mo>=</mo><mn>0</mn></mrow> </math> </li> <li>‘<code>ASIN(1.0) == 0.25</code>’</li>
</ul> <h3>% operator behavior with negative dividend or divisor</h3>
<p>Changed in 0.5.0.</p>
<p>Instead of having the same sign as the dividend (a remainder operation), ‘<code>%</code>’ has the same sign as the divisor (a modulo operation).</p>
<p>For example, previously we had:</p>
<ul> <li>‘<code>13 % 10 == 3</code>’</li> <li>‘<code>-13 % 10 == -3</code>’</li> <li>‘<code>13 % -10 == 3</code>’</li> <li>‘<code>-13 % -10 == -3</code>’</li>
</ul>
<p>Instead, now we have:</p>
<ul> <li>‘<code>13 % 10 == 3</code>’</li> <li>‘<code>-13 % 10 == 7</code>’</li> <li>‘<code>13 % -10 == -7</code>’</li> <li>‘<code>-13 % -10 == -3</code>’</li>
</ul> <h3>** operator associativity</h3>
<p>Changed in 0.9.0.</p>
<p>Instead of being left-associative, ‘<code>**</code>’ is now right-associative.</p>
<p>Previously we had ‘<code>p ** q ** r == (p ** q) ** r</code>’.</p>
<p>Instead, now we have ‘<code>p ** q ** r == p ** (q ** r)</code>’.</p> <h2>BUGS</h2>
<p>These are misfeatures that may have been possible by mistake. They do not get deprecated, just fixed.</p> <h3>Space between exported labels' colons</h3>
<p>Fixed in 0.7.0.</p>
<p>Labels with two colons used to ignore a space between them; for example, ‘<code>Label: :</code>’.</p>
<p>Instead, use ‘<code>Label::</code>’.</p> <h3>Space between label and colon</h3>
<p>Fixed in 0.9.0.</p>
<p>Space between a label and its colon(s) used to be ignored; for example, ‘<code>Label :</code>’ and ‘<code>Label ::</code>’. Now they are treated as invocations of the ‘<code>Label</code>’ macro with ‘<code>:</code>’ and ‘<code>::</code>’ as arguments.</p>
<p>Instead, use ‘<code>Label:</code>’ and ‘<code>Label::</code>’.</p> <h3>Extra underscores in integer constants</h3>
<p>Fixed in 1.0.0.</p>
<p>Underscores, the optional digit separators in integer constants, used to allow more than one in sequence, or trailing without digits on either side. Now only one underscore is allowed between two digits, or between the base prefix and a digit, or between a digit and the ‘<code>q</code>’ fixed-point precision suffix.</p> <h3>ADD r16 with implicit first HL operand</h3>
<p>Fixed in 0.5.0.</p>
<p>For example, ‘<code>ADD BC</code>’ used to be treated as ‘<code>ADD HL, BC</code>’, and likewise for ‘<code>DE</code>’, ‘<code>HL</code>’, and ‘<code>SP</code>’.</p>
<p>Instead, use an explicit first ‘<code>HL</code>’ operand.</p> <h3>= instead of SET</h3>
<p>Fixed in 0.4.0.</p>
<p>The <code>=</code> operator used to be an alias for the <code>SET</code> keyword, which included using <code>=</code> for the <code>SET</code> <i>instruction</i>.</p>
<p>Instead, just use <code>SET</code> for the instruction.</p> <h2>SEE ALSO</h2>
<p>rgbasm(1), gbz80(7), rgbds(5), rgbds(7)</p> <h2>HISTORY</h2>
<p>rgbasm(1) was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
