---
title: "hfst-fst2strings(1)"
name: "hfst-fst2strings"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-fst2strings/"
description: "hfst-fst2strings – =Display the strings recognized by a transducer"
---

<p>hfst-fst2strings – =Display the strings recognized by a transducer</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-fst2strings [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Display the strings recognized by a transducer</p> <h3>Common options:</h3>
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
</dl> <h3>Fst2strings options:</h3>
<dl> 
<dt><b>-n</b>, <b>--max-strings</b>=<i>NSTR</i></dt> 
<dd>print at most NSTR strings</dd> 
<dt><b>-N</b>, <b>--nbest</b>=<i>NBEST</i></dt> 
<dd>print at most NBEST best strings</dd> 
<dt><b>-r</b>, <b>--random</b>=<i>NRAND</i></dt> 
<dd>print at most NRAND random strings</dd> 
<dt><b>-c</b>, <b>--cycles</b>=<i>NCYC</i></dt> 
<dd>follow cycles at most NCYC times</dd> 
<dt><b>-w</b>, <b>--print-weights</b></dt> 
<dd>display the weight for each string</dd> 
<dt><b>-S</b>, <b>--print-separator</b></dt> 
<dd>print separator &quot;--&quot; after each transducer</dd> 
<dt><b>-e</b>, <b>--epsilon-format</b>=<i>EPS</i></dt> 
<dd>print epsilon as EPS</dd> 
<dt><b>-X</b>, <b>--xfst</b>=<i>VARIABLE</i></dt> 
<dd>toggle xfst compatibility option VARIABLE</dd>
</dl> <h3>Ignore paths if:</h3>
<dl> 
<dt><b>-b</b>, <b>--beam</b>=<i>B</i></dt> 
<dd>output string weight not within B from the weight of the best output string</dd> 
<dt><b>-l</b>, <b>--max-in-length</b>=<i>MIL</i></dt> 
<dd>input string longer than MIL</dd> 
<dt><b>-L</b>, <b>--max-out-length</b>=<i>MOL</i></dt> 
<dd>output string longer than MOL</dd> 
<dt><b>-p</b>, <b>--in-prefix</b>=<i>OPREFIX</i></dt> 
<dd>input string not beginning with IPREFIX</dd> 
<dt><b>-P</b>, <b>--out-prefix</b>=<i>OPREFIX</i></dt> 
<dd>output string not beginning with OPREFIX</dd> 
<dt><b>-u</b>, <b>--in-exclude</b>=<i>IXSTR</i></dt> 
<dd>input string containing IXSTR</dd> 
<dt><b>-U</b>, <b>--out-exclude</b>=<i>OXST</i></dt> 
<dd>output string containing OXSTR</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE If all NSTR, NBEST and NCYC are omitted, all possible paths are printed: NSTR, NBEST and NCYC default to infinity. NBEST overrides NSTR and NCYC NRAND overrides NBEST, NSTR and NCYC B must be a non-negative float If EPS is not given, default is empty string. Numeric options are parsed with <a href="/docs/linux/man/3-strtod/">strtod</a>(3). Xfst variables supported are { obey-flags, print-flags, print-pairs, print-space, quote-special }.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hfst-fst2strings lexical.hfst</dt> 
<dd>generates all forms of lexical.hfst</dd>
</dl> <h3>Known bugs:</h3>
<dl> 
 
<dd>Does not work correctly for hfst optimized lookup format.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-fst2strings home page: &lt;https://github.com/hfst/hfst/wiki/HfstFst2Strings&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
