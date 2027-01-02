---
title: "hfst-regexp2fst(1)"
name: "hfst-regexp2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-regexp2fst/"
description: "hfst-regexp2fst – =Compile (weighted) regular expressions into transducer(s)"
---

<p>hfst-regexp2fst – =Compile (weighted) regular expressions into transducer(s)</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-regexp2fst [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Compile (weighted) regular expressions into transducer(s) Common options:</p>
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
</dl> <h3>String and format options:</h3>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result in FMT format</dd> 
<dt><b>-j</b>, <b>--disjunct</b></dt> 
<dd>Disjunct all regexps instead of transforming each regexp into a separate transducer</dd> 
<dt><b>-l</b>, <b>--line</b></dt> 
<dd>Input is line separated (default)</dd> 
<dt><b>-S</b>, <b>--semicolon</b></dt> 
<dd>Input is semicolon separated</dd> 
<dt><b>-e</b>, <b>--epsilon</b>=<i>EPS</i></dt> 
<dd>Map EPS as zero, i.e. epsilon.</dd> 
<dt><b>-x</b>, <b>--xerox-composition</b>=<i>VALUE</i> Whether flag diacritics are treated as ordinary</dt> 
<dd>symbols in composition (default is false).</dd> 
<dt><b>-X</b>, <b>--xfst</b>=<i>VARIABLE</i></dt> 
<dd>Toggle xfst compatibility option VARIABLE.</dd>
</dl> <h3>Harmonization and optimization options:</h3>
<dl> 
<dt><b>-H</b>, <b>--do-not-harmonize</b></dt> 
<dd>Do not expand '?' symbols.</dd> 
<dt><b>-F</b>, <b>--harmonize-flags</b></dt> 
<dd>Harmonize flag diacritics.</dd> 
<dt><b>-E</b>, <b>--encode-weights</b></dt> 
<dd>Encode weights when minimizing (default is false).</dd> 
<dt><b>-M</b>, <b>--do-not-minimize</b></dt> 
<dd>Determinize result instead of minimizing it.</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. FMT must be one of the following: {foma, sfst, openfst-tropical, openfst-log}. If EPS is not defined, the default representation of 0 is used VALUEs recognized are {true,ON,yes} and {false,OFF,no}. Xfst variables are {flag-is-epsilon (default OFF)}.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>echo &quot; {cat}:{dog} &quot; | hfst-regexp2fst</dt> 
<dd>create transducer {cat}:{dog}</dd> 
<dt>echo &quot; {cat}:{dog}::3 &quot; | hfst-regexp2fst</dt> 
<dd>same but with weight 3</dd> 
<dt>echo &quot; c:d a:o::3 t:g &quot; | hfst-regexp2fst</dt> 
<dd>same but with weight 3 in the middle</dd> 
<dt>echo &quot; cat ; dog ; &quot;3&quot; &quot; | hfst-regexp2fst -S</dt> 
<dd>create transducers</dd>
<dd>&quot;cat&quot; and &quot;dog&quot; and &quot;3&quot;</dd></dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-regexp2fst home page: &lt;https://github.com/hfst/hfst/wiki/Regexp2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
