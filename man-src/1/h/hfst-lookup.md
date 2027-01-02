---
title: "hfst-lookup(1)"
name: "hfst-lookup"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-lookup/"
description: "hfst-lookup – =perform transducer lookup (apply)"
---

<p>hfst-lookup – =perform transducer lookup (apply)</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-lookup [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>perform transducer lookup (apply) NOTE: hfst-lookup does lookup from left to right as opposed to xfst and foma</p>
<dl> 
 
<dd>lookup which is carried out from right to left. In order to do lookup in a similar way as xfst and foma, use 'hfst-flookup' instead.</dd>
</dl> <h3>Common options:</h3>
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
<dd>Write output to OUTFILE</dd>
</dl>
<p><b>-p</b>, <b>--pipe-mode</b>[=<i>STREAM</i>] Control input and output streams</p> <h3>Lookup options:</h3>
<dl> 
<dt><b>-I</b>, <b>--input-strings</b>=<i>SFILE</i></dt> 
<dd>Read lookup strings from SFILE</dd> 
<dt><b>-O</b>, <b>--output-format</b>=<i>OFORMAT</i></dt> 
<dd>Use OFORMAT printing results sets</dd> 
<dt><b>-e</b>, <b>--epsilon-format</b>=<i>EPS</i></dt> 
<dd>Print epsilon as EPS</dd> 
<dt><b>-F</b>, <b>--input-format</b>=<i>IFORMAT</i></dt> 
<dd>Use IFORMAT parsing input</dd> 
<dt><b>-x</b>, <b>--statistics</b></dt> 
<dd>Print statistics</dd> 
<dt><b>-X</b>, <b>--xfst</b>=<i>VARIABLE</i></dt> 
<dd>Toggle xfst VARIABLE</dd> 
<dt><b>-c</b>, <b>--cycles</b>=<i>INT</i></dt> 
<dd>How many times to follow input epsilon cycles (only for non-lookup-optimized transducers)</dd> 
<dt><b>-n</b>, <b>--max-number</b>=<i>INT</i></dt> 
<dd>Maximum number of results printed for each input (only for lookup-optimized transducers)</dd> 
<dt><b>-b</b>, <b>--beam</b>=<i>B</i></dt> 
<dd>Output only analyses whose weight is within B from the best analysis</dd> 
<dt><b>-t</b>, <b>--time-cutoff</b>=<i>S</i></dt> 
<dd>Limit search after having used S seconds per input (only for lookup-optimized transducers)</dd> 
<dt><b>-C</b>, <b>--cascade</b>=<i>CASCADE</i></dt> 
<dd>How multiple transducers in input are handled</dd> 
<dt><b>-P</b>, <b>--progress</b></dt> 
<dd>Show neat progress bar if possible</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE OFORMAT is one of {xerox,cg,apertium}, xerox being default IFORMAT is one of {text,spaced,apertium}, default being text, unless OFORMAT is apertium VARIABLEs relevant to lookup are {print-pairs,print-space, quote-special,show-flags,obey-flags} Input epsilon cycles are followed by default INT=5 times. Epsilon is printed by default as an empty string. B must be a non-negative float. S must be a non-negative float. The default, 0.0, indicates no cutoff. If the input contains several transducers, a set containing results from all transducers is printed for each input string.</p>
<p>CASCADE must be one of { union, priority-union, composition }. If not specified, defaults to {union}.</p>
<p>STREAM can be { input, output, both }. If not given, defaults to {both}. If input file is not specified with <b>-I</b>, input is read interactively line by line from the user. If you redirect input from a file, use <b>--pipe-mode</b>=<i>input</i>. <b>--pipe-mode</b>=<i>output</i> is ignored on non-windows platforms.</p> <h3>Todo:</h3>
<dl> 
 
<dd>Support <b>--xfst</b>=<i>obey-flags</i> for optimized lookup format. Support <b>--cycles</b> for optimized lookup format.</dd>
</dl> <h3>Known bugs:</h3>
<dl> 
 
<dd>'quote-special' quotes spaces that come from 'print-space'</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-lookup home page: &lt;https://github.com/hfst/hfst/wiki/HfstLookup&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
