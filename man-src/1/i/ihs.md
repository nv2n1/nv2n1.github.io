---
title: "iHS(1)"
name: "ihs"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ihs/"
description: "iHS"
---

<p><b>iHS</b></p> <h2>SYNOPSIS</h2>
<pre><code>iHS –target 0,1,2,3,4,5,6,7 –file my.phased.vcf –region chr1:1-1000 &gt; STDOUT 2&gt; STDERR</code></pre><h2>DESCRIPTION</h2>
<p><b>iHS</b> calculates the integrated haplotype score which measures the relative decay of extended haplotype homozygosity (EHH) for the reference and alternative alleles at a site (see: voight et al. 2006, Spiech &amp; Hernandez 2014).</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Our code is highly concordant with both implementations mentioned. However, we do not set an upper limit to the allele frequency.  **iHS** can be run without a genetic map, in which case the change in EHH is integrated over a constant.  Human genetic maps for GRCh36 and GRCh37 (hg18 &amp; hg19) can be found at: http://bochet.gcc.biostat.washington.edu/beagle/genetic_maps/ . **iHS** by default interpolates SNV positions to genetic position (you don't need a genetic position for every VCF entry in the map file).
**iHS** analyses requires normalization by allele frequency.  It is important that **iHS** is calculated over large regions so that the normalization does not down weight real signals.  For genome-wide runs it is recommended to run slightly overlapping windows and throwing out values that fail integration (columns 7 &amp; 8 in the output) and then removing duplicates by using the 'sort' and 'uniq' linux commands.  Normalization of the output is as simple as running 'normalize-**iHS**'.
     **iHS** calculates the integrated ratio of haplotype decay between the reference and non-reference allele.
Output : 4 columns :
     1. seqid
     2. position
     3. target allele frequency
     4. integrated EHH (alternative)
     5. integrated EHH (reference)
     6. **iHS** ln(iEHHalt/iEHHref)
     7. != 0 integration failure
     8. != 0 integration failure
Params:
       required: t,target  &lt;STRING&gt;  A zero base comma separated list of target
                                     individuals corresponding to VCF columns
       required: r,region  &lt;STRING&gt;  A tabix compliant genomic range
                                     format: &quot;seqid:start-end&quot; or &quot;seqid&quot;
       required: f,file    &lt;STRING&gt;  Proper formatted and phased VCF.
       required: y,type    &lt;STRING&gt;  Genotype likelihood format: GT,PL,GL,GP
       optional: a,af      &lt;DOUBLE&gt;  Alternative alleles with frquences less
                                     than [0.05] are skipped.
       optional: x,threads &lt;INT&gt;     Number of CPUS [1].
       recommended: g,gen &lt;STRING&gt;   A PLINK formatted map file.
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
