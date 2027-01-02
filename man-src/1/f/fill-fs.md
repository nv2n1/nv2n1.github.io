---
title: "fill-fs(1)"
name: "fill-fs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fill-fs/"
description: "fill-fs – Annotate VCF with flanking sequence"
---

<p>fill-fs – Annotate VCF with flanking sequence</p> <h2>SYNOPSIS</h2>
<pre><code>fill-fs [OPTIONS] file.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: Annotate VCF with flanking sequence (INFO/FS tag)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bed-mask</b> &lt;file&gt;</dt> 
<dd>Regions to mask (tabix indexed), multiple files can be given</dd> 
<dt><b>-c</b>, <b>--cluster</b> &lt;int&gt;</dt> 
<dd>Do self-masking of clustered variants within this range.</dd> 
<dt><b>-l</b>, <b>--length</b> &lt;int&gt;</dt> 
<dd>Flanking sequence length [100]</dd> 
<dt><b>-m</b>, <b>--mask-char</b> &lt;char|lc&gt;</dt> 
<dd>The character to use or &quot;lc&quot; for lowercase. This option must precede <b>-b</b>, <b>-v</b> or <b>-c</b> in order to take effect. With multiple files works</dd>
<dd>as a switch on the command line, see the example below [N]</dd></dl>
<dl> 
<dt><b>-r</b>, <b>--refseq</b> &lt;file&gt;</dt> 
<dd>The reference sequence.</dd> 
<dt><b>-v</b>, <b>--vcf-mask</b> &lt;file&gt;</dt> 
<dd>Mask known variants in the flanking sequence, multiple files can be given (tabix indexed)</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd># Mask variants from the VCF file with N's and use lowercase for the bed file regions fill-fs file.vcf <b>-v</b> mask.vcf <b>-m</b> lc <b>-b</b> mask.bed</dd>
</dl>
