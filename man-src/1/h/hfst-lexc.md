---
title: "hfst-lexc(1)"
name: "hfst-lexc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-lexc/"
description: "hfst-lexc – =Compile lexc files into transducer"
---

<p>hfst-lexc – =Compile lexc files into transducer</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-lexc [OPTIONS...] [INFILE1...]]</code></pre><h2>DESCRIPTION</h2>
<p>Compile lexc files into transducer</p> <h3>Common options:</h3>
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
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>compile into FORMAT transducer</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>write result into OUTFILE</dd>
</dl> <h3>Lexc options:</h3>
<dl> 
<dt><b>-A</b>, <b>--alignStrings</b></dt> 
<dd>align characters in input and output strings</dd> 
<dt><b>-E</b>, <b>--encode-weights</b></dt> 
<dd>encode weights when minimizing (default is false)</dd> 
<dt><b>-F</b>, <b>--withFlags</b></dt> 
<dd>use flags to hyperminimize result</dd> 
<dt><b>-M</b>, <b>--minimizeFlags</b></dt> 
<dd>if <b>--withFlags</b> is used, minimize the number of flags</dd> 
<dt><b>-R</b>, <b>--renameFlags</b></dt> 
<dd>if <b>--withFlags</b> and <b>--minimizeFlags</b> are used, rename flags (for testing)</dd> 
<dt><b>-x</b>, <b>--xerox-composition</b>=<i>VALUE</i> Whether flag diacritics are treated as ordinary</dt> 
<dd>symbols in composition (default is true).</dd> 
<dt><b>-X</b>, <b>--xfst</b>=<i>VARIABLE</i></dt> 
<dd>toggle xfst compatibility option VARIABLE.</dd> 
<dt><b>-W</b>, <b>--Werror</b></dt> 
<dd>treat warnings as errors</dd>
</dl>
<p>If INFILE or OUTFILE are omitted or -, standard streams will be used The possible values for FORMAT are { sfst, openfst-tropical, openfst-log, foma, optimized-lookup-unweighted, optimized-lookup-weighted }. VALUEs recognized are {true,ON,yes} and {false,OFF,no}. Xfst variables are {flag-is-epsilon (default OFF)}.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hfst-lexc -o cat.hfst cat.lexc</dt> 
<dd>Compile single-file lexicon</dd> 
<dt>hfst-lexc -o L.hfst Root.lexc 2.lexc 3.lexc</dt> 
<dd>Compile multi-file lexicon</dd>
</dl> <h3>Using weights:</h3>
<dl> 
 
<dd>LEXICON Root cat # &quot;weight: 2&quot; ; Define weight for a word &lt;[dog::1]+&gt; # ; Use weights in regular expressions</dd>
</dl>
<p>Using weights has an effect only if FORMAT is weighted, i.e. { openfst-tropical, openfst-log, optimized-lookup-weighted }.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-lexc home page: &lt;https://github.com/hfst/hfst/wiki/HfstLexc&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
