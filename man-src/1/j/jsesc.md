---
title: "jsesc(1)"
name: "jsesc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jsesc/"
description: "jsesc – escape strings for use in JavaScript string literals"
---

<p><code>jsesc</code> – escape strings for use in JavaScript string literals</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>jsesc</code></td> <td>[<code>-s</code> | <code>--single-quotes</code> <var>string</var>] <br/> [<code>-d</code> | <code>--double-quotes</code> <var>string</var>] <br/> [<code>-w</code> | <code>--wrap</code> <var>string</var>] <br/> [<code>-e</code> | <code>--escape-everything</code> <var>string</var>] <br/> [<code>-6</code> | <code>--es6</code> <var>string</var>] <br/> [<code>-l</code> | <code>--lowercase-hex</code> <var>string</var>] <br/> [<code>-j</code> | <code>--json</code> <var>string</var>] <br/> [<code>-p</code> | <code>--object</code> <var>string</var>] <br/> [<code>-p</code> | <code>--pretty</code> <var>string</var>] <br/> [<code>-v</code> | <code>--version</code>] <br/> [<code>-h</code> | <code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>jsesc</code> escapes strings for use in JavaScript string literals while generating the shortest possible valid ASCII-only output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --single-quotes</b></dt> 
<dd>Escape any occurrences of ' in the input string as \', so that the output can be used in a JavaScript string literal wrapped in single quotes.</dd> 
<dt><b>-d, --double-quotes</b></dt> 
<dd>Escape any occurrences of &quot; in the input string as \&quot;, so that the output can be used in a JavaScript string literal wrapped in double quotes.</dd> 
<dt><b>-w, --wrap</b></dt> 
<dd>Make sure the output is a valid JavaScript string literal wrapped in quotes. The type of quotes can be specified using the <var>-s</var> | <var>--single-quotes</var> or <var>-d</var> | <var>--double-quotes</var> settings.</dd> 
<dt><b>-6, --es6</b></dt> 
<dd>Escape any astral Unicode symbols using ECMAScript 6 Unicode code point escape sequences.</dd> 
<dt><b>-e, --escape-everything</b></dt> 
<dd>Escape all the symbols in the output, even printable ASCII symbols.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>Make sure the output is valid JSON. Hexadecimal character escape sequences and the \v or \0 escape sequences will not be used. Setting this flag enables the <var>-d</var> | <var>--double-quotes</var> and <var>-w</var> | <var>--wrap</var> settings.</dd> 
<dt><b>-o, --object</b></dt> 
<dd>Treat the input as a JavaScript object rather than a string. Accepted values are flat arrays containing only string values, and flat objects containing only string values.</dd> 
<dt><b>-p, --pretty</b></dt> 
<dd>Pretty-print the output for objects, using whitespace to make it more readable. Setting this flag enables the</dd> 
<dt><b>-l, --lowercase-hex</b></dt> 
<dd>Use lowercase for alphabetical hexadecimal digits in escape sequences. <var>-o</var> | <var>--object</var> setting.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print jsesc's version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help screen.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>jsesc</code> utility exits with one of the following values:</p>

<dl> 
<dt><code>0</code></dt> 
<dd><code>jsesc</code> successfully escaped the given string and printed the result.</dd> 
<dt><code>1</code></dt> 
<dd><code>jsesc</code> wasn't instructed to escape anything (for example, the <var>--help</var> flag was set); or, an error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>jsesc 'foo bar baz'</b></dt> 
<dd>Print an escaped version of the given string.</dd> 
<dt><b>echo 'foo bar baz' | jsesc</b></dt> 
<dd>Print an escaped version of the string that gets piped in.</dd>
</dl> <h2>BUGS</h2>
<p>jsesc's bug tracker is located at &lt;https://github.com/mathiasbynens/jsesc/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Mathias Bynens &lt;https://mathiasbynens.be/&gt;</p> <h2>WWW</h2>
<p>&lt;https://mths.be/jsesc&gt;</p>
