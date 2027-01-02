---
title: "sass-convert(1)"
name: "sass-convert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sass-convert/"
description: "Sass – sass-convert converts files between CSS"
---

<p>Sass – sass-convert converts files between CSS</p> <h2>SYNOPSIS</h2>
<pre><code>sass-convert [options] [INPUT] [OUTPUT]</code></pre><h2>DESCRIPTION</h2> <h3>Description:</h3>
<dl> 
 
<dd>Converts between CSS, indented syntax, and SCSS files. For example, this can convert from the indented syntax to SCSS, or from CSS to SCSS (adding appropriate nesting).</dd>
</dl> <h3>Common Options:</h3>
<dl> 
<dt><b>-F</b>, <b>--from</b> FORMAT</dt> 
<dd>The format to convert from. Can be css, scss, sass. By default, this is inferred from the input filename. If there is none, defaults to css.</dd> 
<dt><b>-T</b>, <b>--to</b> FORMAT</dt> 
<dd>The format to convert to. Can be scss or sass. By default, this is inferred from the output filename. If there is none, defaults to sass.</dd> 
<dt><b>-i</b>, <b>--in-place</b></dt> 
<dd>Convert a file to its own syntax. This can be used to update some deprecated syntax.</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>Convert all the files in a directory. Requires <b>--from</b> and <b>--to</b>.</dd> 
<dt>-?, <b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the Sass version.</dd>
</dl> <h3>Style:</h3>
<dl> 
<dt><b>--dasherize</b></dt> 
<dd>Convert underscores to dashes.</dd> 
<dt><b>--indent</b> NUM</dt> 
<dd>How many spaces to use for each level of indentation. Defaults to 2. &quot;t&quot; means use hard tabs.</dd> 
<dt><b>--old</b></dt> 
<dd>Output the old-style &quot;:prop val&quot; property syntax. Only meaningful when generating Sass.</dd>
</dl> <h3>Input and Output:</h3>
<dl> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Read input from standard input instead of an input file. This is the default if no input file is specified. Requires <b>--from</b>.</dd> 
<dt><b>-E</b>, <b>--default-encoding</b> ENCODING</dt> 
<dd>Specify the default encoding for input files.</dd> 
<dt><b>--unix-newlines</b></dt> 
<dd>Use Unix-style newlines in written files. Always true on Unix.</dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>--cache-location</b> PATH</dt> 
<dd>The path to save parsed Sass files. Defaults to .sass-cache.</dd> 
<dt><b>-C</b>, <b>--no-cache</b></dt> 
<dd>Don't cache to sassc files.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Silence warnings and status messages during conversion.</dd> 
<dt><b>--trace</b></dt> 
<dd>Show a full Ruby stack trace on error</dd>
</dl>
