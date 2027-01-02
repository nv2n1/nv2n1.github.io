---
title: "trees-distances(1)"
name: "trees-distances"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trees-distances/"
description: "trees-distances – Compute autocorrelations or other functions of tree distances."
---

<p><b>trees-distances</b> - Compute autocorrelations or other functions of tree distances.</p> <h2>SYNOPSIS</h2>
<pre><code>trees-distances analysis trees-file1 [trees-file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute autocorrelations or other functions of tree distances.</p> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>-s</b> <i>arg</i> (=0), <b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>number of tree samples to skip</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read until this number of trees.</dd> 
<dt><b>-m</b> <i>arg</i>, <b>–max</b> <i>arg</i></dt> 
<dd>Thin tree samples down to this number of trees.</dd> 
<dt><b>-x</b> <i>arg</i> (=1), <b>–subsample</b> <i>arg</i> (=1)</dt> 
<dd>factor by which to subsample</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>ANALYSIS OPTIONS:</h2>
<dl> 
<dt><b>–analysis</b> <i>arg</i> (=matrix)</dt> 
<dd>Analysis: matrix, autocorrelation, diameter, compare, closest, convergence, converged.</dd> 
<dt><b>–metric</b> <i>arg</i> (=topology)</dt> 
<dd>Tree distance: topology, branch, internal-branch.</dd> 
<dt><b>–remove-duplicates</b></dt> 
<dd>[matrix]: disallow zero distances between points.</dd> 
<dt><b>–max-lag</b> <i>arg</i></dt> 
<dd>[autocorrelation]: max lag to consider.</dd> 
<dt><b>–CI</b> <i>arg</i> (=0.95)</dt> 
<dd>Confidence interval size.</dd> 
<dt><b>–converged</b> <i>arg</i> (=0.05)</dt> 
<dd>Comma-separated quantiles of distance required for converged? (smaller is more strict).</dd> 
<dt><b>–mean</b></dt> 
<dd>Show mean and standard deviation</dd> 
<dt><b>–median</b></dt> 
<dd>Show median and confidence interval</dd> 
<dt><b>–minmax</b></dt> 
<dd>Show minimum and maximum distances</dd> 
<dt><b>–leaves-only</b></dt> 
<dd>Show minimum and maximum distances</dd> 
<dt><b>–topology-only</b></dt> 
<dd>Show minimum and maximum distances</dd> 
<dt><b>–jitter</b> <i>arg</i></dt> 
<dd>Amount of noise to add to distances</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
