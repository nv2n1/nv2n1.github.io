---
title: "hfst-concatenate(1)"
name: "hfst-concatenate"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-concatenate/"
description: "hfst-concatenate – =Concatenate two transducers"
---

<p>hfst-concatenate – =Concatenate two transducers</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-concatenate [OPTIONS...] [INFILE1 [INFILE2]]</code></pre><h2>DESCRIPTION</h2>
<p>Concatenate two transducers</p> <h3>Common options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbosely while processing</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only print fatal erros and requested output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Alias of <b>--quiet</b></dd>
</dl> <h3>Input/Output options:</h3>
<dl> 
<dt><b>-1</b>, <b>--input1</b>=<i>INFILE1</i></dt> 
<dd>Read first input transducer from INFILE1</dd> 
<dt><b>-2</b>, <b>--input2</b>=<i>INFILE2</i></dt> 
<dd>Read second input transducer from INFILE2</dd> 
<dt><b>-C</b>, <b>--do-not-convert</b></dt> 
<dd>Do not allow transducers to be converted into the same type</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write results to OUTFILE</dd>
</dl> <h3>Harmonization:</h3>
<p><b>-H</b>, <b>--do-not-harmonize</b> Do not harmonize symbols.</p>
<dl> 
<dt><b>-F</b>, <b>--harmonize-flags</b></dt> 
<dd>Harmonize flag diacritics.</dd>
</dl>
<p>If OUTFILE, or either INFILE1 or INFILE2 is missing or -, standard streams will be used. INFILE1, INFILE2, or both, must be specified. Format of result depends on format of INFILE1 and INFILE2; both should have the same format.</p>
<p>The operation is applied pairwise for INFILE1 and INFILE2 that must have the same number of transducers. If INFILE2 has only one transducer, the operation is applied for each transducer in INFILE1 keeping the second transducer constant.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>hfst-concatenate -o catdog.hfst cat.hfst dog.hfst</dd>
</dl>
<p>concatenates cat.hfst with dog.hfst and writes results to catdog.hfst</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-concatenate home page: &lt;https://github.com/hfst/hfst/wiki/HfstConcatenate&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
