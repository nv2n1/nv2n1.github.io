---
title: "hfst-pmatch(1)"
name: "hfst-pmatch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-pmatch/"
description: "hfst-pmatch – =perform matching/lookup on text streams"
---

<p>hfst-pmatch – =perform matching/lookup on text streams</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-pmatch [OPTIONS...] TRANSDUCER</code></pre><h2>DESCRIPTION</h2>
<p>perform matching/lookup on text streams</p> <h3>Common options:</h3>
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
<dt><b>-n</b> <b>--newline</b></dt> 
<dd>Newline as input separator (default is blank line)</dd> 
<dt><b>-x</b> <b>--extract-patterns</b></dt> 
<dd>Only print tagged parts in output</dd> 
<dt><b>-l</b> <b>--locate</b></dt> 
<dd>Only print locations of matches</dd> 
<dt><b>-c</b> <b>--count-patterns</b></dt> 
<dd>Print the total number of matches when done</dd> 
<dt><b>--delete-patterns</b></dt> 
<dd>Replace matches with opening tags</dd> 
<dt><b>--no-mark-patterns</b></dt> 
<dd>Don't tag matched patterns</dd> 
<dt><b>--max-context</b></dt> 
<dd>Upper limit to context length allowed</dd> 
<dt><b>--max-recursion</b></dt> 
<dd>Upper limit for recursion</dd> 
<dt><b>--weight-cutoff</b>=<i>W</i></dt> 
<dd>Upper limit for allowed weight</dd> 
<dt><b>-t</b>, <b>--time-cutoff</b>=<i>S</i></dt> 
<dd>Limit search after having used S seconds per input</dd> 
<dt><b>-p</b> <b>--profile</b></dt> 
<dd>Produce profiling data</dd>
</dl>
<p>Use standard streams for input and output.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-pmatch home page: &lt;https://github.com/hfst/hfst/wiki/HfstPmatch&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
