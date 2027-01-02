---
title: "estimateVBExpression(1)"
name: "estimatevbexpression"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estimatevbexpression/"
description: "estimateVBExpression – estimate expression given precomputed probabilities of (observed) reads alignments"
---

<p>estimateVBExpression – estimate expression given precomputed probabilities of (observed) reads alignments</p> <h2>SYNOPSIS</h2>
<pre><code>estimateVBExpression -o &lt;outFilePrefix&gt; [OPTIONS] [prob file]</code></pre><h2>DESCRIPTION</h2>
<p>Estimates expression given precomputed probabilities of (observed) reads' alignments.</p>
<dl> 
 
<dd>Uses Variational Bayes algorithm to produce parameters for distribution of relative abundances.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--optLimit=</b>&lt;limit&gt;</p>
<dl> 
 
<dd>Optimisation limit in terms of minimal gradient or change of bound. (default: 1e-05)</dd>
</dl>
<p><b>--maxIter=</b>&lt;maxIter&gt;</p>
<dl> 
 
<dd>Maximum number of iterations. (default: 10000)</dd>
</dl>
<p><b>-m</b> &lt;optMethod&gt; , <b>--method=</b>&lt;optMethod&gt;</p>
<dl> 
 
<dd>Optimization method (steepest, PR, FR, HS). (default: FR)</dd>
</dl>
<p><b>-o</b> &lt;outFilePrefix&gt; , <b>--outPrefix=</b>&lt;outFilePrefix&gt;</p>
<dl> 
 
<dd>Prefix for the output files.</dd>
</dl>
<p><b>-O</b> &lt;outputType&gt; , <b>--outType=</b>&lt;outputType&gt;</p>
<dl> 
 
<dd>Output type (theta, RPKM, counts) of the samples sampled from the distribution. (default: theta)</dd>
</dl>
<p><b>-P</b> &lt;procN&gt; , <b>--procN=</b>&lt;procN&gt;</p>
<dl> 
 
<dd>Limit the maximum number of threads to be used. (default: 4)</dd>
</dl>
<p><b>--samples=</b>&lt;samples&gt;</p>
<dl> 
 
<dd>Number of samples to be sampled from the distribution.</dd>
</dl>
<p><b>-s</b> &lt;seed&gt; , <b>--seed=</b>&lt;seed&gt;</p>
<dl> 
 
<dd>Random initialization seed.</dd>
</dl>
<p><b>-t</b> &lt;trInfoFileName&gt; , <b>--trInfoFile=</b>&lt;trInfoFileName&gt;</p>
<dl> 
 
<dd>File containing transcript information. (Necessary for RPKM samples)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
<p><b>-V</b> , <b>--veryVerbose</b></p>
<dl> 
 
<dd>More verbose output, better if output forwarded into file. (default: Off)</dd>
</dl>
