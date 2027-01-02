---
title: "hfst-edit-metadata(1)"
name: "hfst-edit-metadata"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-edit-metadata/"
description: "hfst-edit-metadata – =Name a transducer"
---

<p>hfst-edit-metadata – =Name a transducer</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-edit-metadata [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Name a transducer</p> <h3>Name options:</h3>
<dl> 
<dt><b>-a</b>, <b>--add</b>=<i>ANAME=VALUE</i></dt> 
<dd>add or replace property ANAMEwith VALUE</dd> 
<dt><b>-p</b>, <b>--print</b>[=<i>NAME</i>]</dt> 
<dd>print the current PNAME</dd> 
<dt><b>-t</b>, <b>--truncate_length</b>=<i>LEN</i></dt> 
<dd>truncate added properties' lengths to LEN</dd>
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
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE If PNAME is omitted, all values are printed</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-edit-metadata home page: &lt;https://github.com/hfst/hfst/wiki/HfstEditMetadata&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
