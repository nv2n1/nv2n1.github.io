---
title: "fill-ref-md5(1)"
name: "fill-ref-md5"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fill-ref-md5/"
description: "fill-ref-md5 – computes MD5 sum of the reference sequence"
---

<p>fill-ref-md5 – computes MD5 sum of the reference sequence</p> <h2>SYNOPSIS</h2>
<pre><code>fill-ref-md5 [OPTIONS] in.vcf.gz out.vcf.gz</code></pre><h2>DESCRIPTION</h2>
<p>About: The script computes MD5 sum of the reference sequence and inserts</p>
<dl> 
 
<dd>'reference' and 'contig' tags into header as recommended by VCFv4.1. The VCF file must be compressed and tabix indexed, as it takes advantage of the lightning fast tabix reheader functionality.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--dictionary</b> &lt;file&gt;</dt> 
<dd>Where to read/write computed MD5s. Opened in append mode, existing records are not touched.</dd> 
<dt><b>-i</b>, <b>--info</b> &lt;AS:xx,SP:xx,TX:xx&gt;</dt> 
<dd>Optional info on reference assembly (AS), species (SP), taxonomy (TX)</dd> 
<dt><b>-r</b>, <b>--refseq</b> &lt;file&gt;</dt> 
<dd>The reference sequence in fasta format indexed by samtools faidx</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>fill-ref-md5 -i AS:NCBIM37,SP:&quot;Mus\ Musculus&quot; -r NCBIM37_um.fa</dt> 
<dd>-d NCBIM37_um.fa.dict in.vcf.gz out.vcf.gz</dd>
</dl>
