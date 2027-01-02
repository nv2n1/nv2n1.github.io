---
title: "vcf-concat(1)"
name: "vcf-concat"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-concat/"
description: "vcf-concat – concatenate VCF files"
---

<p>vcf-concat – concatenate VCF files</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-concat [OPTIONS] A.vcf.gz B.vcf.gz C.vcf.gz &gt; out.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: Convenience tool for concatenating VCF files. In the basic mode it does not</p>
<dl> 
 
<dd>do anything fancy except for a sanity check that all files have the same columns. When run with the <b>-s</b> option, it will perform a partial merge sort, looking at a limited number of open jobs simultaneously.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--files</b> &lt;file&gt;</dt> 
<dd>Read the list of files from a file.</dd> 
<dt><b>-s</b>, <b>--merge-sort</b> &lt;int&gt;</dt> 
<dd>Allow small overlaps in N consecutive files.</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl>
