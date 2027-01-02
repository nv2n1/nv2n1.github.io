---
title: "flow-remove-types(1)"
name: "flow-remove-types"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flow-remove-types/"
description: "flow-remove-types – Turn your JavaScript with Flow"
---

<p>flow-remove-types – Turn your JavaScript with Flow</p> <h2>SYNOPSIS</h2>
<pre><code>flow-remove-types [options] [sources]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Prints the current version of flow-remove-types</dd> 
<dt><b>-i</b>, <b>--ignore</b></dt> 
<dd>Paths to ignore, Regular Expression</dd> 
<dt><b>-x</b>, <b>--extensions</b></dt> 
<dd>File extensions to transform</dd> 
<dt><b>-o</b>, <b>--out-file</b></dt> 
<dd>The file path to write transformed file to</dd> 
<dt><b>-d</b>, <b>--out-dir</b></dt> 
<dd>The directory path to write transformed files within</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Transform all files, not just those with a @flow comment</dd> 
<dt><b>-p</b>, <b>--pretty</b></dt> 
<dd>Remove flow types without replacing with spaces, producing prettier output but may require using source maps</dd> 
<dt><b>-m</b>, <b>--sourcemaps</b></dt> 
<dd>Also output source map files. Optionally pass &quot;inline&quot;</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Does not produce any output concerning successful progress.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Transform one file:</h3>
<dl> 
 
<dd>flow-remove-types --out-file output.js input.js</dd>
</dl> <h3>Transform many files:</h3>
<dl> 
 
<dd>flow-remove-types --out-dir out/ input1.js input2.js</dd>
</dl> <h3>Transform files in directory:</h3>
<dl> 
 
<dd>flow-remove-types --out-dir out/ indir/</dd>
</dl> <h3>Transform files with source maps:</h3>
<dl> 
 
<dd>flow-remove-types --out-dir out/ indir/ --sourcemaps</dd>
</dl> <h3>Transform files with inline source maps:</h3>
<dl> 
 
<dd>flow-remove-types --out-dir out/ indir/ --sourcemaps inline</dd>
</dl> <h3>Transform stdin:</h3>
<dl> 
 
<dd>cat input.js | flow-remove-types &gt; output.js</dd>
</dl>
