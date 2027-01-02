---
title: "hfst-expand-equivalences(1)"
name: "hfst-expand-equivalences"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-expand-equivalences/"
description: "hfst-expand-equivalences – =Extend transducer arcs for equivalence classes"
---

<p>hfst-expand-equivalences – =Extend transducer arcs for equivalence classes</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-expand-equivalences [OPTIONS...] [INFILE]</code></pre><h2>DESCRIPTION</h2>
<p>Extend transducer arcs for equivalence classes</p> <h3>Common options:</h3>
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
</dl> <h3>Eqv. class extension options:</h3>
<dl> 
<dt><b>-f</b>, <b>--from</b>=<i>ISYM</i></dt> 
<dd>convert single symbol ISYM to allow OSYM</dd> 
<dt><b>-t</b>, <b>--to</b>=<i>OSYM</i></dt> 
<dd>convert to OSYM</dd> 
<dt><b>-a</b>, <b>--acx</b>=<i>ACXFILE</i></dt> 
<dd>read extensions in acx format from ACXFILE</dd> 
<dt><b>-T</b>, <b>--tsv</b>=<i>TSVFILE</i></dt> 
<dd>read extensions in tsv format from TSVFILE</dd> 
<dt><b>-l</b>, <b>--level</b>=<i>LEVEL</i></dt> 
<dd>perform extensions on LEVEL of fsa</dd>
</dl>
<p>Either ACXFILE, TSVFILE or both ISYM and OSYM must be specified. LEVEL should be either {upper, first, 1, input, surface}, {lower, second, 2, output, analysis} or both. If LEVEL is omitted, default is first. Examples:</p>
<dl> 
<dt>hfst-expand-equivalences <b>-o</b> rox.hfst <b>-a</b> romanian.acx ro.hfst</dt> 
<dd>extend romanian charequivalences</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt; hfst-expand-equivalences home page: &lt;https://github.com/hfst/hfst/wiki/HfstExpandEquivalences&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
