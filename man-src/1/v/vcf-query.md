---
title: "vcf-query(1)"
name: "vcf-query"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-query/"
description: "vcf-query – query VCF files"
---

<p>vcf-query – query VCF files</p> <h2>SYNOPSIS</h2>
<pre><code>query-vcf [OPTIONS] file.vcf.gz</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--columns</b> &lt;NA001,NA002,..&gt;</dt> 
<dd>List of comma-separated column names.</dd> 
<dt><b>-f</b>, <b>--format</b> &lt;string&gt;</dt> 
<dd>The default is '%CHROM:%POS\t%REF[\t%SAMPLE=%GT]\n'</dd> 
<dt><b>-l</b>, <b>--list-columns</b></dt> 
<dd>List columns.</dd> 
<dt><b>-r</b>, <b>--region</b> chr:from-to</dt> 
<dd>Retrieve the region. (Runs tabix.)</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>query-vcf file.vcf.gz 1:1000-2000 <b>-c</b> NA001,NA002,NA003 query-vcf file.vcf.gz <b>-r</b> 1:1000-2000 <b>-f</b> '%CHROM:%POS\t%REF[\t%SAMPLE:%*=,]\n' query-vcf file.vcf.gz <b>-f</b> '[%GT\t]%LINE\n' query-vcf file.vcf.gz <b>-f</b> '%CHROM\t%POS\t%INFO/DP\t%FILTER\n'</dd>
</dl>
