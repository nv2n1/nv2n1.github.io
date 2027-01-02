---
title: "hfst-split(1)"
name: "hfst-split"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-split/"
description: "hfst-split – =Extract transducers from archive with systematic file names"
---

<p>hfst-split – =Extract transducers from archive with systematic file names</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-split [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Extract transducers from archive with systematic file names</p> <h3>Common options:</h3>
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
<dt><b>-p</b>, <b>--prefix</b>=<i>PRE</i></dt> 
<dd>Use the prefix PRE in naming output files</dd> 
<dt><b>-e</b>, <b>--extension</b>=<i>EXT</i></dt> 
<dd>Use the extension EXT in naming output files</dd>
</dl>
<p>If INFILE is omitted or -, stdin is used. If PRE is omitted, no prefix is used. If EXT is omitted, .hfst is used. The extracted files are named &quot;PRE&quot; + N + &quot;EXT&quot;, where N is the number of the transducer in the archive.</p> <h3>An example:</h3>
<dl> 
 
<dd>cat transducer_a transducer_b | hfst-split <b>-p</b> &quot;rule&quot; <b>-e</b> &quot;.tr&quot;</dd>
</dl>
<p>This command creates files &quot;rule1.tr&quot; (equivalent to transducer_a) and &quot;rule2.tr&quot; (equivalent to transducer_b).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-split home page: &lt;https://github.com/hfst/hfst/wiki/HfstSplit&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
