---
title: "estimateHyperPar(1)"
name: "estimatehyperpar"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estimatehyperpar/"
description: "estimateHyperPar – estimate expression dependent hyperparameters for bitseq"
---

<p>estimateHyperPar – estimate expression dependent hyperparameters for bitseq</p> <h2>SYNOPSIS</h2>
<pre><code>estimateHyperPar -o &lt;outFileName&gt; [OPTIONS] [sampleFiles]</code></pre><h2>DESCRIPTION</h2>
<p>Estimate expression dependent hyperparameters from the dataset.</p>
<dl> 
 
<dd>[sample Files] should contain transposed MCMC samples from replicates. To distinguish conditions use C between them e.g.:</dd> 
 
<dd>samplesC1-R1.rpkm samplesC1-R2.rpkm C samplesC2-R1.rpkm samplesC2-R2.rpkm</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--exThreshold=</b>&lt;exT&gt;</p>
<dl> 
 
<dd>Threshold of lowest expression for which the estimation is done. (default: <b>-5</b>)</dd>
</dl>
<p><b>-g</b> &lt;groupsN&gt; , <b>--groupsNumber=</b>&lt;groupsN&gt;</p>
<dl> 
 
<dd>Number of groups of transcript of similar size. (default: 200)</dd>
</dl>
<p><b>-l</b> &lt;lambda0&gt; , <b>--lambda0=</b>&lt;lambda0&gt;</p>
<dl> 
 
<dd>Precision scaling parameter lambda0. (default: 2)</dd>
</dl>
<p><b>--lowess-f=</b>&lt;lowess-f&gt;</p>
<dl> 
 
<dd>Parameter F for lowess smoothing specifying amount of smoothing. (default: 0.2)</dd>
</dl>
<p><b>--lowess-steps=</b>&lt;lowess-steps&gt;</p>
<dl> 
 
<dd>Parameter Nsteps for lowess smoothing specifying number of iterations. (default: 5)</dd>
</dl>
<p><b>--meanFile=</b>&lt;meanFileName&gt;</p>
<dl> 
 
<dd>Name of the file containing joint mean and variance.</dd>
</dl>
<p><b>--noforce</b></p>
<dl> 
 
<dd>Do not force smoothing of the parameters. (default: Off)</dd>
</dl>
<p><b>--norm=</b>&lt;normalization&gt;</p>
<dl> 
 
<dd>Normalization constants for each input file provided as comma separated list of doubles (e.g. 1.0017,1.0,0.9999 ).</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-p</b> &lt;paramsAllFileName&gt; , <b>--paramsAllFile=</b>&lt;paramsAllFileName&gt;</p>
<dl> 
 
<dd>Name of the file to which to store all parameter values generated prior to lowess smoothing.</dd>
</dl>
<p><b>-s</b> &lt;samplesN&gt; , <b>--samplesNumber=</b>&lt;samplesN&gt;</p>
<dl> 
 
<dd>Number of samples generated for each group. (default: 2)</dd>
</dl>
<p><b>--seed=</b>&lt;seed&gt;</p>
<dl> 
 
<dd>Random initialization seed.</dd>
</dl>
<p><b>-S</b> , <b>--smoothOnly</b></p>
<dl> 
 
<dd>Input file contains previously sampled hyperparameters which should smoothed only. (default: Off)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
<p><b>-V</b> , <b>--veryVerbose</b></p>
<dl> 
 
<dd>More verbose output. (default: Off)</dd>
</dl>
