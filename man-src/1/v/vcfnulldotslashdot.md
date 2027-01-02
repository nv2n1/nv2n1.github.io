---
title: "vcfnulldotslashdot(1)"
name: "vcfnulldotslashdot"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfnulldotslashdot/"
description: "vcfnulldotslashdot converts single dots to ./."
---

<p>vcfnulldotslashdot converts single dots to ./.</p>
<p>This is useful for some downstream analysis tools.</p> <h2>SYNOPSIS</h2>
<pre><code>vcf2tsv &lt; file</code></pre><h2>DESCRIPTION</h2>
<p>vcfnulldotslashdot converts single dots to ./.</p>
<p>This is useful for some downstream analysis tools.</p> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>EXAMPLES</h2>
<p>vcf2tsv converts a VCF to VCF</p>
<dl> 
 
<dd> <pre>&gt;&gt;&gt; cat(&quot;../scripts/vcfnulldotslashdot data/issue_307_vcfnulldotslashdot.vcf&quot;)
##fileformat=VCFv4.1
##fileDate=20210209
##source=freeBayes v0.9.21
##reference=ahy.fa
##phasing=none
##filter=&quot;TYPE = snp &amp; QUAL &gt; 30 &amp; AF &gt; 0.05 &amp; AF &lt; 0.95 genotypes filtered with: GQ &gt; 20&quot;
##INFO=&lt;ID=AC,Number=A,Type=Integer,Description=&quot;Total number of alternate alleles in called genotypes&quot;&gt;
##INFO=&lt;ID=AF,Number=A,Type=Float,Description=&quot;Estimated allele frequency in the range (0,1]&quot;&gt;
##INFO=&lt;ID=TYPE,Number=A,Type=String,Description=&quot;The type of allele, either snp, mnp, ins, del, or complex.&quot;&gt;
##INFO=&lt;ID=LEN,Number=A,Type=Integer,Description=&quot;allele length&quot;&gt;
##FORMAT=&lt;ID=GT,Number=1,Type=String,Description=&quot;Genotype&quot;&gt;
#CHROM  POS ID  REF ALT QUAL    FILTER  INFO    FORMAT  rab-field.AH13
contig71493_103113  50  .   G   A   79.0603 .   AC=5;AF=0.078125;LEN=1;TYPE=snp GT  ./.:0,0,0
    </pre> </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright 2021 (C) Erik Garrison and vcflib contributors. MIT licensed.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and other vcflib contributors.</p>
