---
title: "mandoc_escape(3)"
name: "mandoc_escape"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mandoc_escape/"
description: "mandoc_escape – parse roff escape sequences"
---

<p><code>mandoc_escape</code> – parse roff escape sequences</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;mandoc.h&gt;
enum mandoc_esc
mandoc_escape(const char **end, const char **start, int *sz);</code></pre><h2>DESCRIPTION</h2>
<p>This function scans a <a href="/docs/linux/man/7-roff/">roff</a>(7) escape sequence.</p>
<p>An escape sequence consists of</p>
<ul> <li>an initial backslash character (‘\’),</li> <li>a single ASCII character called the escape sequence identifier,</li> <li>and, with only a few exceptions, an argument.</li>
</ul>
<p>Arguments can be given in the following forms; some escape sequence identifiers only accept some of these forms as specified below. The first three forms are called the standard forms.</p>
<dl> 
<dt>In brackets: <code>[</code><var>argument</var><code>]</code></dt> 
<dd>The argument starts after the initial ‘[’, ends before the final ‘]’, and the escape sequence ends with the final ‘]’.</dd> 
<dt>Two-character argument short form: <code>(</code><var>ar</var></dt> 
<dd>This form can only be used for arguments consisting of exactly two characters. It has the same effect as <code>[</code><var>ar</var><code>]</code>.</dd> 
<dt>One-character argument short form: <var>a</var></dt> 
<dd>This form can only be used for arguments consisting of exactly one character. It has the same effect as <code>[</code><var>a</var><code>]</code>.</dd> 
<dt>Delimited form: <var>C</var><var>argument</var><var>C</var></dt> 
<dd>The argument starts after the initial delimiter character <var>C</var>, ends before the next occurrence of the delimiter character <var>C</var>, and the escape sequence ends with that second <var>C</var>. Some escape sequences allow arbitrary characters <var>C</var> as quoting characters, some restrict the range of characters that can be used as quoting characters.</dd>
</dl>
<p>Upon function entry, <var>end</var> is expected to point to the escape sequence identifier. The values passed in as <var>start</var> and <var>sz</var> are ignored and overwritten.</p>
<p>By design, this function cannot handle those <a href="/docs/linux/man/7-roff/">roff</a>(7) escape sequences that require in-place expansion, in particular user-defined strings <code>\*</code>, number registers <code>\n</code>, width measurements <code>\w</code>, and numerical expression control <code>\B</code>. These are handled by <code>roff_res</code>(), a private preprocessor function called from <code>roff_parseln</code>(), see the file roff.c.</p>
<p>The function <code>mandoc_escape</code>() is used</p>
<ul> <li>recursively by itself, because some escape sequence arguments can in turn contain other escape sequences,</li> <li>for error detection internally by the <a href="/docs/linux/man/7-roff/">roff</a>(7) parser part of the mandoc(3) library, see the file roff.c,</li> <li>above all externally by the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) formatting modules, in particular <code>-Tascii</code> and <code>-Thtml</code>, for formatting purposes, see the files term.c and html.c,</li> <li>and rarely externally by high-level utilities using the mandoc library, for example <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8), to purge escape sequences from text.</li>
</ul> <h2>RETURN VALUES</h2>
<p>Upon function return, the pointer <var>end</var> is set to the character after the end of the escape sequence, such that the calling higher-level parser can easily continue.</p>
<p>For escape sequences taking an argument, the pointer <var>start</var> is set to the beginning of the argument and <var>sz</var> is set to the length of the argument. For escape sequences not taking an argument, <var>start</var> is set to the character after the end of the sequence and <var>sz</var> is set to 0. Both <var>start</var> and <var>sz</var> may be <code>NULL</code>; in that case, the argument and the length are not returned.</p>
<p>For sequences taking an argument, the function <code>mandoc_escape</code>() returns one of the following values:</p>
<dl> 
<dt><code>ESCAPE_FONT</code></dt> 
<dd>The escape sequence <code>\f</code> taking an argument in standard form: <code>\f[</code>, <code>\f(</code>, <code>\f</code><var>a</var>. Two-character arguments starting with the character ‘C’ are reduced to one-character arguments by skipping the ‘C’. More specific values are returned for the most commonly used arguments: <table> <tr> <td>argument</td> <td>return value</td> </tr> <tr> <td><code>R</code> or <code>1</code></td> <td><code>ESCAPE_FONTROMAN</code></td> </tr> <tr> <td><code>I</code> or <code>2</code></td> <td><code>ESCAPE_FONTITALIC</code></td> </tr> <tr> <td><code>B</code> or <code>3</code></td> <td><code>ESCAPE_FONTBOLD</code></td> </tr> <tr> <td><code>P</code></td> <td><code>ESCAPE_FONTPREV</code></td> </tr> <tr> <td><code>BI</code></td> <td><code>ESCAPE_FONTBI</code></td> </tr> </table> </dd> 
<dt><code>ESCAPE_SPECIAL</code></dt> 
<dd>The escape sequence <code>\C</code> taking an argument delimited with the single quote character and, as a special exception, the escape sequences <i>not</i> having an identifier, that is, those where the argument, in standard form, directly follows the initial backslash: <code>\C'</code>, <code>\[</code>, <code>\(</code>, <code>\</code><var>a</var>. Note that the one-character argument short form can only be used for argument characters that do not clash with escape sequence identifiers. <p>If the argument matches one of the forms described below under <code>ESCAPE_UNICODE</code>, that value is returned instead.</p> <p>The <code>ESCAPE_SPECIAL</code> special character escape sequences can be rendered using the functions <code>mchars_spec2cp</code>() and <code>mchars_spec2str</code>() described in the mchars_alloc(3) manual.</p> </dd> 
<dt><code>ESCAPE_UNICODE</code></dt> 
<dd>Escape sequences of the same format as described above under <code>ESCAPE_SPECIAL</code>, but with an argument of the forms <code>u</code><var>XXXX</var>, <code>u</code><var>YXXXX</var>, or <code>u10</code><var>XXXX</var> where <var>X</var> and <var>Y</var> are hexadecimal digits and <var>Y</var> is not zero: <code>\C'u</code>, <code>\[u</code>. As a special exception, <var>start</var> is set to the character after the <code>u</code>, and the <var>sz</var> return value does not include the <code>u</code> either. <p>Such Unicode character escape sequences can be rendered using the function <code>mchars_num2uc</code>() described in the mchars_alloc(3) manual.</p> </dd> 
<dt><code>ESCAPE_NUMBERED</code></dt> 
<dd>The escape sequence <code>\N</code> followed by a delimited argument. The delimiter character is arbitrary except that digits cannot be used. If a digit is encountered instead of the opening delimiter, that digit is considered to be the argument and the end of the sequence, and <code>ESCAPE_IGNORE</code> is returned. <p>Such ASCII character escape sequences can be rendered using the function <code>mchars_num2char</code>() described in the mchars_alloc(3) manual.</p> </dd> 
<dt><code>ESCAPE_OVERSTRIKE</code></dt> 
<dd>The escape sequence <code>\o</code> followed by an argument delimited by an arbitrary character.</dd> 
<dt><code>ESCAPE_IGNORE</code></dt> 
<dd> <ul> <li>The escape sequence <code>\s</code> followed by an argument in standard form or by an argument delimited by the single quote character: <code>\s'</code>, <code>\s[</code>, <code>\s(</code>, <code>\s</code><var>a</var>. As a special exception, an optional ‘+’ or ‘-’ character is allowed after the ‘s’ for all forms.</li> <li>The escape sequences <code>\F</code>, <code>\g</code>, <code>\k</code>, <code>\M</code>, <code>\m</code>, <code>\n</code>, <code>\V</code>, and <code>\Y</code> followed by an argument in standard form.</li> <li>The escape sequences <code>\A</code>, <code>\b</code>, <code>\D</code>, <code>\R</code>, <code>\X</code>, and <code>\Z</code> followed by an argument delimited by an arbitrary character.</li> <li>The escape sequences <code>\H</code>, <code>\h</code>, <code>\L</code>, <code>\l</code>, <code>\S</code>, <code>\v</code>, and <code>\x</code> followed by an argument delimited by a character that cannot occur in numerical expressions. However, if any character that can occur in numerical expressions is found instead of a delimiter, the sequence is considered to end with that character, and <code>ESCAPE_ERROR</code> is returned.</li> </ul> </dd> 
<dt><code>ESCAPE_ERROR</code></dt> 
<dd>Escape sequences taking an argument but not matching any of the above patterns. In particular, that happens if the end of the logical input line is reached before the end of the argument.</dd>
</dl>
<p>For sequences that do not take an argument, the function <code>mandoc_escape</code>() returns one of the following values:</p>
<dl> 
<dt><code>ESCAPE_SKIPCHAR</code></dt> 
<dd>The escape sequence &quot;\z&quot;.</dd> 
<dt><code>ESCAPE_NOSPACE</code></dt> 
<dd>The escape sequence &quot;\c&quot;.</dd> 
<dt><code>ESCAPE_IGNORE</code></dt> 
<dd>The escape sequences &quot;\d&quot; and &quot;\u&quot;.</dd>
</dl> <h2>FILES</h2>
<p>This function is implemented in mandoc.c.</p> <h2>SEE ALSO</h2>
<p>mchars_alloc(3), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7)</p> <h2>HISTORY</h2>
<p>This function has been available since mandoc 1.11.2.</p> <h2>AUTHORS</h2>
<p>Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; <br/> Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;</p> <h2>BUGS</h2>
<p>The function doesn't cleanly distinguish between sequences that are valid and supported, valid and ignored, valid and unsupported, syntactically invalid, or undefined. For sequences that are ignored or unsupported, it doesn't tell whether that deficiency is likely to cause major formatting problems and/or loss of document content. The function is already rather complicated and still parses some sequences incorrectly.</p>
