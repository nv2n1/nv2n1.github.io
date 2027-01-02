---
title: "vcf-merge(1)"
name: "vcf-merge"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-merge/"
description: "vcf-merge – merge the bgzipped and tabix indexed VCF files"
---

<p>vcf-merge – merge the bgzipped and tabix indexed VCF files</p> <h2>SYNOPSIS</h2>
<pre><code>merge-vcf [OPTIONS] file1.vcf file2.vcf.gz ... &gt; out.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: Merge the bgzipped and tabix indexed VCF files. (E.g. bgzip file.vcf; tabix <b>-p</b> vcf file.vcf.gz)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--chromosomes</b> &lt;list|file&gt;</dt> 
<dd>Same as <b>-r</b>, left for backward compatibility. Please do not use as it will be dropped in the future.</dd> 
<dt><b>-d</b>, <b>--remove-duplicates</b></dt> 
<dd>If there should be two consecutive rows with the same chr:pos, print only the first one.</dd> 
<dt><b>-H</b>, <b>--vcf-header</b> &lt;file&gt;</dt> 
<dd>Use the VCF header</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd> 
<dt><b>-r</b>, <b>--regions</b> &lt;list|file&gt;</dt> 
<dd>Do only the given regions (comma-separated list or one region per line in a file).</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Try to be a bit more silent, no warnings about duplicate lines.</dd>
</dl>
