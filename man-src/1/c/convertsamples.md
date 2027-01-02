---
title: "convertSamples(1)"
name: "convertsamples"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertsamples/"
description: "convertSamples – convert or normalize MCMC expression samples"
---

<p>convertSamples – convert or normalize MCMC expression samples</p> <h2>SYNOPSIS</h2>
<pre><code>convertSamples -a &lt;action&gt; -o &lt;outFileName&gt; [OPTIONS] [sampleFile]</code></pre><h2>DESCRIPTION</h2>
<p>Converts or normalizes MCMC expression samples.</p>
<dl> 
 
<dd>[sampleFile] should contain transposed MCMC samples.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--Nmap=</b>&lt;Nmap&gt;</p>
<dl> 
 
<dd>Total number of aligned reads. Or a normalization constant, when normalizing.</dd>
</dl>
<p><b>-a</b> &lt;action&gt; , <b>--action=</b>&lt;action&gt;</p>
<dl> 
 
<dd>Action to perform options:</dd> 
 
<dd>T2R - theta to rpkm R2T - rpkm to theta T2RL - theta to log-rpkm C2R - counts to rpkm R2C - rpkm 2 counts NORM - normalize (samples are multiplied by Nmap) LOGNORM - log+normalize (samples are multiplied by Nmap and logged).</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-t</b> &lt;trInfoFileName&gt; , <b>--trInfoFile=</b>&lt;trInfoFileName&gt;</p>
<dl> 
 
<dd>File containing transcript information.</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
