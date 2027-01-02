---
title: "cueconvert(1)"
name: "cueconvert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cueconvert/"
description: "cueconvert – convert files between CUE and TOC formats"
---

<p>cueconvert – convert files between CUE and TOC formats</p> <h2>SYNOPSIS</h2>
<pre><code>cueconvert [ -i format | --input-format=format ] [ -o format | --output-format=format ] [ infile [ outfile ] ]
cueconvert -h | --help
cueconvert -V | --version</code></pre><h2>DESCRIPTION</h2>
<p><b>cueconvert</b> coverts files between the CUE and TOC formats, each of which are commonly used by compact disc ripping software to denote track breakpoints and other data.</p>
<p>The operands are optional; if <i>infile</i> is not specified, <b>cueconvert</b> reads from standard input, and if <i>outfile</i> is not specified, it writes to standard output.</p>
<p>If no filenames are specified, standard input is used, and an input format option <i>must</i> be specified. The complementary format is used for output.</p>
<p>If filenames are provided, but format options are not specified, the input and output formats will be guessed based on each filename's suffix (e.g., <i>.cue</i> or <i>.toc</i>). This heuristic is case-insensitive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>displays a usage message and exits.</dd> 
<dt><b>-i</b> <i>format</i>, <b>--input-format=<i>format</i></b></dt> 
<dd>sets the expected format of the input file to <i>format</i>.</dd> 
<dt><b>-o</b> <i>format</i>, <b>--output-format=<i>format</i></b></dt> 
<dd>sets the format of the generated output file to <i>format</i>.</dd> 
<dt><b>-V , --version</b></dt> 
<dd>displays version information and exits.</dd>
</dl>
<p>The option argument <i>format</i> must be either <b>cue</b> or <b>toc</b>.</p> <h2>EXIT STATUS</h2>
<p><b>cueconvert</b> exits with status zero if it successfully coverts the input file, and nonzero if there were problems.</p> <h2>AUTHOR</h2>
<p>Cuetools was written by Svend Sorensen. Branden Robinson contributed fixes and enhancements to the utilities and documentation.</p> <h2>SEE ALSO</h2>
<p><b>cuebreakpoints(1),</b> <b>cueprint(1)</b></p>
