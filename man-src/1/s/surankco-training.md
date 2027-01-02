---
title: "surankco-training(1)"
name: "surankco-training"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surankco-training/"
description: "surankco-training – training of random forest using contig features and contig scores"
---

<p>surankco-training – training of random forest using contig features and contig scores</p> <h2>SYNOPSIS</h2>
<pre><code>surankco-training [options]</code></pre><h2>DESCRIPTION</h2>
<p>Training of random forest using contig features from surankco-feature(1) and contig scores from surankco-score(1).</p> <h2>OPTIONS</h2>
<p><b>-f</b> FEATURES, <b>--features</b>=<i>FEATURES</i></p>
<dl> 
 
<dd>Indicate a list of surankco feature files (comma separated), correct suffixes are mandatory (&quot;*.features.txt&quot;)</dd>
</dl>
<p><b>-d</b> DIRECTORY, <b>--directory</b>=<i>DIRECTORY</i></p>
<dl> 
 
<dd>Indicate a directory containing surankco feature files (&quot;*.features.txt&quot;)</dd>
</dl>
<p><b>-o</b> OUTPUT.FILENAME, <b>--output</b>.filename=OUTPUT.FILENAME</p>
<dl> 
 
<dd>Indicate a name for the export of the random forest classifiers (default = &quot;surankco_rfs.RData&quot;)</dd>
</dl>
<p><b>-e</b> EXPONENTIAL.QUANTILE, <b>--exponential</b>.quantile=EXPONENTIAL.QUANTILE</p>
<dl> 
 
<dd>Indicate an exponential distribution quantile to divide scores (default: 0.25)</dd>
</dl>
<p><b>-m</b> MANUAL.THRESHOLDS, <b>--manual</b>.thresholds=MANUAL.THRESHOLDS</p>
<dl> 
 
<dd>Indicate manual thresholds instead of quantiles, one per score each (comma separated) in the same order as in the score file</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help message and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
