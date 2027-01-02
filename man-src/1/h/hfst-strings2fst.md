---
title: "hfst-strings2fst(1)"
name: "hfst-strings2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-strings2fst/"
description: "hfst-strings2fst – =Compile string pairs and pair-strings into transducer(s)"
---

<p>hfst-strings2fst – =Compile string pairs and pair-strings into transducer(s)</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-strings2fst [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Compile string pairs and pair-strings into transducer(s)</p> <h3>Common options:</h3>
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
<dd>Read input strings from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>String and format options:</h3>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result in FMT format</dd> 
<dt><b>-j</b>, <b>--disjunct-strings</b></dt> 
<dd>Disjunct all strings instead of transforming each string into a separate transducer</dd> 
<dt><b>--norm</b></dt> 
<dd>Divide each weight by sum of all weights (with option <b>-j</b>)</dd> 
<dt><b>--log</b></dt> 
<dd>Take negative natural logarithm of each weight</dd> 
<dt><b>--log10</b></dt> 
<dd>Take negative 10-based logarithm of each weight</dd> 
<dt><b>-p</b>, <b>--pairstrings</b></dt> 
<dd>Input is in pairstring format</dd> 
<dt><b>-S</b>, <b>--has-spaces</b></dt> 
<dd>Input has spaces between symbols/symbol pairs</dd> 
<dt><b>-e</b>, <b>--epsilon</b>=<i>EPS</i></dt> 
<dd>Interpret string EPS as epsilon.</dd> 
<dt><b>-m</b>, <b>--multichar-symbols</b>=<i>FILE</i></dt> 
<dd>Strings that must be tokenized as one symbol.</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. FMT can be { foma, openfst-tropical, openfst-log, sfst, optimized-lookup-weighted, optimized-lookup-unweighted }. If EPS is not defined, the default representation of @0@ is used. Option <b>--norm</b> precedes option <b>--log</b>. The FILE of option <b>-m</b> lists all multichar-symbols, each symbol on its own line. Backslash '\' may be used to escape ':', tab and itself. For any other symbol x '\x' means x literally, i.e. is the same as 'x'. The weight of a string can be given after the string separated by a tabulator. The weight cannot be zero.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>echo &quot;cat:dog&quot; | hfst-strings2fst</dt> 
<dd>create cat:dog fst</dd> 
<dt>echo &quot;c:da:ot:g&quot; | hfst-strings2fst -p</dt> 
<dd>same as pairstring</dd> 
<dt>echo &quot;c:d a:o t:g&quot; | hfst-strings2fst -p -S</dt> 
<dd>same as pairstring with spaces</dd> 
<dt>echo &quot;c a t:d o g&quot; | hfst-strings2fst -S</dt> 
<dd>same with spaces</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-strings2fst home page: &lt;https://github.com/hfst/hfst/wiki/Strings2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
