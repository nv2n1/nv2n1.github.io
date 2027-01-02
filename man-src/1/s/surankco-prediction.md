---
title: "surankco-prediction(1)"
name: "surankco-prediction"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surankco-prediction/"
description: "surankco-prediction – prediction of scores and ranking of contigs using trained random forests and contig features"
---

<p>surankco-prediction – prediction of scores and ranking of contigs using trained random forests and contig features</p> <h2>SYNOPSIS</h2>
<pre><code>surankco-prediction [options]</code></pre><h2>DESCRIPTION</h2>
<p>Prediction of scores and ranking of contigs using trained random forests created by surankco-training(1) and contig features from surankco-feature(1).</p> <h2>OPTIONS</h2>
<p><b>-f</b> FEATURES, <b>--features</b>=<i>FEATURES</i></p>
<dl> 
 
<dd>Indicate one surankco feature file, a correct suffixe is mandatory (&quot;*.features.txt&quot;)</dd>
</dl>
<p><b>-r</b> RANDOM.FORESTS, <b>--random</b>.forests=RANDOM.FORESTS</p>
<dl> 
 
<dd>Indicate a surankco random forests file (&quot;*.RData&quot;)</dd>
</dl>
<p><b>-o</b> OUTPUT.FILENAME, <b>--output</b>.filename=OUTPUT.FILENAME</p>
<dl> 
 
<dd>Indicate a name for the final results file</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help message and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
