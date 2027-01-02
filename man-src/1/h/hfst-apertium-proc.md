---
title: "hfst-apertium-proc(1)"
name: "hfst-apertium-proc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-apertium-proc/"
description: "hfst-apertium-proc – =Usage: hfst-proc [-a [-p|-C|-x] [-k]|-g|-n|-d|-t] [-W] [-n N] [-c|-w] [-z] [-v|-q|]"
---

<p>hfst-apertium-proc – =Usage: hfst-proc [-a [-p|-C|-x] [-k]|-g|-n|-d|-t] [-W] [-n N] [-c|-w] [-z] [-v|-q|]</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-proc [-a [-p|-C|-x] [-k]|-g|-n|-d|-t] [-W] [-n N] [-c|-w] [-z] [-v|-q|]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>transducer_file [input_file [output_file]]</dd>
</dl>
<p>Perform a transducer lookup on a text stream, tokenizing on the fly Transducer must be in HFST optimized lookup format</p>
<dl> 
<dt><b>-a</b>, <b>--analysis</b></dt> 
<dd>Morphological analysis (default)</dd> 
<dt><b>-g</b>, <b>--generation</b></dt> 
<dd>Morphological generation</dd> 
<dt><b>-n</b>, <b>--non-marked-gen</b></dt> 
<dd>Morph. generation without unknown word marks</dd> 
<dt><b>-d</b>, <b>--debugged-gen</b></dt> 
<dd>Morph. generation with everything printed</dd> 
<dt><b>-t</b> <b>--tokenize</b></dt> 
<dd>Tokenize the input stream into symbols (for debugging)</dd> 
<dt><b>-p</b> <b>--apertium</b></dt> 
<dd>Apertium output format for analysis (default)</dd> 
<dt><b>-C</b> <b>--cg</b></dt> 
<dd>Constraint Grammar output format for analysis</dd> 
<dt><b>-x</b>, <b>--xerox</b></dt> 
<dd>Xerox output format for analysis</dd> 
<dt><b>-e</b>, <b>--do-compounds</b></dt> 
<dd>Treat '+' and '#' as compound boundaries</dd> 
<dt><b>-k</b>, <b>--keep-compounds</b></dt> 
<dd>Retain compound analyses even when analyses with fewer compound-boundaries are available</dd> 
<dt><b>-W</b>, <b>--show-weights</b></dt> 
<dd>Print final analysis weights (if any)</dd> 
<dt><b>-r</b>, <b>--show-raw-in-cg</b></dt> 
<dd>Print the raw analysis string as sub-reading in CG output</dd> 
<dt><b>-N</b> N, <b>--analyses</b>=<i>N</i></dt> 
<dd>Output no more than N analyses (if the transducer is weighted, the N best analyses)</dd> 
<dt><b>--weight-classes</b> N</dt> 
<dd>Output no more than N best weight classes (where analyses with equal weight constitute a class</dd> 
<dt><b>-c</b>, <b>--case-sensitive</b></dt> 
<dd>Perform lookup using the literal case of the input characters</dd> 
<dt><b>-w</b> <b>--dictionary-case</b></dt> 
<dd>Output results using dictionary case instead of surface case</dd> 
<dt><b>-z</b> <b>--null-flush</b></dt> 
<dd>Flush output on the null character</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't be verbose (default)</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help message</dd> 
<dt><b>-X</b>, <b>--raw</b></dt> 
<dd>Do not perform any mangling to: case, ``superblanks'' or anything else!!!</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to hfst-bugs@helsinki.fi</p>
<p>hfst-proc 0.0 (hfst 3.12.2) <br/> Mar 23 2017 15:03:05 copyright (C) 2009-2011 University of Helsinki</p>
