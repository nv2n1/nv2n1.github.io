---
title: "hfst-pmatch2fst(1)"
name: "hfst-pmatch2fst"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-pmatch2fst/"
description: "hfst-pmatch2fst – =Compile regular expressions into transducer(s)"
---

<p>hfst-pmatch2fst – =Compile regular expressions into transducer(s)</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-pmatch2fst [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Compile regular expressions into transducer(s)</p>
<dl> 
 
<dd>(Experimental version)</dd>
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
<dd>Write output transducer to OUTFILE</dd>
</dl> <h3>String and format options:</h3>
<dl> 
<dt><b>-e</b>, <b>--epsilon</b>=<i>EPS</i></dt> 
<dd>Map EPS as zero</dd> 
<dt><b>--flatten</b></dt> 
<dd>Compile in all RTNs</dd> 
<dt><b>--cosine-distances</b></dt> 
<dd>When compiling Like() operations, include cosine distance info</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. If EPS is not defined, the default representation of 0 is used Weights are currently not implemented.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>echo &quot;Define TOP</dt> 
<dd>UppercaseAlpha Alpha* LC({professor}) EndTag(ProfName);&quot; | hfst-pmatch2fst</dd>
<dd>create matcher that tags &quot;professor Chomsky&quot; as &quot;professor &lt;ProfName&gt;Chomsky&lt;/ProfName&gt;&quot;</dd></dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-pmatch2fst home page: &lt;https://github.com/hfst/hfst/wiki/Pmatch2Fst&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
