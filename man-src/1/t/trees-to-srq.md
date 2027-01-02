---
title: "trees-to-SRQ(1)"
name: "trees-to-srq"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trees-to-srq/"
description: "tree-to-srq – Generate Scaled Regeneration Quantile (SRQ) plot"
---

<p><b>tree-to-srq</b> - Generate Scaled Regeneration Quantile (SRQ) plot</p> <h2>SYNOPSIS</h2>
<pre><code>tree-to-srq predicates-file sampled-trees [sampled-trees ...]</code></pre><h2>DESCRIPTION</h2>
<p>Generate Scaled Regeneration Quantile (SRQ) plot</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–files</b> <i>arg</i></dt> 
<dd>tree samples to examine</dd> 
<dt><b>–predicates</b> <i>arg</i></dt> 
<dd>predicates to examine</dd> 
<dt><b>-s</b> <i>arg</i> (=10%), <b>–skip</b> <i>arg</i> (=10%)</dt> 
<dd>Number of trees to skip.</dd> 
<dt><b>-x</b> <i>arg</i> (=1), <b>–subsample</b> <i>arg</i> (=1)</dt> 
<dd>factor by which to sub-sample</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read until this number of trees.</dd> 
<dt><b>–max-points</b> <i>arg</i></dt> 
<dd>maximum number of points to record</dd> 
<dt><b>–mode</b> <i>arg</i> (=SRQ)</dt> 
<dd>SRQ, sum, or values</dd> 
<dt><b>–invert</b></dt> 
<dd>consider the inverse of each event instead</dd> 
<dt><b>–no-scale-x</b></dt> 
<dd>don’t scale X</dd> 
<dt><b>–no-scale-y</b></dt> 
<dd>don’t scale Y</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
