---
title: "getVariance(1)"
name: "getvariance"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getvariance/"
description: "getVariance – estimates variance of MCMC samples"
---

<p>getVariance – estimates variance of MCMC samples</p> <h2>SYNOPSIS</h2>
<pre><code>getVariance -o &lt;outFileName&gt; [OPTIONS] [sampleFiles]</code></pre><h2>DESCRIPTION</h2>
<p>Estimates variance of MCMC samples from 1 or multiple replicates.</p>
<dl> 
 
<dd>[sample Files] should contain transposed MCMC samples from replicates.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>-l</b> , <b>--log</b></p>
<dl> 
 
<dd>Use logged values. (default: Off)</dd>
</dl>
<p><b>--norm=</b>&lt;normalization&gt;</p>
<dl> 
 
<dd>Normalization constants for each input file provided as comma separated list of doubles (e.g. 1.0017,1.0,0.9999 ).</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-t</b> &lt;type&gt; , <b>--type=</b>&lt;type&gt;</p>
<dl> 
 
<dd>Type of variance, possible values: [sample,sqDif] for sample variance or squared difference. (default: sample)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
