---
title: "vcf-subset(1)"
name: "vcf-subset"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-subset/"
description: "vcf-subset – create subset of VCF file"
---

<p>vcf-subset – create subset of VCF file</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-subset [OPTIONS] in.vcf.gz &gt; out.vcf</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--columns</b> &lt;string&gt;</dt> 
<dd>File or comma-separated list of columns to keep in the vcf file. If file, one column per row</dd> 
<dt><b>-e</b>, <b>--exclude-ref</b></dt> 
<dd>Exclude rows not containing variants.</dd> 
<dt><b>-p</b>, <b>--private</b></dt> 
<dd>Print only rows where only the subset columns carry an alternate allele.</dd> 
<dt><b>-r</b>, <b>--replace-with-ref</b></dt> 
<dd>Replace the excluded types with reference allele instead of dot.</dd> 
<dt><b>-t</b>, <b>--type</b> &lt;list&gt;</dt> 
<dd>Comma-separated list of variant types to include: SNPs,indels.</dd> 
<dt><b>-u</b>, <b>--keep-uncalled</b></dt> 
<dd>Do not exclude rows without calls.</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>cat in.vcf | vcf-subset <b>-r</b> <b>-t</b> indels <b>-e</b> <b>-c</b> SAMPLE1 &gt; out.vcf</dd>
</dl>
