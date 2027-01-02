---
title: "last-split(1)"
name: "last-split"
section: "1"
letter: "l"
url: "/docs/linux/man/1-last-split/"
description: "last-split – Estimates \"split\" or \"spliced\" alignments."
---

<p>last-split – Estimates &quot;split&quot; or &quot;spliced&quot; alignments.</p> <h2>SYNOPSIS</h2>
<pre><code>last-split [options] LAST-alignments.maf</code></pre><h2>DESCRIPTION</h2>
<p>Read alignments of query sequences to a genome, and estimate the genomic source of each part of each query, allowing different parts of one query to come from different parts of the genome.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FMT</i></dt> 
<dd>output format: MAF, MAF+</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>reverse the roles of the 2 sequences in each alignment</dd> 
<dt><b>-g</b>, <b>--genome</b>=<i>NAME</i></dt> 
<dd>lastdb genome name</dd> 
<dt><b>-d</b>, <b>--direction</b>=<i>D</i></dt> 
<dd>RNA direction: 0=reverse, 1=forward, 2=mixed (default: 1)</dd> 
<dt><b>-c</b>, <b>--cis</b>=<i>PROB</i></dt> 
<dd>cis-splice probability per base (default: 0.004)</dd> 
<dt><b>-t</b>, <b>--trans</b>=<i>PROB</i></dt> 
<dd>trans-splice probability per base (default: 1e-05)</dd> 
<dt><b>-M</b>, <b>--mean</b>=<i>MEAN</i></dt> 
<dd>mean of ln[intron length] (default: 7.0)</dd> 
<dt><b>-S</b>, <b>--sdev</b>=<i>SDEV</i></dt> 
<dd>standard deviation of ln[intron length] (default: 1.7)</dd> 
<dt><b>-m</b>, <b>--mismap</b>=<i>PROB</i></dt> 
<dd>maximum mismap probability (default: 1.0)</dd> 
<dt><b>-s</b>, <b>--score</b>=<i>INT</i></dt> 
<dd>minimum alignment score (default: e OR e+t*ln[100])</dd> 
<dt><b>-n</b>, <b>--no-split</b></dt> 
<dd>write original, not split, alignments</dd> 
<dt><b>-b</b>, <b>--bytes</b>=<i>B</i></dt> 
<dd>maximum memory (default: 8T for split, 8G for spliced)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show version information and exit</dd>
</dl>
