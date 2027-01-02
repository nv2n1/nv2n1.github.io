---
title: "vcf-convert(1)"
name: "vcf-convert"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-convert/"
description: "vcf-convert – convert between VCF versions"
---

<p>vcf-convert – convert between VCF versions</p> <h2>SYNOPSIS</h2>
<pre><code>cat in.vcf | vcf-convert [OPTIONS] &gt; out.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: Convert between VCF versions, currently to VCFv4.0 only.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--refseq</b> &lt;file&gt;</dt> 
<dd>The reference sequence in samtools faindexed fasta file. (Not required with SNPs only.)</dd> 
<dt><b>-v</b>, <b>--version</b> &lt;string&gt;</dt> 
<dd>4.0</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl>
