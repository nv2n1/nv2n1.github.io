---
title: "estimateDE(1)"
name: "estimatede"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estimatede/"
description: "estimateDE – this bitseq module estimates differential expression from data sets"
---

<p>estimateDE – this bitseq module estimates differential expression from data sets</p> <h2>SYNOPSIS</h2>
<pre><code>estimateDE -o &lt;outFilePrefix&gt; -p &lt;parFileName&gt; [OPTIONS] [sampleFiles]</code></pre><h2>DESCRIPTION</h2>
<p>Estimate differential expression from the dataset.</p>
<dl> 
 
<dd>[sampleFiles] should contain transposed MCMC samples from replicates. To distinguish conditions use C between them e.g.:</dd> 
 
<dd>samplesC1-R1.rpkm samplesC1-R2.rpkm C samplesC2-R1.rpkm samplesC2-R2.rpkm</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--confidenceInterval=</b>&lt;cf&gt;</p>
<dl> 
 
<dd>Percentage for confidence intervals. (default: 95)</dd>
</dl>
<p><b>-l</b> &lt;lambda0&gt; , <b>--lambda0=</b>&lt;lambda0&gt;</p>
<dl> 
 
<dd>Parameter lambda_0. (default: 2)</dd>
</dl>
<p><b>--norm=</b>&lt;normalization&gt;</p>
<dl> 
 
<dd>Normalization constants for each input file provided as comma separated list of doubles (e.g. 1.0017,1.0,0.9999 ).</dd>
</dl>
<p><b>-o</b> &lt;outFilePrefix&gt; , <b>--outPrefix=</b>&lt;outFilePrefix&gt;</p>
<dl> 
 
<dd>Prefix for the output files.</dd>
</dl>
<p><b>-p</b> &lt;parFileName&gt; , <b>--parameters=</b>&lt;parFileName&gt;</p>
<dl> 
 
<dd>File containing estimated hyperparameters.</dd>
</dl>
<p><b>-s</b> , <b>--samples</b></p>
<dl> 
 
<dd>Produce samples of condition mean expression apart from PPLR and confidence. (default: Off)</dd>
</dl>
<p><b>--seed=</b>&lt;seed&gt;</p>
<dl> 
 
<dd>Random initialization seed.</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
