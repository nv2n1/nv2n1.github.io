---
title: "quality_check(1)"
name: "quality_check"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quality_check/"
description: "quality_check – perform a sanity check on the mapping results (SAM file)"
---

<p>quality_check – perform a sanity check on the mapping results (SAM file)</p> <h2>SYNOPSIS</h2>
<pre><code>quality_check [Options] SAMFILE</code></pre><h2>DESCRIPTION</h2>
<p>Perform a sanity check on the mapping results (SAM file).</p>
<p>This tool analyzes the output of the read mapper and provides useful information to the user to decide whether the set of reference sequences and the mapper settings are feasible for the given dataset.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>SAMFILE</b></dt> 
<dd>Name of the SAM file to analyze</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-o</b> OUT, <b>--outpath</b>=<i>OUT</i></dt> 
<dd>Path to the directory for the analysis output. [default: ./]</dd>
</dl>
