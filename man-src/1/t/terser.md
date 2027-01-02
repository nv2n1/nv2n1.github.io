---
title: "terser(1)"
name: "terser"
section: "1"
letter: "t"
url: "/docs/linux/man/1-terser/"
description: "terser – JavaScript parser and mangler/compressor and beautifier toolkit"
---

<p>terser – JavaScript parser and mangler/compressor and beautifier toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>terser [options] [files...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output the version number</dd> 
<dt><b>-p</b>, <b>--parse</b> &lt;options&gt;</dt> 
<dd>Specify parser options.</dd> 
<dt><b>-c</b>, <b>--compress</b> [options]</dt> 
<dd>Enable compressor/specify compressor options.</dd> 
<dt><b>-m</b>, <b>--mangle</b> [options]</dt> 
<dd>Mangle names/specify mangler options.</dd> 
<dt><b>--mangle-props</b> [options]</dt> 
<dd>Mangle properties/specify mangler options.</dd> 
<dt><b>-f</b>, <b>--format</b> [options]</dt> 
<dd>Format options.</dd> 
<dt><b>-b</b>, <b>--beautify</b> [options]</dt> 
<dd>Alias for <b>--format</b>.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;file&gt;</dt> 
<dd>Output file (default STDOUT).</dd> 
<dt><b>--comments</b> [filter]</dt> 
<dd>Preserve copyright comments in the output.</dd> 
<dt><b>--config-file</b> &lt;file&gt;</dt> 
<dd>Read minify() options from JSON file.</dd> 
<dt><b>-d</b>, <b>--define</b> &lt;expr&gt;[=value]</dt> 
<dd>Global definitions.</dd> 
<dt><b>--ecma</b> &lt;version&gt;</dt> 
<dd>Specify ECMAScript release: 5, 2015, 2016 or 2017...</dd> 
<dt><b>-e</b>, <b>--enclose</b> [arg[,...][:value[,...]]]</dt> 
<dd>Embed output in a big function with configurable arguments and values.</dd> 
<dt><b>--ie8</b></dt> 
<dd>Support non-standard Internet Explorer 8.</dd> 
<dt><b>--keep-classnames</b></dt> 
<dd>Do not mangle/drop class names.</dd> 
<dt><b>--keep-fnames</b></dt> 
<dd>Do not mangle/drop function names. Useful for code relying on Function.prototype.name.</dd> 
<dt><b>--module</b></dt> 
<dd>Input is an ES6 module</dd> 
<dt><b>--name-cache</b> &lt;file&gt;</dt> 
<dd>File to hold mangled name mappings.</dd> 
<dt><b>--rename</b></dt> 
<dd>Force symbol expansion.</dd> 
<dt><b>--no-rename</b></dt> 
<dd>Disable symbol expansion.</dd> 
<dt><b>--safari10</b></dt> 
<dd>Support non-standard Safari 10.</dd> 
<dt><b>--source-map</b> [options]</dt> 
<dd>Enable source map/specify source map options.</dd> 
<dt><b>--timings</b></dt> 
<dd>Display operations run time on STDERR.</dd> 
<dt><b>--toplevel</b></dt> 
<dd>Compress and/or mangle variables in toplevel scope.</dd> 
<dt><b>--wrap</b> &lt;name&gt;</dt> 
<dd>Embed everything as a function with ???exports??? corresponding to ???name??? globally.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help for command</dd>
</dl>
