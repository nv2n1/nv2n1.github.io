---
title: "css-beautify-js(1)"
name: "css-beautify-js"
section: "1"
letter: "c"
url: "/docs/linux/man/1-css-beautify-js/"
description: "css-beautify – beautify, unpack or deobfuscate CSS"
---

<p>css-beautify – beautify, unpack or deobfuscate CSS</p> <h2>DESCRIPTION</h2>
<p>css-beautify.js@1.15.4</p> <h3>CLI Options:</h3>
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
<dt><b>-b</b>, <b>--brace-style</b></dt> 
<dd>[collapse|expand] [&quot;collapse&quot;]</dd> 
<dt><b>-L</b>, <b>--selector-separator-newline</b></dt> 
<dd>Add a newline between multiple selectors.</dd> 
<dt><b>-N</b>, <b>--newline-between-rules</b></dt> 
<dd>Add a newline between CSS rules.</dd>
</dl>
