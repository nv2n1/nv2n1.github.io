---
title: "mandoc_roff(7)"
name: "mandoc_roff"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mandoc_roff/"
description: "roff – roff language reference for mandoc"
---

<p><code>roff</code> – roff language reference for mandoc</p> <h2>DESCRIPTION</h2>
<p>The <code>roff</code> language is a general purpose text formatting language. Since traditional implementations of the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) manual formatting languages are based on it, many real-world manuals use small numbers of <code>roff</code> requests and escape sequences intermixed with their <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) or <a href="/docs/linux/man/7-man/">man</a>(7) code. To properly format such manuals, the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility supports a subset of <code>roff</code> requests and escapes. Even though this manual page lists all <code>roff</code> requests and escape sequences, it only contains partial information about requests not supported by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) and about language features that do not matter for manual pages. For complete <code>roff</code> manuals, consult the SEE ALSO section.</p>
<p>Input lines beginning with the control character ‘.’ are parsed for requests and macros. Such lines are called “request lines” or “macro lines”, respectively. Requests change the processing state and manipulate the formatting; some macros also define the document structure and produce formatted output. The single quote (&quot;'&quot;) is accepted as an alternative control character, treated by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) just like ‘<code>.</code>’</p>
<p>Lines not beginning with control characters are called “text lines”. They provide free-form text to be printed; the formatting of the text depends on the respective processing context.</p> <h2>LANGUAGE SYNTAX</h2>
<p><code>roff</code> documents may contain only graphable 7-bit ASCII characters, the space character, and, in certain circumstances, the tab character. The backslash character ‘\’ indicates the start of an escape sequence, used for example for Comments and Special Characters. For a complete listing of escape sequences, consult the ESCAPE SEQUENCE REFERENCE below.</p> <h3>Comments</h3>
<p>Text following an escaped double-quote ‘\&quot;’, whether in a request, macro, or text line, is ignored to the end of the line. A request line beginning with a control character and comment escape ‘.\&quot;’ is also ignored. Furthermore, request lines with only a control character and optional trailing whitespace are stripped from input.</p>
<p>Examples:</p> <pre>.\&quot; This is a comment line.
.\&quot; The next line is ignored:
.
.Sh EXAMPLES \&quot; This is a comment, too.
example text \&quot; And so is this.</pre> <h3>Special Characters</h3>
<p>Special characters are used to encode special glyphs and are rendered differently across output media. They may occur in request, macro, and text lines. Sequences begin with the escape character ‘\’ followed by either an open-parenthesis ‘(’ for two-character sequences; an open-bracket ‘[’ for n-character sequences (terminated at a close-bracket ‘]’); or a single one character sequence.</p>
<p>Examples:</p> <dl> 
<dt><code>\(em</code></dt> 
<dd>Two-letter em dash escape.</dd> 
<dt><code>\e</code></dt> 
<dd>One-letter backslash escape.</dd>
</dl> <p>See <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7) for a complete list.</p> <h3>Font Selection</h3>
<p>In <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) documents, fonts are usually selected with macros. The <code>\f</code> escape sequence and the <code>ft</code> request can be used to manually change the font, but this is not recommended in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) documents. Such manual font changes are overridden by many subsequent macros.</p>
<p>The following fonts are supported:</p>
 <dl> 
<dt><code>B</code></dt> 
<dd>Bold font.</dd> 
<dt><code>BI</code></dt> 
<dd>A font that is both bold and italic.</dd> 
<dt><code>CB</code></dt> 
<dd>Bold constant width font. Same as <code>B</code> in terminal output.</dd> 
<dt><code>CI</code></dt> 
<dd>Italic constant width font. Same as <code>I</code> in terminal output.</dd> 
<dt><code>CR</code></dt> 
<dd>Regular constant width font. Same as <code>R</code> in terminal output.</dd> 
<dt><code>CW</code></dt> 
<dd>An alias for <code>CR</code>.</dd> 
<dt><code>I</code></dt> 
<dd>Italic font.</dd> 
<dt><code>P</code></dt> 
<dd>Return to the previous font. If a macro caused a font change since the last <code>\f</code> eascape sequence or <code>ft</code> request, this returns to the font before the last font change in the macro rather than to the font before the last manual font change.</dd> 
<dt><code>R</code></dt> 
<dd>Roman font. This is the default font.</dd> 
<dt><code>1</code></dt> 
<dd>An alias for <code>R</code>.</dd> 
<dt><code>2</code></dt> 
<dd>An alias for <code>I</code>.</dd> 
<dt><code>3</code></dt> 
<dd>An alias for <code>B</code>.</dd> 
<dt><code>4</code></dt> 
<dd>An alias for <code>BI</code>.</dd>
</dl> <p>Examples:</p> <dl> 
<dt><code>\fBbold\fR</code></dt> 
<dd>Write in <b>bold</b>, then switch to regular font mode.</dd> 
<dt><code>\fIitalic\fP</code></dt> 
<dd>Write in <i>italic</i>, then return to previous font mode.</dd> 
<dt><code>\f(BIbold italic\fP</code></dt> 
<dd>Write in <b><i>bold italic</i></b>, then return to previous font mode.</dd>
</dl> <h3>Whitespace</h3>
<p>Whitespace consists of the space character. In text lines, whitespace is preserved within a line. In request and macro lines, whitespace delimits arguments and is discarded.</p>
<p>Unescaped trailing spaces are stripped from text line input unless in a literal context. In general, trailing whitespace on any input line is discouraged for reasons of portability. In the rare case that a space character is needed at the end of an input line, it may be forced by ‘\ \&amp;’.</p>
<p>Literal space characters can be produced in the output using escape sequences. In macro lines, they can also be included in arguments using quotation; see MACRO SYNTAX for details.</p>
<p>Blank text lines, which may include whitespace, are only permitted within literal contexts. If the first character of a text line is a space, that line is printed with a leading newline.</p> <h3>Scaling Widths</h3>
<p>Many requests and macros support scaled widths for their arguments. The syntax for a scaled width is ‘<code>[+-]?[0-9]*.[0-9]*[:unit:]</code>’, where a decimal must be preceded or followed by at least one digit.</p>
<p>The following scaling units are accepted:</p>
 <dl> 
<dt>c</dt> 
<dd>centimetre</dd> 
<dt>i</dt> 
<dd>inch</dd> 
<dt>P</dt> 
<dd>pica (1/6 inch)</dd> 
<dt>p</dt> 
<dd>point (1/72 inch)</dd> 
<dt>f</dt> 
<dd>scale ‘u’ by 65536</dd> 
<dt>v</dt> 
<dd>default vertical span</dd> 
<dt>m</dt> 
<dd>width of rendered ‘m’ (em) character</dd> 
<dt>n</dt> 
<dd>width of rendered ‘n’ (en) character</dd> 
<dt>u</dt> 
<dd>default horizontal span for the terminal</dd> 
<dt>M</dt> 
<dd>mini-em (1/100 em)</dd>
</dl> <p>Using anything other than ‘m’, ‘n’, or ‘v’ is necessarily non-portable across output media. See COMPATIBILITY.</p>
<p>If a scaling unit is not provided, the numerical value is interpreted under the default rules of ‘v’ for vertical spaces and ‘u’ for horizontal ones.</p>
<p>Examples:</p> <dl> 
<dt><code>.Bl -tag -width 2i</code></dt> 
<dd>two-inch tagged list indentation in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</dd> 
<dt><code>.HP 2i</code></dt> 
<dd>two-inch tagged list indentation in <a href="/docs/linux/man/7-man/">man</a>(7)</dd> 
<dt><code>.sp 2v</code></dt> 
<dd>two vertical spaces</dd>
</dl> <h3>Sentence Spacing</h3>
<p>Each sentence should terminate at the end of an input line. By doing this, a formatter will be able to apply the proper amount of spacing after the end of sentence (unescaped) period, exclamation mark, or question mark followed by zero or more non-sentence closing delimiters (‘)’, ‘]’, ‘'’, ‘&quot;’).</p>
<p>The proper spacing is also intelligently preserved if a sentence ends at the boundary of a macro line.</p>
<p>If an input line happens to end with a period, exclamation or question mark that isn't the end of a sentence, append a zero-width space (‘\&amp;’).</p>
<p>Examples:</p> <pre>Do not end sentences mid-line like this.  Instead,
end a sentence like this.
A macro would end like this:
.Xr mandoc 1 .
An abbreviation at the end of an input line needs escaping, e.g.\&amp;
like this.</pre> <h2>REQUEST SYNTAX</h2>
<p>A request or macro line consists of:</p>

