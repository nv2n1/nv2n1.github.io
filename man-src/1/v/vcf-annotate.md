---
title: "vcf-annotate(1)"
name: "vcf-annotate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-annotate/"
description: "vcf-annotate – annotate VCF file, add filters or custom annotations"
---

<p>vcf-annotate – annotate VCF file, add filters or custom annotations</p> <h2>SYNOPSIS</h2>
<pre><code>cat in.vcf | vcf-annotate [OPTIONS] &gt; out.vcf</code></pre><h2>DESCRIPTION</h2>
<p>About: Annotates VCF file, adding filters or custom annotations. Requires tabix indexed file with annotations.</p>
<dl> 
 
<dd>Currently annotates only the INFO column, but it will be extended on demand.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--annotations</b> &lt;file.gz&gt;</dt> 
<dd>The tabix indexed file with the annotations: CHR\tFROM[\tTO][\tVALUE]+.</dd> 
<dt><b>-c</b>, <b>--columns</b> &lt;list&gt;</dt> 
<dd>The list of columns in the annotation file, e.g. CHROM,FROM,TO,-,INFO/STR,INFO/GN. The dash in this example indicates that the third column should be ignored. If TO is not present, it is assumed that TO equals to FROM.</dd> 
<dt><b>-d</b>, <b>--description</b> &lt;file|string&gt;</dt> 
<dd>Header annotation, e.g. key=INFO,ID=HM2,Number=0,Type=Flag,Description='HapMap2 membership'. The descriptions can be read from a file, one annotation per line.</dd> 
<dt><b>-f</b>, <b>--filter</b> &lt;list&gt;</dt> 
<dd>Apply filters, list is in the format flt1=value/flt2/flt3=value/etc.</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h3>Filters:</h3>
<dl> 
<dt>+</dt> 
<dd>Apply all filters with default values (can be overridden, see the example below).</dd> 
<dt><b>-X</b></dt> 
<dd>Exclude the filter X</dd> 
<dt>1, StrandBias</dt> 
<dd>FLOAT Min P-value for strand bias (given PV4) [0.0001]</dd> 
<dt>2, BaseQualBias</dt> 
<dd>FLOAT Min P-value for baseQ bias [1e-100]</dd> 
<dt>3, MapQualBias</dt> 
<dd>FLOAT Min P-value for mapQ bias [0]</dd> 
<dt>4, EndDistBias</dt> 
<dd>FLOAT Min P-value for end distance bias [0.0001]</dd> 
<dt>a, MinAB</dt> 
<dd>INT Minimum number of alternate bases [2]</dd> 
<dt>c, SnpCluster</dt> 
<dd>INT1,INT2 Filters clusters of 'INT1' or more SNPs within a run of 'INT2' bases []</dd> 
<dt>D, MaxDP</dt> 
<dd>INT Maximum read depth [10000000]</dd> 
<dt>d, MinDP</dt> 
<dd>INT Minimum read depth [2]</dd> 
<dt>q, MinMQ</dt> 
<dd>INT Minimum RMS mapping quality for SNPs [10]</dd> 
<dt>Q, Qual</dt> 
<dd>INT Minimum value of the QUAL field [10]</dd> 
<dt>r, RefN</dt> 
<dd>Reference base is N []</dd> 
<dt>W, GapWin</dt> 
<dd>INT Window size for filtering adjacent gaps [10]</dd> 
<dt>w, SnpGap</dt> 
<dd>INT SNP within INT bp around a gap to be filtered [10]</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>zcat in.vcf.gz | vcf-annotate <b>-a</b> annotations.gz <b>-d</b> descriptions.txt | bgzip <b>-c</b> &gt;out.vcf.gz zcat in.vcf.gz | vcf-annotate <b>-f</b> +/-a/c=3,10/q=3/d=5/-D <b>-a</b> annotations.gz <b>-d</b> descriptions.txt | bgzip <b>-c</b> &gt;out.vcf.gz</dd>
</dl> <h3>Where descriptions.txt contains:</h3>
<dl> 
 
<dd>key=INFO,ID=GN,Number=1,Type=String,Description='Gene Name' key=INFO,ID=STR,Number=1,Type=Integer,Description='Strand'</dd>
</dl>
