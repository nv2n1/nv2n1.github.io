---
title: "html-beautify-js(1)"
name: "html-beautify-js"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html-beautify-js/"
description: "html-beautify – beautify, unpack or deobfuscate HTML"
---

<p>html-beautify – beautify, unpack or deobfuscate HTML</p> <h2>DESCRIPTION</h2>
<p>html-beautify.js@1.15.4</p> <h3>CLI Options:</h3>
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
<dd>[collapse|expand|end-expand] [&quot;collapse&quot;]</dd> 
<dt><b>-I</b>, <b>--indent-inner-html</b></dt> 
<dd>Indent body and head sections. Default is false.</dd> 
<dt><b>-H</b>, <b>--indent-handlebars</b></dt> 
<dd>Indent handlebars. Default is false.</dd> 
<dt><b>-S</b>, <b>--indent-scripts</b></dt> 
<dd>[keep|separate|normal] [&quot;normal&quot;]</dd> 
<dt><b>-w</b>, <b>--wrap-line-length</b></dt> 
<dd>Wrap lines that exceed N characters [0]</dd> 
<dt><b>-A</b>, <b>--wrap-attributes</b></dt> 
<dd>Wrap html tag attributes to new lines [auto|force|force-aligned|force-expand-multiline|aligned-multiple|preserve|preserve-aligned] [&quot;auto&quot;]</dd> 
<dt><b>-M</b>, <b>--wrap-attributes-min-attrs</b></dt> 
<dd>Minimum number of html tag attributes for force wrap attribute options [2]</dd>
</dl>
<p><b>-i</b>, <b>--wrap-attributes-indent-size</b> Indent wrapped tags to after N characters [indent-level]</p>
<dl> 
<dt><b>-p</b>, <b>--preserve-newlines</b></dt> 
<dd>Preserve line-breaks (<b>--no-preserve-newlines</b> disables)</dd> 
<dt><b>-m</b>, <b>--max-preserve-newlines</b></dt> 
<dd>Number of line-breaks to be preserved in one chunk [10]</dd> 
<dt><b>-U</b>, <b>--unformatted</b></dt> 
<dd>List of tags (defaults to inline) that should not be reformatted</dd> 
<dt><b>-T</b>, <b>--content_unformatted</b></dt> 
<dd>List of tags (defaults to pre) whose content should not be reformatted</dd> 
<dt><b>-E</b>, <b>--extra_liners</b></dt> 
<dd>List of tags (defaults to [head,body,/html] that should have an extra newline</dd> 
<dt><b>--unformatted_content_delimiter</b></dt> 
<dd>Keep text content together between this string [&quot;&quot;]</dd>
</dl>
