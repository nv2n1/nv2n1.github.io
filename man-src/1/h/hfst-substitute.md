---
title: "hfst-substitute(1)"
name: "hfst-substitute"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-substitute/"
description: "hfst-substitute – =Relabel transducer arcs"
---

<p>hfst-substitute – =Relabel transducer arcs</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-substitute [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Relabel transducer arcs</p> <h3>Common options:</h3>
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
</dl> <h3>Relabeling options:</h3>
<dl> 
<dt><b>-f</b>, <b>--from-label</b>=<i>FLABEL</i></dt> 
<dd>replace FLABEL</dd> 
<dt><b>-t</b>, <b>--to-label</b>=<i>TLABEL</i></dt> 
<dd>replace with TLABEL</dd> 
<dt><b>-T</b>, <b>--to-transducer</b>=<i>TFILE</i></dt> 
<dd>replace with transducer read from TFILE</dd> 
<dt><b>-F</b>, <b>--from-file</b>=<i>LABELFILE</i></dt> 
<dd>read replacements from LABELFILE</dd> 
<dt><b>-R</b>, <b>--in-order</b></dt> 
<dd>keep the order of the replacements (with <b>-F</b>)</dd>
</dl> <h3>Input options:</h3>
<dl> 
<dt><b>-C</b>, <b>--do-not-convert</b></dt> 
<dd>require that transducers in TFILE and INFILE have the same type</dd>
</dl> <h3>Transient optimisation schemes:</h3>
<dl> 
<dt><b>-9</b>, <b>--compose</b></dt> 
<dd>compose substitutions when possible</dd>
</dl>
<p>If OUTFILE or INFILE is missing or -, standard streams will be used. Format of result depends on format of INFILE LABEL must be a symbol name in single arc in transducer, or colon separated pair defining an arc. If TFILE is specified, FLABEL must be a pair. LABELFILE is a 2 column tsv file where col 1 is FLABEL and col 2 gives TLABEL specifications.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>hfst-substitute -i tr.hfst -o tr_relabeled.hfst -f 'a' -t 'A'</dd> 
 
<dd>relabel all symbols 'a' with 'A'</dd> 
 
<dd>hfst-substitute -i tr.hfst -o tr_relabeled.hfst -f 'a:b' -t 'A:B'</dd> 
 
<dd>relabel all arcs 'a:b' with 'A:B'</dd> 
 
<dd>hfst-substitute -i tr.hfst -o tr_relabeled.hfst -f 'a:b' -T repl.hfst</dd> 
 
<dd>replace all arcs 'a:b' with transducer repl.hfst</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt;</p>
<p>hfst-substitute home page: &lt;https://github.com/hfst/hfst/wiki/HfstSubstitute&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
