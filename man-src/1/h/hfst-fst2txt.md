---
title: "hfst-fst2txt(1)"
name: "hfst-fst2txt"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-fst2txt/"
description: "hfst-fst2txt – =Print transducer in AT&T, dot, prolog or pckimmo format"
---

<p>hfst-fst2txt – =Print transducer in AT&amp;T, dot, prolog or pckimmo format</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-fst2txt [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Print transducer in AT&amp;T, dot, prolog or pckimmo format</p> <h3>Common options:</h3>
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
</dl> <h3>Text format options:</h3>
<dl> 
<dt><b>-w</b>, <b>--print-weights</b></dt> 
<dd>If weights are printed in all cases</dd> 
<dt><b>-D</b>, <b>--do-not-print-weights</b></dt> 
<dd>If weights are not printed in any case</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>TFMT</i></dt> 
<dd>Print output in TFMT format [default=att]</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Unless explicitly requested with option <b>-w</b> or <b>-D</b>, weights are printed if and only if the transducer is in weighted format. TFMT is one of {att, dot, prolog, pckimmo}.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-fst2txt home page: &lt;https://github.com/hfst/hfst/wiki/HfstFst2Txt&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
