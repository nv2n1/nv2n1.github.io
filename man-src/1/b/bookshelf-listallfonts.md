---
title: "bookshelf-listallfonts(1)"
name: "bookshelf-listallfonts"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bookshelf-listallfonts/"
description: "bookshelf-listallfonts – list all fonts known to LuaTeX with \"interesting\" features"
---

<p>bookshelf-listallfonts – list all fonts known to LuaTeX with &quot;interesting&quot; features</p> <h2>SYNOPSIS</h2>
<p>bookshelf-listallfonts [-d] [-f FEATURES_FILE] [-x EXCLUDED_PATTERNS_FILE]</p><p>bookshelf-listallfonts -h</p><p>bookshelf-listallfonts -v</p><p>bookshelf-listallfonts -m</p><h2>DESCRIPTION</h2>
<p>List all fonts known to LuaTeX adding &quot;interesting&quot; features to the listing.</p>
<p>The script queries luaotfload databases and outputs the list of fonts and features as a tab-separated stream with two field: font name+feature name, and LuaTeX loading command. This form is suitable for <b>mkfontsel.pl</b>(1) command from the <i>bookshelf</i> package.</p>
<p>We always include default features, &quot;+clig;+liga;+tlig&quot;.</p>
<p>It is recommended to issue</p>

<pre>    luaotfload-tool --update --force
</pre>
<p>before running the script.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Print debug information on the standard output.</dd> 
<dt><b>-f</b> <i>FEATURES_FILE</i></dt> 
<dd>Use patterns in the <i>FEATURES</i> file instead of the default ones.</dd> 
<dt><b>-x</b> <i>EXCLUDED_PATTERNS_FILE</i></dt> 
<dd>Exclude patterns (font paths and features or combinations) listed in <i>EXCLUDED_PATTERNS_FILE</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information</dd> 
<dt><b>-m</b></dt> 
<dd>Print manual page</dd>
</dl> <h2>AUTHOR</h2>
<p>Boris Veytsman, 2024</p> <h2>LICENSE</h2>
<p>LPPL 1.3c</p>
