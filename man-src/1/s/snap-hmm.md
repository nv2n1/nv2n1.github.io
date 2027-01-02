---
title: "snap-hmm(1)"
name: "snap-hmm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snap-hmm/"
description: "snap-hmm – Semi-HMM-based Nucleic Acid Parser"
---

<p>snap-hmm – Semi-HMM-based Nucleic Acid Parser</p> <h2>SYNOPSIS</h2>
<pre><code>snap-hmm [options] &lt;HMM file&gt; &lt;FASTA file&gt; [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>report useful information</dd> 
<dt><b>-lcmask</b></dt> 
<dd>treat lowercase as N</dd> 
<dt><b>-plus</b></dt> 
<dd>predict on plus strand only</dd> 
<dt><b>-minus</b></dt> 
<dd>predict on minus strand only</dd> 
<dt><b>-gff</b></dt> 
<dd>output annotation as GFF</dd> 
<dt><b>-ace</b></dt> 
<dd>output annotation as ACED</dd> 
<dt><b>-quiet</b></dt> 
<dd>do not send progress to STDERR</dd> 
<dt><b>-aa</b> &lt;file&gt;</dt> 
<dd>create FASTA file of proteins</dd> 
<dt><b>-tx</b> &lt;file&gt;</dt> 
<dd>create FASTA file of transcripts</dd> 
<dt><b>-xdef</b> &lt;file&gt;</dt> 
<dd>external definitions</dd> 
<dt><b>-name</b> &lt;string&gt;</dt> 
<dd>name for the gene [default snap]</dd>
</dl>
