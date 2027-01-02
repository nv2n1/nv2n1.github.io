---
title: "last-map-probs(1)"
name: "last-map-probs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-last-map-probs/"
description: "last-map-probs – Add extra column with mapping probabilities"
---

<p>last-map-probs – Add extra column with mapping probabilities</p> <h2>SYNOPSIS</h2>
<pre><code>last-map-probs [options] lastal-alignments</code></pre><h2>DESCRIPTION</h2>
<p>Calculate a mismap probability for each alignment. This is the probability that the alignment does not reflect the origin of the query sequence, assuming that one reported alignment does reflect the origin of each query.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-m</b> M, <b>--mismap</b>=<i>M</i></dt> 
<dd>don't write alignments with mismap probability &gt; M (default: 0.01)</dd> 
<dt><b>-s</b> S, <b>--score</b>=<i>S</i></dt> 
<dd>don't write alignments with score &lt; S (default: e+t*ln[1000])</dd>
</dl>
