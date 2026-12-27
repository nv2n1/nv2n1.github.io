---
title: "acorn(1)"
name: "acorn"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acorn/"
description: "acorn – parse JavaScript file"
---

<p>acorn – parse JavaScript file</p> <h2>SYNOPSIS</h2>
<pre><code>acorn
[--ecma3 | --ecma5 | --ecma6 | --ecma7 | ... | --ecma2015 | --ecma2016] [--tokenize] [--locations] [--allow-hash-bang] [--compact] [--silent] [--module] [--help] [--] [infile]</code></pre><h2>DESCRIPTION</h2>
<p><b>acorn</b> is a utility to parse a JavaScript file from the command line. It accepts as arguments the input file. The utility spits out the syntax tree as JSON data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ecma3</b>, <b>--ecma5</b>, <b>--ecma6</b>, <b>--ecma7</b>, <b>...</b>, <b>--ecma2015</b>, <b>--ecma2016</b></dt> 
<dd>Sets the ECMAScript version to parse. Default is version 7.</dd> 
<dt><b>--tokenize</b></dt> 
<dd>Tokenizer mode of the parser.</dd> 
<dt><b>--locations</b></dt> 
<dd>Attaches a &quot;loc&quot; object to each node with &quot;start&quot; and &quot;end&quot; subobjects, each of which contains the one-based line and zero-based column numbers in {line, column} form.</dd> 
<dt><b>--allow-hash-bang</b></dt> 
<dd>If enabled, skip the leading hashbang line.</dd> 
<dt><b>--compact</b></dt> 
<dd>No whitespace is used in the AST output.</dd> 
<dt><b>--silent</b></dt> 
<dd>Do not output the AST, just return the exit status.</dd> 
<dt><b>--module</b></dt> 
<dd>Indicates the code shouldn't be parsed as a script but as a module. This influences global strict mode and 'import' and 'export' declarations.</dd> 
<dt><b>--help</b></dt> 
<dd>Print the usage information and quit.</dd>
</dl>
