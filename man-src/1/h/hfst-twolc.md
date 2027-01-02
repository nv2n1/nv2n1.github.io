---
title: "hfst-twolc(1)"
name: "hfst-twolc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-twolc/"
description: "hfst-twolc – ="
---

<p>hfst-twolc – =</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-twolc [OPTIONS...] INFILE</code></pre><h2>DESCRIPTION</h2>
<p>Usage: hfst-twolc [OPTIONS...] <b>-i</b> INFILE Usage: hfst-twolc [OPTIONS...] <b>--input</b>=<i>INFILE</i> Usage: cat INFILE | hfst-twolc [OPTIONS...] An input file has to be given either using the option <b>-i</b> or <b>--input</b>, as the last commandline argument or from STDIN.</p>
<p>Read a twolc grammar, compile it and store it. If INFILE is missing, the grammar is read from STDIN. If there is no output file given using <b>-o</b> or <b>--output</b>, the compiled grammar is written to STDOUT.</p> <h3>Common options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>Print usage</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbosely while processing</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Alias of <b>--quiet</b></dd>
</dl> <h3>Input/Output options:</h3>
<dl> 
<dt><b>-i</b>, <b>--input</b>=<i>INFILE</i></dt> 
<dd>Read input transducer from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>TwolC grammar options:</h3>
<dl> 
<dt><b>-R</b>, <b>--resolve</b></dt> 
<dd>Resolve left-arrow conflicts.</dd>
</dl>
<p><b>-D</b>, <b>--dont-resolve-right</b> Don't resolve right-arrow conflicts.</p>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Store result in format FORMAT.</dd>
</dl>
<p>Format may be one of openfst-log, openfst-tropical, foma or sfst.</p>
<p>By default format is openfst-tropical. By default right arrow conflicts are resolved and left arrow conflicts are not resolved.</p>
<p>hfst-twolc 0 (hfst 3.14.0) Copyright © 2010 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
