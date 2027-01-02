---
title: "mapsembler2_extremities(1)"
name: "mapsembler2_extremities"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapsembler2_extremities/"
description: "mapsembler2_extremities – performs the first step of Mapsembler2_extend"
---

<p>mapsembler2_extremities – performs the first step of Mapsembler2_extend</p> <h2>SYNOPSIS</h2>
<pre><code>mapsembler2_extremities --k &lt;kmersize&gt; --starters &lt;fasta&gt; --reads &lt;dataset&gt; --output &lt;substarterfile&gt; [optional arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This modules performs the first step of Mapsembler2_extend. For each starter, it outputs a list of extremities of the starter (of length *k*) are found in the reads, up to 1 indel or mismatch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--k</b> (1 arg):</dt> 
<dd>kmer size that will be used for mapsembler2 [default '']</dd> 
<dt><b>--starters</b> (1 arg):</dt> 
<dd>starters fasta file [default '']</dd> 
<dt><b>--reads</b>(1 arg):</dt> 
<dd>reads dataset file name. Several reads sets can be provided, surrounded by &quot;'s and separated by a space (e.g. <b>--reads</b> &quot;reads1.fa reads2.fa&quot;) [default '']</dd> 
<dt><b>--output</b> (1 arg):</dt> 
<dd>output substarters file name [default '']</dd> 
<dt><b>--min-solid-subkmer</b> (1 arg):</dt> 
<dd>minimim abundance to keep a subkmer [default '3']</dd> 
<dt><b>-debug</b> (0 arg):</dt> 
<dd>debugging</dd> 
<dt><b>-nb-cores</b> (1 arg):</dt> 
<dd>number of cores [default '0']</dd> 
<dt><b>-verbose</b> (1 arg):</dt> 
<dd>verbosity level [default '1']</dd> 
<dt><b>-help</b> (0 arg):</dt> 
<dd>display help about possible options</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
