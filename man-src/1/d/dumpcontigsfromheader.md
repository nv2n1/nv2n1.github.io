---
title: "dumpContigsFromHeader(1)"
name: "dumpcontigsfromheader"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpcontigsfromheader/"
description: "dumpContigsFromHeader"
---

<p><b>dumpContigsFromHeader</b></p> <h2>SYNOPSIS</h2>
<pre><code>dumpContigsFromHeader file</code></pre><h2>DESCRIPTION</h2>
<p>Dump contigs from header</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>Example:
    **dumpContigsFromHeader** samples/scaffold612.vcf
    ##contig=&lt;ID=scaffold4,length=1524&gt;
    ##contig=&lt;ID=scaffold12,length=56895&gt;
    (...)
    output
    scaffold4       1524
    scaffold12      56895
    (...)
Type: transformation
      
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
