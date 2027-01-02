---
title: "mason_methylation(1)"
name: "mason_methylation"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mason_methylation/"
description: "mason_methylation – Methylation Level Simulation"
---

<p>mason_methylation – Methylation Level Simulation</p> <h2>SYNOPSIS</h2>
<pre><code>mason_methylation [OPTIONS] -i IN.fa -o OUT.fa</code></pre><h2>DESCRIPTION</h2>
<p>Simulate methylation levels for <i>IN.fa</i> and write them to <i>OUT.fa</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Low verbosity.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Higher verbosity.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Highest verbosity.</dd> 
<dt><b>--seed</b> <i>UINT64</i></dt> 
<dd>Seed for RNG. Default: <i>0</i>.</dd> 
<dt><b>-i</b>, <b>--in</b> <i>INPUT_FILE</i></dt> 
<dd>Input FASTA file with genome. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-o</b>, <b>--out</b> <i>INPUT_FILE</i></dt> 
<dd>Input FASTA file with genome. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h3>Methylation Level Simulation:</h3>
<dl> 
<dt><b>--methylation-levels</b></dt> 
<dd>Enable methylation level simulation.</dd> 
<dt><b>--meth-cg-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CpG loci. In range [0..1]. Default: <i>0.6</i>.</dd> 
<dt><b>--meth-cg-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CpG loci. In range [0..1]. Default: <i>0.03</i>.</dd> 
<dt><b>--meth-chg-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CHG loci. In range [0..1]. Default: <i>0.08</i>.</dd> 
<dt><b>--meth-chg-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CHG loci. In range [0..1]. Default: <i>0.008</i>.</dd> 
<dt><b>--meth-chh-mu</b> <i>DOUBLE</i></dt> 
<dd>Median of beta distribution for methylation level of CHH loci. In range [0..1]. Default: <i>0.05</i>.</dd> 
<dt><b>--meth-chh-sigma</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of beta distribution for methylation level of CHH loci. In range [0..1]. Default: <i>0.005</i>.</dd>
</dl>
