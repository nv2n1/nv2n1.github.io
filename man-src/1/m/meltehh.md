---
title: "meltEHH(1)"
name: "meltehh"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meltehh/"
description: "meltEHH"
---

<p><b>meltEHH</b></p> <h2>SYNOPSIS</h2>
<pre><code>meltEHH –target 0,1,2,3,4,5,6,7 –pos 10 –file my.phased.vcf –region chr1:1-1000 &gt; STDOUT 2&gt; STDERR</code></pre> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre> **meltEHH** provides the data to plot extended haplotype homozygosity
(EHH) curves and produces the data to generate the following plot:
&lt;img src=&quot;https://github.com/vcflib/vcflib/blob/master/examples/example-ehh.png?raw=true&quot; alt=&quot;&quot; width=400&gt;
     **meltEHH** provides the data to plot EHH curves.
Output : 4 columns :
     1. seqid
     2. position
     3. EHH
     4. ref or alt [0 == ref]
Params:
       required: t,target   &lt;STRING&gt;  A zero base comma separated list of target
                                     individuals corresponding to VCF columns
       required: r,region   &lt;STRING&gt;  A tabix compliant genomic range
                                     format: &quot;seqid:start-end&quot; or &quot;seqid&quot;
       required: f,file     &lt;STRING&gt;  Proper formatted and phased VCF.
       required: y,type     &lt;STRING&gt;  Genotype likelihood format: GT,PL,GL,GP
       required: p,position &lt;INT&gt;     Variant position to melt.
       optional: a,af       &lt;DOUBLE&gt;  Alternative alleles with frequencies less
                                     than [0.05] are skipped.
Type: statistics
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
