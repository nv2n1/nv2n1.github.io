---
title: "hfst-reweight(1)"
name: "hfst-reweight"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-reweight/"
description: "hfst-reweight – =Reweight transducer weights simply"
---

<p>hfst-reweight – =Reweight transducer weights simply</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-reweight [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Reweight transducer weights simply</p> <h3>Common options:</h3>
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
</dl> <h3>Reweighting options:</h3>
<dl> 
<dt><b>-a</b>, <b>--addition</b>=<i>AVAL</i></dt> 
<dd>add AVAL to matching weights</dd> 
<dt><b>-b</b>, <b>--multiplier</b>=<i>BVAL</i></dt> 
<dd>multiply matching weights by BVAL</dd> 
<dt><b>-F</b>, <b>--function</b>=<i>FNAME</i></dt> 
<dd>operate matching weights by FNAME</dd> 
<dt><b>-l</b>, <b>--lower-bound</b>=<i>LVAL</i></dt> 
<dd>match weights greater than LVAL</dd> 
<dt><b>-u</b>, <b>--upper-bound</b>=<i>UVAL</i></dt> 
<dd>match weights less than UVAL</dd> 
<dt><b>-I</b>, <b>--input-symbol</b>=<i>ISYM</i></dt> 
<dd>match arcs with input symbol ISYM</dd> 
<dt><b>-O</b>, <b>--output-symbol</b>=<i>OSYM</i></dt> 
<dd>match arcs with output symbol OSYM</dd> 
<dt><b>-S</b>, <b>--symbol</b>=<i>SYM</i></dt> 
<dd>match arcs with input or output symbol SYM or both</dd> 
<dt><b>-e</b>, <b>--end-states-only</b></dt> 
<dd>match end states only, no arcs</dd> 
<dt><b>-A</b>, <b>--arcs-only</b></dt> 
<dd>match arcs only, no end states</dd> 
<dt><b>-T</b>, <b>--tsv-file</b>=<i>TFILE</i></dt> 
<dd>read reweighting rules from TFILE</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE If AVAL, BVAL or FNAME are omitted, they default to neutral elements of addition, multiplication or identity function. If LVAL or UVAL are omitted, they default to minimum and maximum values of the weight structure. If ISYM, OSYM or SYM are omitted, they default to a value that matches all arcs. Only one ISYM, OSYM and SYM can be given.</p>
<p>Float values are parsed with <a href="/docs/linux/man/3-strtod/">strtod</a>(3) and integers <a href="/docs/linux/man/3-strtoul/">strtoul</a>(3). The functions allowed for FNAME are &lt;cmath&gt; float functions with parameter count of 1 and a matching return value: abs, acos, asin, ... sqrt, tan, tanh</p>
<p>The precedence of operands follows the formula BVAL * FNAME(w) + AVAL. The formula is applied iff: ((LVAL &lt;= w) &amp;&amp; (w &lt;= UVAL)), where w is weight of arc, and (ISYM == i) &amp;&amp; (OSYM == o) &amp;&amp; ((SYM == i) || (SYM == o)) ^^ (end state &amp;&amp; <b>-e</b>).</p>
<p>TFILE should contain lines with tab-separated pairs of SYM and AVAL or BVAL. AVAL values must be preceded by a + character, BVAL should be given as plain digits. Comment lines starting with # and empty lines are ignored.</p>
<p>Weights are by default modified for all arcs and end states, unless option <b>--end-states-only</b> or <b>--arcs-only</b> is used.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-reweight home page: &lt;https://github.com/hfst/hfst/wiki/HfstReweight&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
