---
title: "js-beautify-js(1)"
name: "js-beautify-js"
section: "1"
letter: "j"
url: "/docs/linux/man/1-js-beautify-js/"
description: "js-beautify – beautify, unpack or deobfuscate JavaScript"
---

<p>js-beautify – beautify, unpack or deobfuscate JavaScript</p> <h2>DESCRIPTION</h2>
<p>js-beautify.js@1.15.4</p> <h3>CLI Options:</h3>
<dl> 
<dt><b>-f</b>, <b>--file</b></dt> 
<dd>Input file(s) (Pass '-' for stdin)</dd> 
<dt><b>-r</b>, <b>--replace</b></dt> 
<dd>Write output in-place, replacing input</dd> 
<dt><b>-o</b>, <b>--outfile</b></dt> 
<dd>Write output to file (default stdout)</dd> 
<dt><b>--config</b></dt> 
<dd>Path to config file</dd> 
<dt><b>--type</b></dt> 
<dd>[js|css|html] [&quot;js&quot;]</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress logging to stdout</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version</dd>
</dl> <h3>Beautifier Options:</h3>
<dl> 
<dt><b>-s</b>, <b>--indent-size</b></dt> 
<dd>Indentation size [4]</dd> 
<dt><b>-c</b>, <b>--indent-char</b></dt> 
<dd>Indentation character [&quot; &quot;]</dd> 
<dt><b>-t</b>, <b>--indent-with-tabs</b></dt> 
<dd>Indent with tabs, overrides <b>-s</b> and <b>-c</b></dd> 
<dt><b>-e</b>, <b>--eol</b></dt> 
<dd>Character(s) to use as line terminators. [first newline in file, otherwise &quot;\n]</dd> 
<dt><b>-n</b>, <b>--end-with-newline</b></dt> 
<dd>End output with newline</dd> 
<dt><b>--indent-empty-lines</b></dt> 
<dd>Keep indentation on empty lines</dd> 
<dt><b>--templating</b></dt> 
<dd>List of templating languages (auto,none,angular,django,erb,handlebars,php,smarty) [&quot;auto&quot;, auto = none in JavaScript, auto = all except angular in html (and inline javascript/css)]</dd> 
<dt><b>--editorconfig</b></dt> 
<dd>Use EditorConfig to set up the options</dd> 
<dt><b>-l</b>, <b>--indent-level</b></dt> 
<dd>Initial indentation level [0]</dd> 
<dt><b>-p</b>, <b>--preserve-newlines</b></dt> 
<dd>Preserve line-breaks (<b>--no-preserve-newlines</b> disables)</dd> 
<dt><b>-m</b>, <b>--max-preserve-newlines</b></dt> 
<dd>Number of line-breaks to be preserved in one chunk [10]</dd> 
<dt><b>-P</b>, <b>--space-in-paren</b></dt> 
<dd>Add padding spaces within paren, ie. f( a, b )</dd> 
<dt><b>-E</b>, <b>--space-in-empty-paren</b></dt> 
<dd>Add a single space inside empty paren, ie. f( )</dd> 
<dt><b>-j</b>, <b>--jslint-happy</b></dt> 
<dd>Enable jslint-stricter mode</dd> 
<dt><b>-a</b>, <b>--space-after-anon-function</b></dt> 
<dd>Add a space before an anonymous function's parens, ie. function ()</dd> 
<dt><b>--space_after_named_function</b></dt> 
<dd>Add a space before a named function's parens, ie. function example ()</dd> 
<dt><b>-b</b>, <b>--brace-style</b></dt> 
<dd>[collapse|expand|end-expand|none][,preserve-inline] [collapse,preserve-inline]</dd> 
<dt><b>-u</b>, <b>--unindent-chained-methods</b></dt> 
<dd>Don't indent chained method calls</dd> 
<dt><b>-B</b>, <b>--break-chained-methods</b></dt> 
<dd>Break chained method calls across subsequent lines</dd> 
<dt><b>-k</b>, <b>--keep-array-indentation</b></dt> 
<dd>Preserve array indentation</dd> 
<dt><b>-x</b>, <b>--unescape-strings</b></dt> 
<dd>Decode printable characters encoded in xNN notation</dd> 
<dt><b>-w</b>, <b>--wrap-line-length</b></dt> 
<dd>Wrap lines that exceed N characters [0]</dd> 
<dt><b>-X</b>, <b>--e4x</b></dt> 
<dd>Pass E4X xml literals through untouched</dd> 
<dt><b>--good-stuff</b></dt> 
<dd>Warm the cockles of Crockford's heart</dd> 
<dt><b>-C</b>, <b>--comma-first</b></dt> 
<dd>Put commas at the beginning of new line instead of end</dd> 
<dt><b>-O</b>, <b>--operator-position</b></dt> 
<dd>Set operator position (before-newline|after-newline|preserve-newline) [before-newline]</dd>
</dl>
