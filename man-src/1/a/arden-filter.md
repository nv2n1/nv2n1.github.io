---
title: "arden-filter(1)"
name: "arden-filter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arden-filter/"
description: "arden-filter – filter a SAM file based on the analysis with ARDEN"
---

<p>arden-filter – filter a SAM file based on the analysis with ARDEN</p> <h2>SYNOPSIS</h2>
<pre><code>arden-filter [INPUT SAM] [OUTPUTFILE] [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Script to filter and a SAM file based on the analysis with ARDEN. It is necessary to specify the desired cutoffs for RQS,GAPS and MM. Type: python filter <b>-e</b> 1 for printing some examples.</p> <h2>OPTIONS</h2>
<p>Required Arguments:</p>
<dl> 
<dt><i>OUTPUTFILE</i></dt> 
<dd>Outputfilename</dd> 
<dt><i>INPUT</i></dt> 
<dd>Single SAM file to filter.</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b> RQS, <b>--rqs</b>=<i>RQS</i></dt> 
<dd>Threshold for minimum read quality score.. [default: 0]</dd> 
<dt><b>-m</b> MM, <b>--mismatches</b>=<i>MM</i></dt> 
<dd>Threshold for maximum number of mismatches in an alignment [default: 3]</dd> 
<dt><b>-g</b> GAPS, <b>--gaps</b>=<i>GAPS</i></dt> 
<dd>Threshold for maximum number of gaps in an alignment. [default: 3]</dd> 
<dt><b>-e</b> PEXAMPLES, <b>--examples</b>=<i>PEXAMPLES</i></dt> 
<dd>set to 1 if you want to print examples</dd>
</dl>
