---
title: "getFoldChange(1)"
name: "getfoldchange"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getfoldchange/"
description: "getFoldChange – computes log_2 Fold Change from MCMC expression samples"
---

<p>getFoldChange – computes log_2 Fold Change from MCMC expression samples</p> <h2>SYNOPSIS</h2>
<pre><code>getFoldChange -o &lt;outFileName&gt; [OPTIONS] [sampleFiles]</code></pre><h2>DESCRIPTION</h2>
<p>Computes log_2 Fold Change from MCMC expression samples.</p>
<dl> 
 
<dd>[sampleFiles] should contain transposed MCMC samples from replicates.</dd> 
 
<dd>(use <b>--log</b> option if they are not logged)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>-l</b> , <b>--log</b></p>
<dl> 
 
<dd>Use logged values. (default: Off)</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
