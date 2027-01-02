---
title: "vcf-compare(1)"
name: "vcf-compare"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-compare/"
description: "vcf-compare – compare bgzipped and tabix indexed VCF files"
---

<p>vcf-compare – compare bgzipped and tabix indexed VCF files</p> <h2>SYNOPSIS</h2>
<pre><code>compare-vcf [OPTIONS] file1.vcf file2.vcf ...</code></pre><h2>DESCRIPTION</h2>
<p>About: Compare bgzipped and tabix indexed VCF files. (E.g. bgzip file.vcf; tabix <b>-p</b> vcf file.vcf.gz)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--chromosomes</b> &lt;list|file&gt;</dt> 
<dd>Same as <b>-r</b>, left for backward compatibility. Please do not use as it will be dropped in the future.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Debugging information. Giving the option multiple times increases verbosity</dd> 
<dt><b>-H</b>, <b>--cmp-haplotypes</b></dt> 
<dd>Compare haplotypes, not only positions</dd> 
<dt><b>-m</b>, <b>--name-mapping</b> &lt;list|file&gt;</dt> 
<dd>Use with <b>-H</b> when comparing files with differing column names. The argument to this options is a comma-separated list or one mapping per line in a file. The names are colon separated and must appear in the same order as the files on the command line.</dd> 
<dt><b>-R</b>, <b>--refseq</b> &lt;file&gt;</dt> 
<dd>Compare the actual sequence, not just positions. Use with <b>-w</b> to compare indels.</dd> 
<dt><b>-r</b>, <b>--regions</b> &lt;list|file&gt;</dt> 
<dd>Process the given regions (comma-separated list or one region per line in a file).</dd> 
<dt><b>-s</b>, <b>--samples</b> &lt;list&gt;</dt> 
<dd>Process only the listed samples. Excluding unwanted samples may increase performance considerably.</dd> 
<dt><b>-w</b>, <b>--win</b> &lt;int&gt;</dt> 
<dd>In repetitive sequences, the same indel can be called at different positions. Consider records this far apart as matching (be it a SNP or an indel).</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl>
