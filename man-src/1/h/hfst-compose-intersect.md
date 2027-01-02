---
title: "hfst-compose-intersect(1)"
name: "hfst-compose-intersect"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-compose-intersect/"
description: "hfst-compose-intersect – =Compose a lexicon with one or more rule transducers."
---

<p>hfst-compose-intersect – =Compose a lexicon with one or more rule transducers.</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-compose-intersect [OPTIONS...] [INFILE1 [INFILE2]]</code></pre><h2>DESCRIPTION</h2>
<p>Compose a lexicon with one or more rule transducers.</p> <h3>Common options:</h3>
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
</dl> <h3>Composition options:</h3>
<dl> 
<dt><b>-I</b>, <b>--invert</b></dt> 
<dd>Compose the intersection of the rules with the lexicon instead of composing the lexicon with the intersection of the rules.</dd> 
<dt><b>-f</b>, <b>--fast</b></dt> 
<dd>Faster compose instersect using more memory.</dd> 
<dt><b>-e</b>, <b>--encode-weights</b></dt> 
<dd>Encode weights when minimizing (default is false).</dd> 
<dt><b>-a</b>, <b>--harmonize</b></dt> 
<dd>Harmonize symbols.</dd>
</dl>
<p>If OUTFILE, or either INFILE1 or INFILE2 is missing or -, standard streams will be used. INFILE1, INFILE2, or both, must be specified The format of INFILE1 and INFILE2 must be the same; the result will have the same format as these. INFILE1 (the lexicon) must contain exactly one transducer. INFILE2 (rule file) may contain several transducers.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>hfst-compose-intersect -o analyzer.hfst lexicon.hfst rules.hfst</dd>
</dl>
<p>compose rules with lexicon</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-compose-intersect home page: &lt;https://github.com/hfst/hfst/wiki/HfstComposeIntersect&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