<ol> <li>the control character ‘.’ or ‘'’ at the beginning of the line,</li> <li>optionally an arbitrary amount of whitespace,</li> <li>the name of the request or the macro, which is one word of arbitrary length, terminated by whitespace,</li> <li>and zero or more arguments delimited by whitespace.</li>
</ol>
<p>Thus, the following request lines are all equivalent:</p> <pre>.ig end
.ig    end
.   ig end</pre> <h2>MACRO SYNTAX</h2>
<p>Macros are provided by the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) languages and can be defined by the <code>de</code> request. When called, they follow the same syntax as requests, except that macro arguments may optionally be quoted by enclosing them in double quote characters (‘&quot;’). Quoted text, even if it contains whitespace or would cause a macro invocation when unquoted, is always considered literal text. Inside quoted text, pairs of double quote characters (‘&quot;&quot;’) resolve to single double quote characters.</p>
<p>To be recognised as the beginning of a quoted argument, the opening quote character must be preceded by a space character. A quoted argument extends to the next double quote character that is not part of a pair, or to the end of the input line, whichever comes earlier. Leaving out the terminating double quote character at the end of the line is discouraged. For clarity, if more arguments follow on the same input line, it is recommended to follow the terminating double quote character by a space character; in case the next character after the terminating double quote character is anything else, it is regarded as the beginning of the next, unquoted argument.</p>
<p>Both in quoted and unquoted arguments, pairs of backslashes (‘\\’) resolve to single backslashes. In unquoted arguments, space characters can alternatively be included by preceding them with a backslash (‘\ ’), but quoting is usually better for clarity.</p>
<p>Examples:</p> <dl> 
<dt><code>.Fn strlen &quot;const char *s&quot;</code></dt> 
<dd>Group arguments &quot;const char *s&quot; into one function argument. If unspecified, &quot;const&quot;, &quot;char&quot;, and &quot;*s&quot; would be considered separate arguments.</dd> 
<dt><code>.Op &quot;Fl a&quot;</code></dt> 
<dd>Consider &quot;Fl a&quot; as literal text instead of a flag macro.</dd>
</dl> <h2>REQUEST REFERENCE</h2>
<p>The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>roff</code> parser recognises the following requests. For requests marked as &quot;ignored&quot; or &quot;unsupported&quot;, any arguments are ignored, and the number of arguments is not checked.</p>
<dl> 
<dt><code>ab</code> [<var>message</var>]</dt> 
<dd>Abort processing. Currently unsupported.</dd> 
<dt><code>ad</code> [<code>b</code> | <code>c</code> | <code>l</code> | <code>n</code> | <code>r</code>]</dt> 
<dd>Set line adjustment mode for subsequent text. Currently ignored.</dd> 
<dt><code>af</code> <var>registername format</var></dt> 
<dd>Assign an output format to a number register. Currently ignored.</dd> 
<dt><code>aln</code> <var>newname oldname</var></dt> 
<dd>Create an alias for a number register. Currently unsupported.</dd> 
<dt><code>als</code> <var>newname oldname</var></dt> 
<dd>Create an alias for a request, string, macro, or diversion.</dd> 
<dt><code>am</code> <var>macroname</var> [<var>endmacro</var>]</dt> 
<dd>Append to a macro definition. The syntax of this request is the same as that of <code>de</code>.</dd> 
<dt><code>am1</code> <var>macroname</var> [<var>endmacro</var>]</dt> 
<dd>Append to a macro definition, switching roff compatibility mode off during macro execution (groff extension). The syntax of this request is the same as that of <code>de1</code>. Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>am</code>.</dd> 
<dt><code>ami</code> <var>macrostring</var> [<var>endstring</var>]</dt> 
<dd>Append to a macro definition, specifying the macro name indirectly (groff extension). The syntax of this request is the same as that of <code>dei</code>.</dd> 
<dt><code>ami1</code> <var>macrostring</var> [<var>endstring</var>]</dt> 
<dd>Append to a macro definition, specifying the macro name indirectly and switching roff compatibility mode off during macro execution (groff extension). The syntax of this request is the same as that of <code>dei1</code>. Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>ami</code>.</dd> 
<dt><code>as</code> <var>stringname</var> [<var>string</var>]</dt> 
<dd>Append to a user-defined string. The syntax of this request is the same as that of <code>ds</code>. If a user-defined string with the specified name does not yet exist, it is set to the empty string before appending.</dd> 
<dt><code>as1</code> <var>stringname</var> [<var>string</var>]</dt> 
<dd>Append to a user-defined string, switching roff compatibility mode off during macro execution (groff extension). The syntax of this request is the same as that of <code>ds1</code>. Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>as</code>.</dd> 
<dt><code>asciify</code> <var>divname</var></dt> 
<dd>Fully unformat a diversion. Currently unsupported.</dd> 
<dt><code>backtrace</code></dt> 
<dd>Print a backtrace of the input stack. This is a groff extension and currently ignored.</dd> 
<dt><code>bd</code> <var>font</var> [<var>curfont</var>] [<var>offset</var>]</dt> 
<dd>Artificially embolden by repeated printing with small shifts. Currently ignored.</dd> 
<dt><code>bleedat</code> <var>left top width height</var></dt> 
<dd>Set the BleedBox page parameter for PDF generation. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>blm</code> <var>macroname</var></dt> 
<dd>Set a blank line trap. Currently unsupported.</dd> 
<dt><code>box</code> <var>divname</var></dt> 
<dd>Begin a diversion without including a partially filled line. Currently unsupported.</dd> 
<dt><code>boxa</code> <var>divname</var></dt> 
<dd>Add to a diversion without including a partially filled line. Currently unsupported.</dd> 
<dt><code>bp</code> [<code>+</code>|<code>-</code>]<var>pagenumber</var></dt> 
<dd>Begin a new page. Currently ignored.</dd> 
<dt><code>BP</code> <var>source height width position offset flags label</var></dt> 
<dd>Define a frame and place a picture in it. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>br</code></dt> 
<dd>Break the output line.</dd> 
<dt><code>break</code></dt> 
<dd>Break out of the innermost <code>while</code> loop.</dd> 
<dt><code>breakchar</code> <var>char ...</var></dt> 
<dd>Optional line break characters. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>brnl</code> <var>N</var></dt> 
<dd>Break output line after the next <var>N</var> input lines. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>brp</code></dt> 
<dd>Break and spread output line. Currently, this is implemented as an alias for <code>br</code>.</dd> 
<dt><code>brpnl</code> <var>N</var></dt> 
<dd>Break and spread output line after the next <var>N</var> input lines. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>c2</code> [<var>char</var>]</dt> 
<dd>Change the no-break control character. Currently unsupported.</dd> 
<dt><code>cc</code> [<var>char</var>]</dt> 
<dd>Change the control character. If <var>char</var> is not specified, the control character is reset to ‘.’. Trailing characters are ignored.</dd> 
<dt><code>ce</code> [<var>N</var>]</dt> 
<dd>Center the next <var>N</var> input lines without filling. <var>N</var> defaults to 1. An argument of 0 or less ends centering. Currently, high level macros abort centering.</dd> 
<dt><code>cf</code> <var>filename</var></dt> 
<dd>Output the contents of a file. Ignored because insecure.</dd> 
<dt><code>cflags</code> <var>flags char ...</var></dt> 
<dd>Set character flags. This is a groff extension and currently ignored.</dd> 
<dt><code>ch</code> <var>macroname</var> [<var>dist</var>]</dt> 
<dd>Change a trap location. Currently ignored.</dd> 
<dt><code>char</code> <var>glyph</var> [<var>string</var>]</dt> 
<dd>Define or redefine the ASCII character or character escape sequence <var>glyph</var> to be rendered as <var>string</var>, which can be empty. Only partially supported in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1); may interact incorrectly with <code>tr</code>.</dd> 
<dt><code>chop</code> <var>stringname</var></dt> 
<dd>Remove the last character from a macro, string, or diversion. Currently unsupported.</dd> 
<dt><code>class</code> <var>classname char ...</var></dt> 
<dd>Define a character class. This is a groff extension and currently ignored.</dd> 
<dt><code>close</code> <var>streamname</var></dt> 
<dd>Close an open file. Ignored because insecure.</dd> 
<dt><code>CL</code> <var>color text</var></dt> 
<dd>Print text in color. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>color</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Activate or deactivate colors. This is a groff extension and currently ignored.</dd> 
<dt><code>composite</code> <var>from to</var></dt> 
<dd>Define a name component for composite glyph names. This is a groff extension and currently unsupported.</dd> 
<dt><code>continue</code></dt> 
<dd>Immediately start the next iteration of a <code>while</code> loop. Currently unsupported.</dd> 
<dt><code>cp</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Switch <code>roff</code> compatibility mode on or off. Currently ignored.</dd> 
<dt><code>cropat</code> <var>left top width height</var></dt> 
<dd>Set the CropBox page parameter for PDF generation. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>cs</code> <var>font</var> [<var>width</var> [<var>emsize</var>]]</dt> 
<dd>Constant character spacing mode. Currently ignored.</dd> 
<dt><code>cu</code> [<var>N</var>]</dt> 
<dd>Underline next <var>N</var> input lines including whitespace. Currently ignored.</dd> 
<dt><code>da</code> <var>divname</var></dt> 
<dd>Append to a diversion. Currently unsupported.</dd> 
<dt><code>dch</code> <var>macroname</var> [<var>dist</var>]</dt> 
<dd>Change a trap location in the current diversion. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>de</code> <var>macroname</var> [<var>endmacro</var>]</dt> 
<dd>Define a <code>roff</code> macro. Its syntax can be either <pre>.<code>de</code> <var>macroname</var>
<var>definition</var>
..</pre> <p>or</p> <pre>.<code>de</code> <var>macroname endmacro</var>
<var>definition</var>
.<var>endmacro</var></pre> <p>Both forms define or redefine the macro <var>macroname</var> to represent the <var>definition</var>, which may consist of one or more input lines, including the newline characters terminating each line, optionally containing calls to <code>roff</code> requests, <code>roff</code> macros or high-level macros like <a href="/docs/linux/man/7-man/">man</a>(7) or <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) macros, whichever applies to the document in question.</p> <p>Specifying a custom <var>endmacro</var> works in the same way as for <code>ig</code>; namely, the call to ‘.<var>endmacro</var>’ first ends the <var>definition</var>, and after that, it is also evaluated as a <code>roff</code> request or <code>roff</code> macro, but not as a high-level macro.</p> <p>The macro can be invoked later using the syntax</p>  <p>.<var>macroname</var> [<var>argument</var> [<var>argument ...</var>]]</p> <p>Regarding argument parsing, see MACRO SYNTAX above.</p> <p>The line invoking the macro will be replaced in the input stream by the <var>definition</var>, replacing all occurrences of \\$<var>N</var>, where <var>N</var> is a digit, by the <var>N</var>th <var>argument</var>. For example,</p> <pre>.de ZN
\fI\^\\$1\^\fP\\$2
..
.ZN XtFree .</pre> <p>produces</p>  <p>\fI\^XtFree\^\fP.</p> <p>in the input stream, and thus in the output: <i>XtFree</i>. Each occurrence of \\$* is replaced with all the arguments, joined together with single space characters. The variant \\$@ is similar, except that each argument is individually quoted.</p> <p>Since macros and user-defined strings share a common string table, defining a macro <var>macroname</var> clobbers the user-defined string <var>macroname</var>, and the <var>definition</var> can also be printed using the ‘\*’ string interpolation syntax described below <code>ds</code>, but this is rarely useful because every macro definition contains at least one explicit newline character.</p> <p>In order to prevent endless recursion, both groff and <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) limit the stack depth for expanding macros and strings to a large, but finite number, and <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) also limits the length of the expanded input line. Do not rely on the exact values of these limits.</p> </dd> 
<dt><code>de1</code> <var>macroname</var> [<var>endmacro</var>]</dt> 
<dd>Define a <code>roff</code> macro that will be executed with <code>roff</code> compatibility mode switched off during macro execution. This is a groff extension. Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>de</code>.</dd> 
<dt><code>defcolor</code> <var>newname scheme component ...</var></dt> 
<dd>Define a color name. This is a groff extension and currently ignored.</dd> 
<dt><code>dei</code> <var>macrostring</var> [<var>endstring</var>]</dt> 
<dd>Define a <code>roff</code> macro, specifying the macro name indirectly (groff extension). The syntax of this request is the same as that of <code>de</code>. The effect is the same as:  <p>.<code>de</code> \*[<var>macrostring</var>] [\*[<var>endstring</var>]]</p> </dd> 
<dt><code>dei1</code> <var>macrostring</var> [<var>endstring</var>]</dt> 
<dd>Define a <code>roff</code> macro that will be executed with <code>roff</code> compatibility mode switched off during macro execution, specifying the macro name indirectly (groff extension). Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>dei</code>.</dd> 
<dt><code>device</code> <var>string ...</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>devicem</code> <var>stringname</var></dt> 
<dd>These two requests only make sense with the groff-specific intermediate output format and are unsupported.</dd> 
<dt><code>di</code> <var>divname</var></dt> 
<dd>Begin a diversion. Currently unsupported.</dd> 
<dt><code>do</code> <var>command</var> [<var>argument ...</var>]</dt> 
<dd>Execute <code>roff</code> request or macro line with compatibility mode disabled. Currently unsupported.</dd> 
<dt><code>ds</code> <var>stringname</var> [[&quot;]<var>string</var>]</dt> 
<dd>Define a user-defined string. The <var>stringname</var> and <var>string</var> arguments are space-separated. If the <var>string</var> begins with a double-quote character, that character will not be part of the string. All remaining characters on the input line form the <var>string</var>, including whitespace and double-quote characters, even trailing ones. <p>The <var>string</var> can be interpolated into subsequent text by using \*[<var>stringname</var>] for a <var>stringname</var> of arbitrary length, or \*(NN or \*N if the length of <var>stringname</var> is two or one characters, respectively. Interpolation can be prevented by escaping the leading backslash; that is, an asterisk preceded by an even number of backslashes does not trigger string interpolation.</p> <p>Since user-defined strings and macros share a common string table, defining a string <var>stringname</var> clobbers the macro <var>stringname</var>, and the <var>stringname</var> used for defining a string can also be invoked as a macro, in which case the following input line will be appended to the <var>string</var>, forming a new input line passed to the <code>roff</code> parser. For example,</p> <pre>.ds badidea .S
.badidea
H SYNOPSIS</pre> <p>invokes the <code>SH</code> macro when used in a <a href="/docs/linux/man/7-man/">man</a>(7) document. Such abuse is of course strongly discouraged.</p> </dd> 
<dt><code>ds1</code> <var>stringname</var> [[&quot;]<var>string</var>]</dt> 
<dd>Define a user-defined string that will be expanded with <code>roff</code> compatibility mode switched off during string expansion. This is a groff extension. Since <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) does not implement <code>roff</code> compatibility mode at all, it handles this request as an alias for <code>ds</code>.</dd> 
<dt><code>dwh</code> <var>dist macroname</var></dt> 
<dd>Set a location trap in the current diversion. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>dt</code> [<var>dist macroname</var>]</dt> 
<dd>Set a trap within a diversion. Currently unsupported.</dd> 
<dt><code>ec</code> [<var>char</var>]</dt> 
<dd>Enable the escape mechanism and change the escape character. The <var>char</var> argument defaults to the backslash (‘\’).</dd> 
<dt><code>ecr</code></dt> 
<dd>Restore the escape character. Currently unsupported.</dd> 
<dt><code>ecs</code></dt> 
<dd>Save the escape character. Currently unsupported.</dd> 
<dt><code>el</code> <var>body</var></dt> 
<dd>The “else” half of an if/else conditional. Pops a result off the stack of conditional evaluations pushed by <code>ie</code> and uses it as its conditional. If no stack entries are present (e.g., due to no prior <code>ie</code> calls) then false is assumed. The syntax of this request is similar to <code>if</code> except that the conditional is missing.</dd> 
<dt><code>em</code> <var>macroname</var></dt> 
<dd>Set a trap at the end of input. Currently unsupported.</dd> 
<dt><code>EN</code></dt> 
<dd>End an equation block. See <code>EQ</code>.</dd> 
<dt><code>eo</code></dt> 
<dd>Disable the escape mechanism completely.</dd> 
<dt><code>EP</code></dt> 
<dd>End a picture started by <code>BP</code>. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>EQ</code></dt> 
<dd>Begin an equation block. See eqn(7) for a description of the equation language.</dd> 
<dt><code>errprint</code> <var>message</var></dt> 
<dd>Print a string like an error message. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>ev</code> [<var>envname</var>]</dt> 
<dd>Switch to another environment. Currently unsupported.</dd> 
<dt><code>evc</code> [<var>envname</var>]</dt> 
<dd>Copy an environment into the current environment. Currently unsupported.</dd> 
<dt><code>ex</code></dt> 
<dd>Abort processing and exit. Currently unsupported.</dd> 
<dt><code>fallback</code> <var>curfont font ...</var></dt> 
<dd>Select the fallback sequence for a font. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fam</code> [<var>familyname</var>]</dt> 
<dd>Change the font family. This is a groff extension and currently ignored.</dd> 
<dt><code>fc</code> [<var>delimchar</var> [<var>padchar</var>]]</dt> 
<dd>Define a delimiting and a padding character for fields. Currently unsupported.</dd> 
<dt><code>fchar</code> <var>glyphname</var> [<var>string</var>]</dt> 
<dd>Define a fallback glyph. Currently unsupported.</dd> 
<dt><code>fcolor</code> <var>colorname</var></dt> 
<dd>Set the fill color for \D objects. This is a groff extension and currently ignored.</dd> 
<dt><code>fdeferlig</code> <var>font string ...</var></dt> 
<dd>Defer ligature building. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>feature</code> <code>+</code>|<code>-</code><var>name</var></dt> 
<dd>Enable or disable an OpenType feature. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fi</code></dt> 
<dd>Break the output line and switch to fill mode, which is active by default but can be ended with the <code>nf</code> request. In fill mode, input from subsequent input lines is added to the same output line until the next word no longer fits, at which point the output line is broken. This request is implied by the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Sh</code> macro and by the <a href="/docs/linux/man/7-man/">man</a>(7) <code>SH</code>, <code>SS</code>, and <code>EE</code> macros.</dd> 
<dt><code>fkern</code> <var>font minkern</var></dt> 
<dd>Control the use of kerning tables for a font. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fl</code></dt> 
<dd>Flush output. Currently ignored.</dd> 
<dt><code>flig</code> <var>font string char ...</var></dt> 
<dd>Define ligatures. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fp</code> <var>position font</var> [<var>filename</var>]</dt> 
<dd>Assign font position. Currently ignored.</dd> 
<dt><code>fps</code> <var>mapname ...</var></dt> 
<dd>Mount a font with a special character map. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fschar</code> <var>font glyphname</var> [<var>string</var>]</dt> 
<dd>Define a font-specific fallback glyph. This is a groff extension and currently unsupported.</dd> 
<dt><code>fspacewidth</code> <var>font</var> [<var>afmunits</var>]</dt> 
<dd>Set a font-specific width for the space character. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>fspecial</code> <var>curfont</var> [<var>font ...</var>]</dt> 
<dd>Conditionally define a special font. This is a groff extension and currently ignored.</dd> 
<dt><code>ft</code> [<var>font</var>]</dt> 
<dd>Change the font; see Font Selection. The <var>font</var> argument defaults to <code>P</code>.</dd> 
<dt><code>ftr</code> <var>newname</var> [<var>oldname</var>]</dt> 
<dd>Translate font name. This is a groff extension and currently ignored.</dd> 
<dt><code>fzoom</code> <var>font</var> [<var>permille</var>]</dt> 
<dd>Zoom font size. Currently ignored.</dd> 
<dt><code>gcolor</code> [<var>colorname</var>]</dt> 
<dd>Set glyph color. This is a groff extension and currently ignored.</dd> 
<dt><code>hc</code> [<var>char</var>]</dt> 
<dd>Set the hyphenation character. Currently ignored.</dd> 
<dt><code>hcode</code> <var>char code ...</var></dt> 
<dd>Set hyphenation codes of characters. Currently ignored.</dd> 
<dt><code>hidechar</code> <var>font char ...</var></dt> 
<dd>Hide characters in a font. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>hla</code> <var>language</var></dt> 
<dd>Set hyphenation language. This is a groff extension and currently ignored.</dd> 
<dt><code>hlm</code> [<var>number</var>]</dt> 
<dd>Set maximum number of consecutive hyphenated lines. Currently ignored.</dd> 
<dt><code>hpf</code> <var>filename</var></dt> 
<dd>Load hyphenation pattern file. This is a groff extension and currently ignored.</dd> 
<dt><code>hpfa</code> <var>filename</var></dt> 
<dd>Load hyphenation pattern file, appending to the current patterns. This is a groff extension and currently ignored.</dd> 
<dt><code>hpfcode</code> <var>code code ...</var></dt> 
<dd>Define mapping values for character codes in hyphenation patterns. This is a groff extension and currently ignored.</dd> 
<dt><code>hw</code> <var>word ...</var></dt> 
<dd>Specify hyphenation points in words. Currently ignored.</dd> 
<dt><code>hy</code> [<var>mode</var>]</dt> 
<dd>Set automatic hyphenation mode. Currently ignored.</dd> 
<dt><code>hylang</code> <var>language</var></dt> 
<dd>Set hyphenation language. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>hylen</code> <var>nchar</var></dt> 
<dd>Minimum word length for hyphenation. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>hym</code> [<var>length</var>]</dt> 
<dd>Set hyphenation margin. This is a groff extension and currently ignored.</dd> 
<dt><code>hypp</code> <var>penalty ...</var></dt> 
<dd>Define hyphenation penalties. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>hys</code> [<var>length</var>]</dt> 
<dd>Set hyphenation space. This is a groff extension and currently ignored.</dd> 
<dt><code>ie</code> <var>condition body</var></dt> 
<dd>The “if” half of an if/else conditional. The result of the conditional is pushed into a stack used by subsequent invocations of <code>el</code>, which may be separated by any intervening input (or not exist at all). Its syntax is equivalent to <code>if</code>.</dd> 
<dt><code>if</code> <var>condition body</var></dt> 
<dd>Begin a conditional. This request can also be written as follows: <pre>.<code>if</code> <var>condition</var> \{<var>body</var>
<var>body ...</var>\}</pre> <pre>.<code>if</code> <var>condition</var> \{\
<var>body ...</var>
.\}</pre> <p>The <var>condition</var> is a boolean expression. Currently, <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) supports the following subset of roff conditionals:</p> <ul> <li>If ‘!’ is prefixed to <var>condition</var>, it is logically inverted.</li> <li>If the first character of <var>condition</var> is ‘n’ (nroff mode) or ‘o’ (odd page), it evaluates to true, and the <var>body</var> starts with the next character.</li> <li>If the first character of <var>condition</var> is ‘e’ (even page), ‘t’ (troff mode), or ‘v’ (vroff mode), it evaluates to false, and the <var>body</var> starts with the next character.</li> <li>If the first character of <var>condition</var> is ‘c’ (character available), it evaluates to true if the following character is an ASCII character or a valid character escape sequence, or to false otherwise. The <var>body</var> starts with the character following that next character.</li> <li>If the first character of <var>condition</var> is ‘d’, it evaluates to true if the rest of <var>condition</var> is the name of an existing user defined macro or string; otherwise, it evaluates to false.</li> <li>If the first character of <var>condition</var> is ‘r’, it evaluates to true if the rest of <var>condition</var> is the name of an existing number register; otherwise, it evaluates to false.</li> <li>If the <var>condition</var> starts with a parenthesis or with an optionally signed integer number, it is evaluated according to the rules of Numerical expressions explained below. It evaluates to true if the result is positive, or to false if the result is zero or negative.</li> <li>Otherwise, the first character of <var>condition</var> is regarded as a delimiter and it evaluates to true if the string extending from its first to its second occurrence is equal to the string extending from its second to its third occurrence.</li> <li>If <var>condition</var> cannot be parsed, it evaluates to false.</li> </ul> <p>If a conditional is false, its children are not processed, but are syntactically interpreted to preserve the integrity of the input document. Thus,</p>  <p>.if t .ig</p> <p>will discard the ‘.ig’, which may lead to interesting results, but</p>  <p>.if t .if t \{\</p> <p>will continue to syntactically interpret to the block close of the final conditional. Sub-conditionals, in this case, obviously inherit the truth value of the parent.</p> <p>If the <var>body</var> section is begun by an escaped brace ‘\{’, scope continues until the end of the input line containing the matching closing-brace escape sequence ‘\}’. If the <var>body</var> is not enclosed in braces, scope continues until the end of the line. If the <var>condition</var> is followed by a <var>body</var> on the same line, whether after a brace or not, then requests and macros <i>must</i> begin with a control character. It is generally more intuitive, in this case, to write</p> <pre>.<code>if</code> <var>condition</var> \{\
.<var>request</var>
.\}</pre> <p>than having the request or macro follow as</p>  <p>.<code>if</code> <var>condition</var> \{.<var>request</var></p> <p>The scope of a conditional is always parsed, but only executed if the conditional evaluates to true.</p> <p>Note that the ‘\}’ is converted into a zero-width escape sequence if not passed as a standalone macro ‘.\}’. For example,</p>  <p>.Fl a \} b</p> <p>will result in ‘\}’ being considered an argument of the ‘Fl’ macro.</p> </dd> 
<dt><code>ig</code> [<var>endmacro</var>]</dt> 
<dd>Ignore input. Its syntax can be either <pre>.<code>ig</code>
<var>ignored text</var>
..</pre> <p>or</p> <pre>.<code>ig</code> <var>endmacro</var>
<var>ignored text</var>
.<var>endmacro</var></pre> <p>In the first case, input is ignored until a ‘..’ request is encountered on its own line. In the second case, input is ignored until the specified ‘.<var>endmacro</var>’ is encountered. Do not use the escape character ‘\’ anywhere in the definition of <var>endmacro</var>; it would cause very strange behaviour.</p> <p>When the <var>endmacro</var> is a roff request or a roff macro, like in</p>  <p>.ig if</p> <p>the subsequent invocation of <code>if</code> will first terminate the <var>ignored text</var>, then be invoked as usual. Otherwise, it only terminates the <var>ignored text</var>, and arguments following it or the ‘..’ request are discarded.</p> </dd> 
<dt><code>in</code> [[<code>+</code>|<code>-</code>]<var>width</var>]</dt> 
<dd>Change indentation. See <a href="/docs/linux/man/7-man/">man</a>(7). Ignored in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7).</dd> 
<dt><code>index</code> <var>register stringname substring</var></dt> 
<dd>Find a substring in a string. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>it</code> <var>expression macro</var></dt> 
<dd>Set an input line trap. The named <var>macro</var> will be invoked after processing the number of input text lines specified by the numerical <var>expression</var>. While evaluating the <var>expression</var>, the unit suffixes described below Scaling Widths are ignored.</dd> 
<dt><code>itc</code> <var>expression macro</var></dt> 
<dd>Set an input line trap, not counting lines ending with \c. Currently unsupported.</dd> 
<dt><code>IX</code> <var>class keystring</var></dt> 
<dd>To support the generation of a table of contents, <a href="/docs/linux/man/1-pod2man/">pod2man</a>(1) emits this user-defined macro, usually without defining it. To avoid reporting large numbers of spurious errors, <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) ignores it.</dd> 
<dt><code>kern</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Switch kerning on or off. Currently ignored.</dd> 
<dt><code>kernafter</code> <var>font char ... afmunits ...</var></dt> 
<dd>Increase kerning after some characters. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>kernbefore</code> <var>font char ... afmunits ...</var></dt> 
<dd>Increase kerning before some characters. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>kernpair</code> <var>font char ... font char ... afmunits</var></dt> 
<dd>Add a kerning pair to the kerning table. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>lc</code> [<var>glyph</var>]</dt> 
<dd>Define a leader repetition character. Currently unsupported.</dd> 
<dt><code>lc_ctype</code> <var>localename</var></dt> 
<dd>Set the <code>LC_CTYPE</code> locale. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>lds</code> <var>macroname string</var></dt> 
<dd>Define a local string. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>length</code> <var>register string</var></dt> 
<dd>Count the number of input characters in a string. Currently unsupported.</dd> 
<dt><code>letadj</code> <var>lspmin lshmin letss lspmax lshmax</var></dt> 
<dd>Dynamic letter spacing and reshaping. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>lf</code> <var>lineno</var> [<var>filename</var>]</dt> 
<dd>Change the line number for error messages. Ignored because insecure.</dd> 
<dt><code>lg</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Switch the ligature mechanism on or off. Currently ignored.</dd> 
<dt><code>lhang</code> <var>font char ... afmunits</var></dt> 
<dd>Hang characters at left margin. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>linetabs</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Enable or disable line-tabs mode. This is a groff extension and currently unsupported.</dd> 
<dt><code>ll</code> [[<code>+</code>|<code>-</code>]<var>width</var>]</dt> 
<dd>Change the output line length. If the <var>width</var> argument is omitted, the line length is reset to its previous value. The default setting for terminal output is 78n. If a sign is given, the line length is added to or subtracted from; otherwise, it is set to the provided value. Using this request in new manuals is discouraged for several reasons, among others because it overrides the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>-O</code> <code>width</code> command line option.</dd> 
<dt><code>lnr</code> <var>register</var> [<code>+</code>|<code>-</code>]<var>value</var> [<var>increment</var>]</dt> 
<dd>Set local number register. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>lnrf</code> <var>register</var> [<code>+</code>|<code>-</code>]<var>value</var> [<var>increment</var>]</dt> 
<dd>Set local floating-point register. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>lpfx</code> <var>string</var></dt> 
<dd>Set a line prefix. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>ls</code> [<var>factor</var>]</dt> 
<dd>Set line spacing. It takes one integer argument specifying the vertical distance of subsequent output text lines measured in v units. Currently ignored.</dd> 
<dt><code>lsm</code> <var>macroname</var></dt> 
<dd>Set a leading spaces trap. This is a groff extension and currently unsupported.</dd> 
<dt><code>lt</code> [[<code>+</code>|<code>-</code>]<var>width</var>]</dt> 
<dd>Set title line length. Currently ignored.</dd> 
<dt><code>mc</code> <var>glyph</var> [<var>dist</var>]</dt> 
<dd>Print margin character in the right margin. The <var>dist</var> is currently ignored; instead, 1n is used.</dd> 
<dt><code>mediasize</code> <var>media</var></dt> 
<dd>Set the device media size. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>minss</code> <var>width</var></dt> 
<dd>Set minimum word space. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>mk</code> [<var>register</var>]</dt> 
<dd>Mark vertical position. Currently ignored.</dd> 
<dt><code>mso</code> <var>filename</var></dt> 
<dd>Load a macro file using the search path. Ignored because insecure.</dd> 
<dt><code>na</code></dt> 
<dd>Disable adjusting without changing the adjustment mode. Currently ignored.</dd> 
<dt><code>ne</code> [<var>height</var>]</dt> 
<dd>Declare the need for the specified minimum vertical space before the next trap or the bottom of the page. Currently ignored.</dd> 
<dt><code>nf</code></dt> 
<dd>Break the output line and switch to no-fill mode. Subsequent input lines are kept together on the same output line even when exceeding the right margin, and line breaks in subsequent input cause output line breaks. This request is implied by the <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) <code>Bd</code> <code>-unfilled</code> and <code>Bd</code> <code>-literal</code> macros and by the <a href="/docs/linux/man/7-man/">man</a>(7) <code>EX</code> macro. The <code>fi</code> request switches back to the default fill mode.</dd> 
<dt><code>nh</code></dt> 
<dd>Turn off automatic hyphenation mode. Currently ignored.</dd> 
<dt><code>nhychar</code> <var>char ...</var></dt> 
<dd>Define hyphenation-inhibiting characters. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>nm</code> [<var>start</var> [<var>inc</var> [<var>space</var> [<var>indent</var>]]]]</dt> 
<dd>Print line numbers. Currently unsupported.</dd> 
<dt><code>nn</code> [<var>number</var>]</dt> 
<dd>Temporarily turn off line numbering. Currently unsupported.</dd> 
<dt><code>nop</code> <var>body</var></dt> 
<dd>Execute the rest of the input line as a request, macro, or text line, skipping the <code>nop</code> request and any space characters immediately following it. This is mostly used to indent text lines inside macro definitions.</dd> 
<dt><code>nr</code> <var>register</var> [<code>+</code>|<code>-</code>]<var>expression</var> [<var>stepsize</var>]</dt> 
<dd>Define or change a register. A register is an arbitrary string value that defines some sort of state, which influences parsing and/or formatting. For the syntax of <var>expression</var>, see Numerical expressions below. If it is prefixed by a sign, the register will be incremented or decremented instead of assigned to. <p>The <var>stepsize</var> is used by the <code>\n+</code> auto-increment feature. It remains unchanged when omitted while changing an existing register, and it defaults to 0 when defining a new register.</p> <p>The following <var>register</var> is handled specially:</p> <dl> 
<dt><code>nS</code></dt> 
<dd>If set to a positive integer value, certain <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) macros will behave in the same way as in the <i>SYNOPSIS</i> section. If set to 0, these macros will behave in the same way as outside the <i>SYNOPSIS</i> section, even when called within the <i>SYNOPSIS</i> section itself. Note that starting a new <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) section with the <code>Sh</code> macro will reset this register.</dd> </dl> </dd> 
<dt><code>nrf</code> <var>register</var> [<code>+</code>|<code>-</code>]<var>expression</var> [<var>increment</var>]</dt> 
<dd>Define or change a floating-point register. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>nroff</code></dt> 
<dd>Force nroff mode. This is a groff extension and currently ignored.</dd> 
<dt><code>ns</code></dt> 
<dd>Turn on no-space mode. Currently ignored.</dd> 
<dt><code>nx</code> [<var>filename</var>]</dt> 
<dd>Abort processing of the current input file and process another one. Ignored because insecure.</dd> 
<dt><code>open</code> <var>stream file</var></dt> 
<dd>Open a file for writing. Ignored because insecure.</dd> 
<dt><code>opena</code> <var>stream file</var></dt> 
<dd>Open a file for appending. Ignored because insecure.</dd> 
<dt><code>os</code></dt> 
<dd>Output saved vertical space. Currently ignored.</dd> 
<dt><code>output</code> <var>string</var></dt> 
<dd>Output directly to intermediate output. Not supported.</dd> 
<dt><code>padj</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Globally control paragraph-at-once adjustment. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>papersize</code> <var>media</var></dt> 
<dd>Set the paper size. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>pc</code> [<var>char</var>]</dt> 
<dd>Change the page number character. Currently ignored.</dd> 
<dt><code>pev</code></dt> 
<dd>Print environments. This is a groff extension and currently ignored.</dd> 
<dt><code>pi</code> <var>command</var></dt> 
<dd>Pipe output to a shell command. Ignored because insecure.</dd> 
<dt><code>PI</code></dt> 
<dd>Low-level request used by <code>BP</code>. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>pl</code> [[<code>+</code>|<code>-</code>]<var>height</var>]</dt> 
<dd>Change page length. Currently ignored.</dd> 
<dt><code>pm</code></dt> 
<dd>Print names and sizes of macros, strings, and diversions to standard error output. Currently ignored.</dd> 
<dt><code>pn</code> [<code>+</code>|<code>-</code>]<var>number</var></dt> 
<dd>Change the page number of the next page. Currently ignored.</dd> 
<dt><code>pnr</code></dt> 
<dd>Print all number registers on standard error output. Currently ignored.</dd> 
<dt><code>po</code> [[<code>+</code>|<code>-</code>]<var>offset</var>]</dt> 
<dd>Set a horizontal page offset. If no argument is specified, the page offset is reverted to its previous value. If a sign is specified, the new page offset is calculated relative to the current one; otherwise, it is absolute. The argument follows the syntax of Scaling Widths and the default scaling unit is <code>m</code>.</dd> 
<dt><code>ps</code> [[<code>+</code>|<code>-</code>]size]</dt> 
<dd>Change point size. Currently ignored.</dd> 
<dt><code>psbb</code> <var>filename</var></dt> 
<dd>Retrieve the bounding box of a PostScript file. Currently unsupported.</dd> 
<dt><code>pshape</code> <var>indent length ...</var></dt> 
<dd>Set a special shape for the current paragraph. This is a Heirloom extension and currently unsupported.</dd> 
<dt><code>pso</code> <var>command</var></dt> 
<dd>Include output of a shell command. Ignored because insecure.</dd> 
<dt><code>ptr</code></dt> 
<dd>Print the names and positions of all traps on standard error output. This is a groff extension and currently ignored.</dd> 
<dt><code>pvs</code> [[<code>+</code>|<code>-</code>]<var>height</var>]</dt> 
<dd>Change post-vertical spacing. This is a groff extension and currently ignored.</dd> 
<dt><code>rchar</code> <var>glyph ...</var></dt> 
<dd>Remove glyph definitions. Currently unsupported.</dd> 
<dt><code>rd</code> [<var>prompt</var> [<var>argument ...</var>]]</dt> 
<dd>Read from standard input. Currently ignored.</dd> 
<dt><code>recursionlimit</code> <var>maxrec maxtail</var></dt> 
<dd>Set the maximum stack depth for recursive macros. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>return</code> [<var>twice</var>]</dt> 
<dd>Exit the presently executed macro and return to the caller. The argument is currently ignored.</dd> 
<dt><code>rfschar</code> <var>font glyph ...</var></dt> 
<dd>Remove font-specific fallback glyph definitions. Currently unsupported.</dd> 
<dt><code>rhang</code> <var>font char ... afmunits</var></dt> 
<dd>Hang characters at right margin. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>rj</code> [<var>N</var>]</dt> 
<dd>Justify the next <var>N</var> input lines to the right margin without filling. <var>N</var> defaults to 1. An argument of 0 or less ends right adjustment.</dd> 
<dt><code>rm</code> <var>macroname</var></dt> 
<dd>Remove a request, macro or string.</dd> 
<dt><code>rn</code> <var>oldname newname</var></dt> 
<dd>Rename a request, macro, diversion, or string. In <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), user-defined macros, <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) macros, and user-defined strings can be renamed, but renaming of predefined strings and of <code>roff</code> requests is not supported, and diversions are not implemented at all.</dd> 
<dt><code>rnn</code> <var>oldname newname</var></dt> 
<dd>Rename a number register. Currently unsupported.</dd> 
<dt><code>rr</code> <var>register</var></dt> 
<dd>Remove a register.</dd> 
<dt><code>rs</code></dt> 
<dd>End no-space mode. Currently ignored.</dd> 
<dt><code>rt</code> [<var>dist</var>]</dt> 
<dd>Return to marked vertical position. Currently ignored.</dd> 
<dt><code>schar</code> <var>glyph</var> [<var>string</var>]</dt> 
<dd>Define global fallback glyph. This is a groff extension and currently unsupported.</dd> 
<dt><code>sentchar</code> <var>char ...</var></dt> 
<dd>Define sentence-ending characters. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>shc</code> [<var>glyph</var>]</dt> 
<dd>Change the soft hyphen character. Currently ignored.</dd> 
<dt><code>shift</code> [<var>number</var>]</dt> 
<dd>Shift macro arguments <var>number</var> times, by default once: \\$i becomes what \\$i+number was. Also decrement \n(.$ by <var>number</var>.</dd> 
<dt><code>sizes</code> <var>size ...</var></dt> 
<dd>Define permissible point sizes. This is a groff extension and currently ignored.</dd> 
<dt><code>so</code> <var>filename</var></dt> 
<dd>Include a source file. The file is read and its contents processed as input in place of the <code>so</code> request line. To avoid inadvertent inclusion of unrelated files, <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) only accepts relative paths not containing the strings &quot;../&quot; and &quot;/..&quot;. <p>This request requires <a href="/docs/linux/man/1-man/">man</a>(1) to change to the right directory before calling <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), per convention to the root of the manual tree. Typical usage looks like:</p>  <p><code>.so man3/Xcursor.3</code></p> <p>As the whole concept is rather fragile, the use of <code>so</code> is discouraged. Use <a href="/docs/linux/man/1-ln/">ln</a>(1) instead.</p> </dd> 
<dt><code>sp</code> [<var>height</var>]</dt> 
<dd>Break the output line and emit vertical space. The argument follows the syntax of Scaling Widths and defaults to one blank line (<code>1v</code>).</dd> 
<dt><code>spacewidth</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Set the space width from the font metrics file. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>special</code> [<var>font ...</var>]</dt> 
<dd>Define a special font. This is a groff extension and currently ignored.</dd> 
<dt><code>spreadwarn</code> [<var>width</var>]</dt> 
<dd>Warn about wide spacing between words. Currently ignored.</dd> 
<dt><code>ss</code> <var>wordspace</var> [<var>sentencespace</var>]</dt> 
<dd>Set space character size. Currently ignored.</dd> 
<dt><code>sty</code> <var>position style</var></dt> 
<dd>Associate style with a font position. This is a groff extension and currently ignored.</dd> 
<dt><code>substring</code> <var>stringname startpos</var> [<var>endpos</var>]</dt> 
<dd>Replace a user-defined string with a substring. Currently unsupported.</dd> 
<dt><code>sv</code> [<var>height</var>]</dt> 
<dd>Save vertical space. Currently ignored.</dd> 
<dt><code>sy</code> <var>command</var></dt> 
<dd>Execute shell command. Ignored because insecure.</dd> 
<dt><code>T&amp;</code></dt> 
<dd>Re-start a table layout, retaining the options of the prior table invocation. See <code>TS</code>.</dd> 
<dt><code>ta</code> [<var>width ...</var> [<code>T</code> <var>width ...</var>]]</dt> 
<dd>Set tab stops. Each <var>width</var> argument follows the syntax of Scaling Widths. If prefixed by a plus sign, it is relative to the previous tab stop. The arguments after the <code>T</code> marker are used repeatedly as often as needed; for each reuse, they are taken relative to the last previously established tab stop. When <code>ta</code> is called without arguments, all tab stops are cleared.</dd> 
<dt><code>tc</code> [<var>glyph</var>]</dt> 
<dd>Change tab repetition character. Currently unsupported.</dd> 
<dt><code>TE</code></dt> 
<dd>End a table context. See <code>TS</code>.</dd> 
<dt><code>ti</code> [<code>+</code>|<code>-</code>]<var>width</var></dt> 
<dd>Break the output line and indent the next output line by <var>width</var>. If a sign is specified, the temporary indentation is calculated relative to the current indentation; otherwise, it is absolute. The argument follows the syntax of Scaling Widths and the default scaling unit is <code>m</code>.</dd> 
<dt><code>tkf</code> <var>font minps width1 maxps width2</var></dt> 
<dd>Enable track kerning for a font. Currently ignored.</dd> 
<dt><code>tl</code> '<var>left</var>'<var>center</var>'<var>right</var>'</dt> 
<dd>Print a title line. Currently unsupported.</dd> 
<dt><code>tm</code> <var>string</var></dt> 
<dd>Print to standard error output. Currently ignored.</dd> 
<dt><code>tm1</code> <var>string</var></dt> 
<dd>Print to standard error output, allowing leading blanks. This is a groff extension and currently ignored.</dd> 
<dt><code>tmc</code> <var>string</var></dt> 
<dd>Print to standard error output without a trailing newline. This is a groff extension and currently ignored.</dd> 
<dt><code>tr</code> <var>glyph glyph ...</var></dt> 
<dd>Output character translation. The first glyph in each pair is replaced by the second one. Character escapes can be used; for example,  <p><code>tr \(xx\(yy</code></p> <p>replaces all invocations of \(xx with \(yy.</p> </dd> 
<dt><code>track</code> <var>font minps width1 maxps width2</var></dt> 
<dd>Static letter space tracking. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>transchar</code> <var>char ...</var></dt> 
<dd>Define transparent characters for sentence-ending. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>trf</code> <var>filename</var></dt> 
<dd>Output the contents of a file, disallowing invalid characters. This is a groff extension and ignored because insecure.</dd> 
<dt><code>trimat</code> <var>left top width height</var></dt> 
<dd>Set the TrimBox page parameter for PDF generation. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>trin</code> <var>glyph glyph ...</var></dt> 
<dd>Output character translation, ignored by <code>asciify</code>. Currently unsupported.</dd> 
<dt><code>trnt</code> <var>glyph glyph ...</var></dt> 
<dd>Output character translation, ignored by \!. Currently unsupported.</dd> 
<dt><code>troff</code></dt> 
<dd>Force troff mode. This is a groff extension and currently ignored.</dd> 
<dt><code>TS</code></dt> 
<dd>Begin a table, which formats input in aligned rows and columns. See tbl(7) for a description of the tbl language.</dd> 
<dt><code>uf</code> <var>font</var></dt> 
<dd>Globally set the underline font. Currently ignored.</dd> 
<dt><code>ul</code> [<var>N</var>]</dt> 
<dd>Underline next <var>N</var> input lines. Currently ignored.</dd> 
<dt><code>unformat</code> <var>divname</var></dt> 
<dd>Unformat spaces and tabs in a diversion. Currently unsupported.</dd> 
<dt><code>unwatch</code> <var>macroname</var></dt> 
<dd>Disable notification for string or macro. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>unwatchn</code> <var>register</var></dt> 
<dd>Disable notification for register. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>vpt</code> [<code>1</code> | <code>0</code>]</dt> 
<dd>Enable or disable vertical position traps. This is a groff extension and currently ignored.</dd> 
<dt><code>vs</code> [[<code>+</code>|<code>-</code>]<var>height</var>]</dt> 
<dd>Change vertical spacing. Currently ignored.</dd> 
<dt><code>warn</code> <var>flags</var></dt> 
<dd>Set warning level. Currently ignored.</dd> 
<dt><code>warnscale</code> <var>si</var></dt> 
<dd>Set the scaling indicator used in warnings. This is a groff extension and currently ignored.</dd> 
<dt><code>watch</code> <var>macroname</var></dt> 
<dd>Notify on change of string or macro. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>watchlength</code> <var>maxlength</var></dt> 
<dd>On change, report the contents of macros and strings up to the specified length. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>watchn</code> <var>register</var></dt> 
<dd>Notify on change of register. This is a Heirloom extension and currently ignored.</dd> 
<dt><code>wh</code> <var>dist</var> [<var>macroname</var>]</dt> 
<dd>Set a page location trap. Currently unsupported.</dd> 
<dt><code>while</code> <var>condition body</var></dt> 
<dd>Repeated execution while a <var>condition</var> is true, with syntax similar to <code>if</code>. Currently implemented with two restrictions: cannot nest, and each loop must start and end in the same scope.</dd> 
<dt><code>write</code> [&quot;]<var>string</var></dt> 
<dd>Write to an open file. Ignored because insecure.</dd> 
<dt><code>writec</code> [&quot;]<var>string</var></dt> 
<dd>Write to an open file without appending a newline. Ignored because insecure.</dd> 
<dt><code>writem</code> <var>macroname</var></dt> 
<dd>Write macro or string to an open file. Ignored because insecure.</dd> 
<dt><code>xflag</code> <var>level</var></dt> 
<dd>Set the extension level. This is a Heirloom extension and currently ignored.</dd>
</dl> <h3>Numerical expressions</h3>
<p>The <code>nr</code>, <code>if</code>, and <code>ie</code> requests accept integer numerical expressions as arguments. These are always evaluated using the C <var>int</var> type; integer overflow works the same way as in the C language. Numbers consist of an arbitrary number of digits ‘0’ to ‘9’ prefixed by an optional sign ‘+’ or ‘-’. Each number may be followed by one optional scaling unit described below Scaling Widths. The following equations hold:</p> <pre>1i = 6v = 6P = 10m = 10n = 72p = 1000M = 240u = 240
254c = 100i = 24000u = 24000
1f = 65536u = 65536</pre> <p>The following binary operators are implemented. Unless otherwise stated, they behave as in the C language:</p>

<dl> 
<dt><code>+</code></dt> 
<dd>addition</dd> 
<dt><code>-</code></dt> 
<dd>subtraction</dd> 
<dt><code>*</code></dt> 
<dd>multiplication</dd> 
<dt><code>/</code></dt> 
<dd>division</dd> 
<dt><code>%</code></dt> 
<dd>remainder of division</dd> 
<dt><code>&lt;</code></dt> 
<dd>less than</dd> 
<dt><code>&gt;</code></dt> 
<dd>greater than</dd> 
<dt><code>==</code></dt> 
<dd>equal to</dd> 
<dt><code>=</code></dt> 
<dd>equal to, same effect as <code>==</code> (this differs from C)</dd> 
<dt><code>&lt;=</code></dt> 
<dd>less than or equal to</dd> 
<dt><code>&gt;=</code></dt> 
<dd>greater than or equal to</dd> 
<dt><code>&lt;&gt;</code></dt> 
<dd>not equal to (corresponds to C <code>!=</code>; this one is of limited portability, it is supported by Heirloom roff, but not by groff)</dd> 
<dt><code>&amp;</code></dt> 
<dd>logical and (corresponds to C <code>&amp;&amp;</code>)</dd> 
<dt><code>:</code></dt> 
<dd>logical or (corresponds to C <code>||</code>)</dd> 
<dt><code>&lt;?</code></dt> 
<dd>minimum (not available in C)</dd> 
<dt><code>&gt;?</code></dt> 
<dd>maximum (not available in C)</dd>
</dl>
<p>There is no concept of precedence; evaluation proceeds from left to right, except when subexpressions are enclosed in parentheses. Inside parentheses, whitespace is ignored.</p> <h2>ESCAPE SEQUENCE REFERENCE</h2>
<p>The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>roff</code> parser recognises the following escape sequences. In <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) documents, using escape sequences is discouraged except for those described in the LANGUAGE SYNTAX section above.</p>
<p>A backslash followed by any character not listed here simply prints that character itself.</p>
<dl> 
<dt><code>\&lt;newline&gt;</code></dt> 
<dd>A backslash at the end of an input line can be used to continue the logical input line on the next physical input line, joining the text on both lines together as if it were on a single input line.</dd> 
<dt><code>\&lt;space&gt;</code></dt> 
<dd>The escape sequence backslash-space (‘\ ’) is an unpaddable space-sized non-breaking space character; see Whitespace and <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7).</dd> 
<dt><code>\!</code></dt> 
<dd>Embed text up to and including the end of the input line into the current diversion or into intermediate output without interpreting requests, macros, and escapes. Currently unsupported.</dd> 
<dt><code>\&quot;</code></dt> 
<dd>The rest of the input line is treated as Comments.</dd> 
<dt><code>\#</code></dt> 
<dd>Line continuation with comment. Discard the rest of the physical input line and continue the logical input line on the next physical input line, joining the text on both lines together as if it were on a single input line. This is a groff extension.</dd> 
<dt><code>\$</code><var>arg</var></dt> 
<dd>Macro argument expansion, see <code>de</code>.</dd> 
<dt><code>\%</code></dt> 
<dd>Hyphenation allowed at this point of the word; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\&amp;</code></dt> 
<dd>Non-printing zero-width character, often used for various kinds of escaping; see Whitespace, <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), and the “MACRO SYNTAX” and “Delimiters” sections in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7).</dd> 
<dt><code>\'</code></dt> 
<dd>Acute accent special character; use <code>\(aa</code> instead.</dd> 
<dt><code>\(</code><var>cc</var></dt> 
<dd>Special Characters with two-letter names, see <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7).</dd> 
<dt><code>\)</code></dt> 
<dd>Zero-width space transparent to end-of-sentence detection; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\*[</code><var>name</var><code>]</code></dt> 
<dd>Interpolate the string with the <var>name</var>. For short names, there are variants <code>\*</code><var>c</var> and <code>\*(</code><var>cc</var>. <p>One string is predefined on the <code>roff</code> language level: <code>\*(.T</code> expands to the name of the output device, for example ascii, utf8, ps, pdf, html, or markdown.</p> <p>Macro sets traditionally predefine additional strings which are not portable and differ across implementations. Those supported by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) are listed in <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7).</p> <p>Strings can be defined, changed, and deleted with the <code>ds</code>, <code>as</code>, and <code>rm</code> requests.</p> </dd> 
<dt><code>\,</code></dt> 
<dd>Left italic correction (groff extension); ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\-</code></dt> 
<dd>Special character “mathematical minus sign”; see <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7) for details.</dd> 
<dt><code>\/</code></dt> 
<dd>Right italic correction (groff extension); ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\:</code></dt> 
<dd>Breaking the line is allowed at this point of the word without inserting a hyphen.</dd> 
<dt><code>\?</code></dt> 
<dd>Embed the text up to the next <code>\?</code> into the current diversion without interpreting requests, macros, and escapes. This is a groff extension and currently unsupported.</dd> 
<dt><code>\[</code><var>name</var><code>]</code></dt> 
<dd>Special Characters with names of arbitrary length, see <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7).</dd> 
<dt><code>\^</code></dt> 
<dd>One-twelfth em half-narrow space character, effectively zero-width in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\_</code></dt> 
<dd>Underline special character; use <code>\(ul</code> instead.</dd> 
<dt><code>\`</code></dt> 
<dd>Grave accent special character; use <code>\(ga</code> instead.</dd> 
<dt><code>\{</code></dt> 
<dd>Begin conditional input; see <code>if</code>.</dd> 
<dt><code>\|</code></dt> 
<dd>One-sixth em narrow space character, effectively zero-width in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\}</code></dt> 
<dd>End conditional input; see <code>if</code>.</dd> 
<dt><code>\~</code></dt> 
<dd>Paddable non-breaking space character.</dd> 
<dt><code>\0</code></dt> 
<dd>Digit width space character.</dd> 
<dt><code>\A'</code><var>string</var><code>'</code></dt> 
<dd>Anchor definition; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\a</code></dt> 
<dd>Leader character; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\B'</code><var>string</var><code>'</code></dt> 
<dd>Interpolate ‘1’ if <var>string</var> conforms to the syntax of Numerical expressions explained above or ‘0’ otherwise.</dd> 
<dt><code>\b'</code><var>string</var><code>'</code></dt> 
<dd>Bracket building function; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\C'</code><var>name</var><code>'</code></dt> 
<dd>Special Characters with names of arbitrary length.</dd> 
<dt><code>\c</code></dt> 
<dd>When encountered at the end of an input text line, the next input text line is considered to continue that line, even if there are request or macro lines in between. No whitespace is inserted.</dd> 
<dt><code>\D'</code><var>string</var><code>'</code></dt> 
<dd>Draw graphics function; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\d</code></dt> 
<dd>Move down by half a line; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\E</code></dt> 
<dd>Escape character intended to not be interpreted in copy mode. In <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), it currently does the same as <code>\</code> itself.</dd> 
<dt><code>\e</code></dt> 
<dd>Backslash special character.</dd> 
<dt><code>\F[</code><var>name</var><code>]</code></dt> 
<dd>Switch font family (groff extension); ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\F</code><var>c</var> and <code>\F(</code><var>cc</var>.</dd> 
<dt><code>\f[</code><var>name</var><code>]</code></dt> 
<dd>Switch to the font <var>name</var>, see Font Selection. For short names, there are variants <code>\f</code><var>c</var> and <code>\f(</code><var>cc</var>. An empty name <code>\f[]</code> defaults to <code>\fP</code>.</dd> 
<dt><code>\g[</code><var>name</var><code>]</code></dt> 
<dd>Interpolate the format of a number register; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\g</code><var>c</var> and <code>\g(</code><var>cc</var>.</dd> 
<dt><code>\H'</code>[+|-]<var>number</var><code>'</code></dt> 
<dd>Set the height of the current font; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\h'</code>[<code>|</code>]<var>width</var><code>'</code></dt> 
<dd>Horizontal motion. If the vertical bar is given, the motion is relative to the current indentation. Otherwise, it is relative to the current position. The default scaling unit is <code>m</code>.</dd> 
<dt><code>\k[</code><var>name</var><code>]</code></dt> 
<dd>Mark horizontal input place in register; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\k</code><var>c</var> and <code>\k(</code><var>cc</var>.</dd> 
<dt><code>\L'</code><var>number</var>[<var>c</var>]<code>'</code></dt> 
<dd>Vertical line drawing function; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\l'</code><var>width</var>[<var>c</var>]<code>'</code></dt> 
<dd>Draw a horizontal line of <var>width</var> using the glyph <var>c</var>.</dd> 
<dt><code>\M[</code><var>name</var><code>]</code></dt> 
<dd>Set fill (background) color (groff extension); ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\M</code><var>c</var> and <code>\M(</code><var>cc</var>.</dd> 
<dt><code>\m[</code><var>name</var><code>]</code></dt> 
<dd>Set glyph drawing color (groff extension); ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\m</code><var>c</var> and <code>\m(</code><var>cc</var>.</dd> 
<dt><code>\N'</code><var>number</var><code>'</code></dt> 
<dd>Character <var>number</var> on the current font.</dd> 
<dt><code>\n</code>[+|-]<code>[</code><var>name</var><code>]</code></dt> 
<dd>Interpolate the number register <var>name</var>. For short names, there are variants <code>\n</code><var>c</var> and <code>\n(</code><var>cc</var>. If the optional sign is specified, the register is first incremented or decremented by the <var>stepsize</var> that was specified in the relevant <code>nr</code> request, and the changed value is interpolated.</dd> 
<dt><code>\O</code><var>digit</var>, <code>\O[5</code>arguments<code>]</code></dt> 
<dd>Suppress output. This is a groff extension and currently unsupported. With an argument of <code>1</code>, <code>2</code>, <code>3</code>, or <code>4</code>, it is ignored.</dd> 
<dt><code>\o'</code><var>string</var><code>'</code></dt> 
<dd>Overstrike, writing all the characters contained in the <var>string</var> to the same output position. In terminal and HTML output modes, only the last one of the characters is visible.</dd> 
<dt><code>\p</code></dt> 
<dd>Break the output line at the end of the current word.</dd> 
<dt><code>\R'</code><var>name</var> [+|-]<var>number</var><code>'</code></dt> 
<dd>Set number register; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\r</code></dt> 
<dd>Move up by one line; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\S'</code><var>number</var><code>'</code></dt> 
<dd>Slant output; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\s'</code>[+|-]<var>number</var><code>'</code></dt> 
<dd>Change point size; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). Alternative forms <code>\s</code>[+|-]<var>n</var>, <code>\s</code>[+|-]<code>'</code><var>number</var><code>'</code>, <code>\s[</code>[+|-]<var>number</var><code>]</code>, and <code>\s</code>[+|-]<code>[</code><var>number</var><code>]</code> are also parsed and ignored.</dd> 
<dt><code>\t</code></dt> 
<dd>Horizontal tab; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\u</code></dt> 
<dd>Move up by half a line; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\V[</code><var>name</var><code>]</code></dt> 
<dd>Interpolate an environment variable; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\V</code><var>c</var> and <code>\V(</code><var>cc</var>.</dd> 
<dt><code>\v'</code><var>number</var><code>'</code></dt> 
<dd>Vertical motion; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\w'</code><var>string</var><code>'</code></dt> 
<dd>Interpolate the width of the <var>string</var>. The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) implementation assumes that after expansion of user-defined strings, the <var>string</var> only contains normal characters, no escape sequences, and that each character has a width of 24 basic units.</dd> 
<dt><code>\X'</code><var>string</var><code>'</code></dt> 
<dd>Output <var>string</var> as device control function; ignored in nroff mode and by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\x'</code><var>number</var><code>'</code></dt> 
<dd>Extra line space function; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\Y[</code><var>name</var><code>]</code></dt> 
<dd>Output a string as a device control function; ignored in nroff mode and by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). For short names, there are variants <code>\Y</code><var>c</var> and <code>\Y(</code><var>cc</var>.</dd> 
<dt><code>\Z'</code><var>string</var><code>'</code></dt> 
<dd>Print <var>string</var> with zero width and height; ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</dd> 
<dt><code>\z</code></dt> 
<dd>Output the next character without advancing the cursor position.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>The <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) implementation of the <code>roff</code> language is incomplete. Major unimplemented features include:</p>

<ul> <li>For security reasons, <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) never reads or writes external files except via <code>so</code> requests with safe relative paths.</li> <li>There is no automatic hyphenation, no adjustment to the right margin, and very limited support for centering; the output is always set flush-left.</li> <li>Support for setting tabulator and leader characters is missing, and support for manually changing indentation is limited.</li> <li>The ‘u’ scaling unit is the default terminal unit. In traditional troff systems, this unit changes depending on the output media.</li> <li>Width measurements are implemented in a crude way and often yield wrong results. Support for explicit movement requests and escapes is limited.</li> <li>There is no concept of output pages, no support for floats, graphics drawing, and picture inclusion; terminal output is always continuous.</li> <li>Requests regarding color, font families, font sizes, and glyph manipulation are ignored. Font support is very limited. Kerning is not implemented, and no ligatures are produced.</li> <li>The &quot;'&quot; macro control character does not suppress output line breaks.</li> <li>Diversions and environments are not implemented, and support for traps is very incomplete.</li> <li>Use of macros is not supported inside tbl(7) code.</li>
</ul>
<p>The special semantics of the <code>nS</code> number register is an idiosyncrasy of OpenBSD manuals and not supported by other <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) implementations.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), eqn(7), <a href="/docs/linux/man/7-man/">man</a>(7), <a href="/docs/linux/man/7-mandoc_char/">mandoc_char</a>(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), tbl(7)</p>
<p><cite>Joseph F. Ossanna and Brian W. Kernighan, Troff User's Manual, <i>AT&amp;T Bell Laboratories</i>, Computing Science Technical Report, 54, <a href="http://www.kohala.com/start/troff/cstr54.ps">http://www.kohala.com/start/troff/cstr54.ps</a>, Murray Hill, New Jersey, 1976 and 1992.</cite></p>
<p><cite>Joseph F. Ossanna, Brian W. Kernighan, and Gunnar Ritter, Heirloom Documentation Tools Nroff/Troff User's Manual, <a href="http://heirloom.sourceforge.net/doctools/troff.pdf">http://heirloom.sourceforge.net/doctools/troff.pdf</a>, September 17, 2007.</cite></p> <h2>HISTORY</h2>
<p>The RUNOFF typesetting system, whose input forms the basis for <code>roff</code>, was written in MAD and FAP for the CTSS operating system by Jerome E. Saltzer in 1964. Doug McIlroy rewrote it in BCPL in 1969, renaming it <code>roff</code>. Dennis M. Ritchie rewrote McIlroy's <code>roff</code> in PDP-11 assembly for Version 1 AT&amp;T UNIX, Joseph F. Ossanna improved roff and renamed it nroff for Version 2 AT&amp;T UNIX, then ported nroff to C as troff, which Brian W. Kernighan released with Version 7 AT&amp;T UNIX. In 1989, James Clark re-implemented troff in C++, naming it groff.</p> <h2>AUTHORS</h2>
<p>This <code>roff</code> reference was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; and Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
