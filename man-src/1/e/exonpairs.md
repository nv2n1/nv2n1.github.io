---
title: "exonpairs(1)"
name: "exonpairs"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exonpairs/"
description: "exonpairs – SNAP module exonpairs"
---

<p>exonpairs – SNAP module exonpairs</p> <h2>SYNOPSIS</h2>
<pre><code>exonpairs [options] &lt;HMM file&gt; &lt;FASTA file&gt; [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-min-intron</b> &lt;int&gt;</dt> 
<dd>minimum Intron length [30]</dd> 
<dt><b>-max-intron</b> &lt;int&gt;</dt> 
<dd>maximum Intron length [10000]</dd> 
<dt><b>-einit-length</b> &lt;int&gt;</dt> 
<dd>minimum Einit length in bp [10]</dd> 
<dt><b>-eterm-length</b> &lt;int&gt;</dt> 
<dd>minimum Eterm length in bp [10]</dd> 
<dt><b>-exon-length</b> &lt;int&gt;</dt> 
<dd>minimum Exon length in bp [30]</dd>
</dl>
<p><b>-intron-score</b> &lt;float&gt; minimum Intron score in bits [-5]</p>
<dl> 
<dt><b>-einit-score</b> &lt;float&gt;</dt> 
<dd>minimum Einit score in bits [-5]</dd> 
<dt><b>-eterm-score</b> &lt;float&gt;</dt> 
<dd>minimum Eterm score in bits [-5]</dd> 
<dt><b>-exon-score</b> &lt;float&gt;</dt> 
<dd>minimum Exon score in bits [-5]</dd> 
<dt><b>-pair-score</b> &lt;float&gt;</dt> 
<dd>minimum pair score (exon-intron-exon) [10]</dd> 
<dt><b>-flank-length</b> &lt;int&gt;</dt> 
<dd>length of flanking sequence per exon [20]</dd> 
<dt><b>-lcmask</b></dt> 
<dd>treat lowercase as N</dd>
</dl>
