---
title: "scss(1)"
name: "scss"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scss/"
description: "Ruby – Scss compiles CSS from SCSS (Sassy CSS) files"
---

<p>Ruby – Scss compiles CSS from SCSS (Sassy CSS) files</p> <h2>SYNOPSIS</h2>
<pre><code>scss [options] [INPUT] [OUTPUT]</code></pre><h2>DESCRIPTION</h2> <h3>Description:</h3>
<dl> 
 
<dd>Converts SCSS or Sass files to CSS.</dd>
</dl> <h3>Common Options:</h3>
<dl> 
<dt><b>-I</b>, <b>--load-path</b> PATH</dt> 
<dd>Specify a Sass import path.</dd> 
<dt><b>-r</b>, <b>--require</b> LIB</dt> 
<dd>Require a Ruby library before running Sass.</dd> 
<dt><b>--compass</b></dt> 
<dd>Make Compass imports available and load project configuration.</dd> 
<dt><b>-t</b>, <b>--style</b> NAME</dt> 
<dd>Output style. Can be nested (default), compact, compressed, or expanded.</dd> 
<dt>-?, <b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the Sass version.</dd>
</dl> <h3>Watching and Updating:</h3>
<dl> 
<dt><b>--watch</b></dt> 
<dd>Watch files or directories for changes. The location of the generated CSS can be set using a colon:</dd> 
<dt>scss <b>--watch</b> input.scss:output.css</dt> 
<dd>scss <b>--watch</b> input-dir:output-dir</dd> 
<dt><b>--poll</b></dt> 
<dd>Check for file changes manually, rather than relying on the OS. Only meaningful for <b>--watch</b>.</dd> 
<dt><b>--update</b></dt> 
<dd>Compile files or directories to CSS. Locations are set like <b>--watch</b>.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Recompile every Sass file, even if the CSS file is newer. Only meaningful for <b>--update</b>.</dd> 
<dt><b>--stop-on-error</b></dt> 
<dd>If a file fails to compile, exit immediately. Only meaningful for <b>--watch</b> and <b>--update</b>.</dd>
</dl> <h3>Input and Output:</h3>
<dl> 
<dt><b>--sass</b></dt> 
<dd>Use the indented Sass syntax.</dd> 
<dt><b>--sourcemap</b>=<i>TYPE</i></dt> 
<dd>How to link generated output to the source files. auto (default): relative paths where possible, file URIs elsewhere file: always absolute file URIs inline: include the source text in the sourcemap none: no sourcemaps</dd> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Read input from standard input instead of an input file. This is the default if no input file is specified.</dd> 
<dt><b>-E</b>, <b>--default-encoding</b> ENCODING</dt> 
<dd>Specify the default encoding for input files.</dd> 
<dt><b>--unix-newlines</b></dt> 
<dd>Use Unix-style newlines in written files. Always true on Unix.</dd> 
<dt><b>-g</b>, <b>--debug-info</b></dt> 
<dd>Emit output that can be used by the FireSass Firebug plugin.</dd> 
<dt><b>-l</b>, <b>--line-numbers</b></dt> 
<dd>Emit comments in the generated CSS indicating the corresponding source line.</dd>
</dl>
<p><b>--line-comments</b></p> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Run an interactive SassScript shell.</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Just check syntax, don't evaluate.</dd> 
<dt><b>--precision</b> NUMBER_OF_DIGITS How many digits of precision to use when outputting decimal numbers.</dt> 
<dd>Defaults to 10.</dd> 
<dt><b>--cache-location</b> PATH</dt> 
<dd>The path to save parsed Sass files. Defaults to .sass-cache.</dd> 
<dt><b>-C</b>, <b>--no-cache</b></dt> 
<dd>Don't cache parsed Sass files.</dd> 
<dt><b>--trace</b></dt> 
<dd>Show a full Ruby stack trace on error.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Silence warnings and status messages during compilation.</dd>
</dl>
