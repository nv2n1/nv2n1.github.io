---
title: "hfst-optimised-lookup(1)"
name: "hfst-optimised-lookup"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-optimised-lookup/"
description: "hfst-optimized-lookup – =Usage: hfst-optimized-lookup [OPTIONS] TRANSDUCER"
---

<p>hfst-optimized-lookup – =Usage: hfst-optimized-lookup [OPTIONS] TRANSDUCER</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-optimized-lookup [OPTIONS] TRANSDUCER</code></pre><h2>DESCRIPTION</h2>
<p>Run a transducer on standard input (one word per line) and print analyses NOTE: hfst-optimized-lookup does lookup from left to right as opposed to xfst</p>
<dl> 
 
<dd>and foma lookup which is carried out from right to left. In order to do lookup in a similar way as xfst and foma, invert the transducer first.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't be verbose (default)</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Same as quiet</dd> 
<dt><b>-e</b>, <b>--echo</b></dt> 
<dd>Echo inputs (useful if redirecting lots of output to a file)</dd> 
<dt><b>-w</b>, <b>--show-weights</b></dt> 
<dd>Print final analysis weights (if any)</dd> 
<dt><b>-u</b>, <b>--unique</b></dt> 
<dd>Suppress duplicate analyses</dd> 
<dt><b>-n</b> N, <b>--analyses</b>=<i>N</i></dt> 
<dd>Output no more than N analyses (if the transducer is weighted, the N best analyses)</dd> 
<dt><b>-b</b>, <b>--beam</b>=<i>B</i></dt> 
<dd>Output only analyses whose weight is within B from the best analysis</dd> 
<dt><b>-t</b>, <b>--time-cutoff</b>=<i>S</i></dt> 
<dd>Limit search after having used S seconds per input</dd> 
<dt><b>-x</b>, <b>--xerox</b></dt> 
<dd>Xerox output format (default)</dd> 
<dt><b>-f</b>, <b>--fast</b></dt> 
<dd>Be as fast as possible. (with this option enabled <b>-u</b> and <b>-n</b> don't work and output won't be ordered by weight).</dd> 
<dt><b>-p</b>, <b>--pipe-mode</b>[=<i>STREAM</i>]</dt> 
<dd>Control input and output streams.</dd>
</dl>
<p>N must be a positive integer. B must be a non-negative float. S must be a non-negative float. The default, 0.0, indicates no cutoff. Options <b>-n</b> and <b>-b</b> are combined with AND, i.e. they both restrict the output.</p>
<p>STREAM can be { input, output, both }. If not given, defaults to {both}. Input is read interactively line by line from the user. If you redirect input from a file, use <b>--pipe-mode</b>=<i>input</i>. <b>--pipe-mode</b>=<i>output</i> is ignored on non-windows platforms.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to hfst-bugs@helsinki.fi</p>
<p>hfst-optimized-lookup 1.2 <br/> Aug 22 2018 13:57:15 copyright (C) 2009 University of Helsinki</p>
