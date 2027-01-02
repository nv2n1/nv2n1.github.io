---
title: "vcf-contrast(1)"
name: "vcf-contrast"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-contrast/"
description: "vcf-contrast – finds differences amongst samples"
---

<p>vcf-contrast – finds differences amongst samples</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-contrast +&lt;list&gt; -&lt;list&gt; [OPTIONS] file.vcf.gz</code></pre><h2>DESCRIPTION</h2>
<p>About: Finds differences amongst samples adding NOVEL* annotation to INFO field.</p> <h2>OPTIONS</h2>
<dl> 
<dt>+&lt;list&gt;</dt> 
<dd>List of samples where unique variant is expected</dd> 
<dt>-&lt;list&gt;</dt> 
<dd>List of background samples</dd> 
<dt><b>-d</b>, <b>--min-DP</b> &lt;int&gt;</dt> 
<dd>Minimum depth across all -&lt;list&gt; samples</dd> 
<dt><b>-f</b>, <b>--apply-filters</b></dt> 
<dd>Skip sites with FILTER column different from PASS or &quot;.&quot;</dd> 
<dt><b>-n</b>, <b>--novel-sites</b></dt> 
<dd>Print only records with novel genotypes</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd># Test if any of the samples A,B is different from all C,D,E vcf-contrast +A,B <b>-C</b>,D,E <b>-m</b> file.vcf.gz</dd> 
 
<dd># Same as above but printing only sites with novel variants and table output vcf-contrast <b>-n</b> +A,B <b>-C</b>,D,E <b>-m</b> file.vcf.gz | vcf-query <b>-f</b> '%CHROM %POS\t%INFO/NOVELTY\t%INFO/NOVELAL\t%INFO/NOVELGT[\t%SAMPLE %GTR %PL]\n'</dd> 
 
<dd># Similar to above but require minimum mapping quality of 20 vcf-annotate <b>-f</b> MinMQ=20 file.vcf.gz | vcf-contrast +A,B,C <b>-D</b>,E,F <b>-f</b></dd>
</dl>
