---
title: "hfst-sfstpl2fst(1)"
name: "hfst-sfstpl2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-sfstpl2fst/"
description: "hfst-sfstpl2fst – =Compile a file written with SFST programming language into a transducer."
---

<p>hfst-sfstpl2fst – =Compile a file written with SFST programming language into a transducer.</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-sfstpl2fst (alias hfst-calculate) [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Compile a file written with SFST programming language into a transducer.</p> <h3>Common options:</h3>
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
<dd>Read input from INFILE</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTFILE</i></dt> 
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>String and format options:</h3>
<dl> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>Write result in FMT format</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. FMT must be one of the following: {foma, sfst, openfst-tropical, openfst-log}</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>echo &quot;[a-z]*&quot; | hfst-sfstpl2fst -f foma &gt; az.foma</dd> 
 
<dd>create a foma transducer accepting any number of consecutive characters between a and z, inclusive</dd> 
 
<dd>echo &quot;a:b (a:&lt;&gt;)+&quot; &gt; ab.sfst-pl ; hfst-sfstpl2fst -f openfst-tropical \</dd>
</dl>
<p>-i ab.sfst-pl -o ab.tropical</p>
<dl> 
 
<dd>create a tropical OpenFst transducer that accepts two or more consecutive 'a's and maps them into string &quot;b&quot;</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt; hfst-sfstpl2fst home page: &lt;https://github.com/hfst/hfst/wiki/HfstSfstPl2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
