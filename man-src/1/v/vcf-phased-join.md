---
title: "vcf-phased-join(1)"
name: "vcf-phased-join"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-phased-join/"
description: "vcf-phased-join – take multiple overlapping pre-phased chunks and concatenates them into one VCF"
---

<p>vcf-phased-join – take multiple overlapping pre-phased chunks and concatenates them into one VCF</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-phased-join [OPTIONS] A.vcf B.vcf C.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: The script takes multiple overlapping pre-phased chunks and concatenates them into one VCF</p>
<dl> 
 
<dd>using heterozygous calls from the overlaps to determine correct phase.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-j</b>, <b>--min-join-quality</b> &lt;num&gt;</dt> 
<dd>Quality threshold for gluing the pre-phased blocks together [10]</dd> 
<dt><b>-l</b>, <b>--list</b> &lt;file&gt;</dt> 
<dd>List of VCFs to join.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;file&gt;</dt> 
<dd>Output file name. When &quot;-&quot; is supplied, STDOUT and STDERR will be used</dd> 
<dt><b>-q</b>, <b>--min-PQ</b> &lt;num&gt;</dt> 
<dd>Break pre-phased segments if PQ value is lower in input VCFs [0.6]</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message</dd>
</dl>
