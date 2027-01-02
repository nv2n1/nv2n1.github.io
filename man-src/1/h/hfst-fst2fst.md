---
title: "hfst-fst2fst(1)"
name: "hfst-fst2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-fst2fst/"
description: "hfst-fst2fst – =Convert transducers between binary formats"
---

<p>hfst-fst2fst – =Convert transducers between binary formats</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-fst2fst [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Convert transducers between binary formats</p> <h3>Common options:</h3>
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
</dl> <h3>Conversion options:</h3>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result in FMT format</dd> 
<dt><b>-b</b>, <b>--use-backend-format</b></dt> 
<dd>Write result in implementation format, without any HFST wrappers</dd> 
<dt><b>-S</b>, <b>--sfst</b></dt> 
<dd>Write output in (HFST's) SFST implementation</dd> 
<dt><b>-F</b>, <b>--foma</b></dt> 
<dd>Write output in (HFST's) foma implementation</dd> 
<dt><b>-x</b>, <b>--xfsm</b></dt> 
<dd>Write output in native xfsm format</dd> 
<dt><b>-t</b>, <b>--openfst-tropical</b></dt> 
<dd>Write output in (HFST's) tropical weight (OpenFST) implementation</dd> 
<dt><b>-l</b>, <b>--openfst-log</b></dt> 
<dd>Write output in (HFST's) log weight (OpenFST) implementation</dd>
</dl>
<p><b>-O</b>, <b>--optimized-lookup-unweighted</b> Write output in the HFST optimized-lookup implementation</p>
<dl> 
<dt><b>-w</b>, <b>--optimized-lookup-weighted</b></dt> 
<dd>Write output in optimized-lookup (weighted) implementation</dd> 
<dt><b>-Q</b> <b>--quick</b></dt> 
<dd>When converting to optimized-lookup, don't try hard to compress</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE FMT must be name of a format usable by libhfst, i.e. one of the following: { foma, openfst-tropical, openfst-log, sfst, xfsm</p>
<dl> 
 
<dd>optimized-lookup-weighted, optimized-lookup-unweighted }.</dd>
</dl>
<p>Note that xfsm format is always written in native format without HFST wrappers.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-fst2fst home page: &lt;https://github.com/hfst/hfst/wiki/HfstFst2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
