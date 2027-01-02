---
title: "hfst-format(1)"
name: "hfst-format"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-format/"
description: "hfst-format – =determine HFST transducer format"
---

<p>hfst-format – =determine HFST transducer format</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-format [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>determine HFST transducer format</p> <h3>Common options:</h3>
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
</dl> <h3>Tool-specific options:</h3>
<dl> 
<dt><b>-l</b>, <b>--list-formats</b></dt> 
<dd>List available transducer formats and print them to standard output</dd> 
<dt><b>-t</b>, <b>--test-format</b> FMT</dt> 
<dd>Whether the format FMT is available, exits with 0 if it is, else with 1</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-format home page: &lt;https://github.com/hfst/hfst/wiki/HfstFormat&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt; <br/> Transducers in (null) are of type SFST (1.4 compatible)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. Transducers in (null) are of type SFST (1.4 compatible)</p>
