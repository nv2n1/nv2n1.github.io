---
title: "estimateExpression(1)"
name: "estimateexpression"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estimateexpression/"
description: "estimateExpression – estimate expression given precomputed probabilities of (observed) reads alignments"
---

<p>estimateExpression – estimate expression given precomputed probabilities of (observed) reads alignments</p> <h2>SYNOPSIS</h2>
<pre><code>estimateExpression -o &lt;outFilePrefix&gt; [OPTIONS] [prob file]</code></pre><h2>DESCRIPTION</h2>
<p>Estimates expression given precomputed probabilities of (observed) reads' alignments.</p>
<dl> 
 
<dd>Uses MCMC sampling algorithm to produce relative abundance or RPKM.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--MCMC_burnIn=</b>&lt;MCMC_burnIn&gt;</p>
<dl> 
 
<dd>Length of sampler's burn in period. (default: 1000)</dd>
</dl>
<p><b>--MCMC_chainsN=</b>&lt;MCMC_chainsN&gt;</p>
<dl> 
 
<dd>Number of parallel chains used. At least two chains will be used. (default: 4)</dd>
</dl>
<p><b>--MCMC_dirAlpha=</b>&lt;MCMC_dirAlpha&gt;</p>
<dl> 
 
<dd>Alpha parameter for the Dirichlet distribution. (default: 1)</dd>
</dl>
<p><b>--MCMC_samplesDOmax</b></p>
<dl> 
 
<dd>Produce maximum number of samples (samplesNmax) in second iteration and quit. (default: Off)</dd>
</dl>
<p><b>--MCMC_samplesN=</b>&lt;MCMC_samplesN&gt;</p>
<dl> 
 
<dd>Initial number of samples produced. Doubles after every iteration. (default: 1000)</dd>
</dl>
<p><b>--MCMC_samplesNmax=</b>&lt;MCMC_samplesNmax&gt;</p>
<dl> 
 
<dd>Maximum number of samples produced in one iteration. After producing samplesNmax samples sampler finishes. (default: 50000)</dd>
</dl>
<p><b>--MCMC_samplesSave=</b>&lt;MCMC_samplesSave&gt;</p>
<dl> 
 
<dd>Number of samples recorder in total. (default: 1000)</dd>
</dl>
<p><b>--MCMC_scaleReduction=</b>&lt;MCMC_scaleReduction&gt;</p>
<dl> 
 
<dd>Target scale reduction, sampler finishes after this value is met. (default: 1.2)</dd>
</dl>
<p><b>-G</b> , <b>--gibbs</b></p>
<dl> 
 
<dd>Use Gibbs sampling instead of collapsed Gibbs sampling. (default: Off)</dd>
</dl>
<p><b>-o</b> &lt;outFilePrefix&gt; , <b>--outPrefix=</b>&lt;outFilePrefix&gt;</p>
<dl> 
 
<dd>Prefix for the output files.</dd>
</dl>
<p><b>-O</b> &lt;outputType&gt; , <b>--outType=</b>&lt;outputType&gt;</p>
<dl> 
 
<dd>Output type (theta, RPKM, counts, tau). (default: theta)</dd>
</dl>
<p><b>-p</b> &lt;parFileName&gt; , <b>--parFile=</b>&lt;parFileName&gt;</p>
<dl> 
 
<dd>File containing parameters for the sampler, which can be otherwise specified by <b>--MCMC</b>* options. As the file is checked after every MCMC iteration, the parameters can be adjusted while running.</dd>
</dl>
<p><b>-P</b> &lt;procN&gt; , <b>--procN=</b>&lt;procN&gt;</p>
<dl> 
 
<dd>Limit the maximum number of threads to be used. (Default is the number of MCMC chains.)</dd>
</dl>
<p><b>--scaleReduction</b></p>
<dl> 
 
<dd>Use scale reduction as stopping criterion, instead of computing effective sample size. (default: Off)</dd>
</dl>
<p><b>-s</b> &lt;seed&gt; , <b>--seed=</b>&lt;seed&gt;</p>
<dl> 
 
<dd>Random initialization seed.</dd>
</dl>
<p><b>--thetaActFile=</b>&lt;thetaActFileName&gt;</p>
<dl> 
 
<dd>File for logging noise parameter theta^{act}.</dd>
</dl>
<p><b>-t</b> &lt;trInfoFileName&gt; , <b>--trInfoFile=</b>&lt;trInfoFileName&gt;</p>
<dl> 
 
<dd>File containing transcript information. (Necessary for RPKM)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
