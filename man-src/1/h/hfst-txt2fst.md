---
title: "hfst-txt2fst(1)"
name: "hfst-txt2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-txt2fst/"
description: "hfst-txt2fst – =Convert AT&T or prolog format into a binary transducer"
---

<p>hfst-txt2fst – =Convert AT&amp;T or prolog format into a binary transducer</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-txt2fst [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Convert AT&amp;T or prolog format into a binary transducer</p> <h3>Common options:</h3>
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
<dt><b>-i</b>, <b>--input</b>=<i>INFILE</i></dt> 
<dd>Read input transducer from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>Text and format options:</h3>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result using FMT as backend format</dd> 
<dt><b>-e</b>, <b>--epsilon</b>=<i>EPS</i></dt> 
<dd>Interpret string EPS as epsilon in att format</dd> 
<dt><b>-p</b>, <b>--prolog</b></dt> 
<dd>Read prolog format instead of att</dd> 
<dt><b>-j</b>, <b>--disjunct</b></dt> 
<dd>Disjunct multiple transducers in input</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-C</b>, <b>--check-negative-epsilon-cycles</b></dt> 
<dd>Issue a warning if there are epsilon cycles with a negative weight in the transducer</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. If FMT is not given, OpenFst's tropical format will be used. The possible values for FMT are { foma, openfst-tropical, openfst-log, sfst, optimized-lookup-weighted, optimized-lookup-unweighted }. If EPS is not given, @0@ will be used.</p>
<p>Space in transition symbols must be escaped as '@_SPACE_@' when using att format.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-txt2fst home page: &lt;https://github.com/hfst/hfst/wiki/HfstTxt2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
