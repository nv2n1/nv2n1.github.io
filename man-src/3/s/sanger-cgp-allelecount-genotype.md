---
title: "Sanger::CGP::AlleleCount::Genotype(3)"
name: "sanger-cgp-allelecount-genotype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sanger-cgp-allelecount-genotype/"
description: "Sanger::CGP::AlleleCount::Genotype – Perl interface to alleleCounter"
---

<p>Sanger::CGP::AlleleCount::Genotype – Perl interface to alleleCounter</p>
<dl> 
<dt>new</dt> 
<dd>Null constructor</dd> 
<dt>configure</dt> 
<dd>Set up the object for the current analysis.  <pre>  $genotype-&gt;configure('my.bam', $min_pbq, $min_mapq [, $fasta])
    </pre> </dd> 
<dt>_wrap_c_alleleCounter</dt> 
<dd>Generic function to generate allele counts from a chr\tpos\n formatted file (1-based) by calling the C version. <p>Calling function should provided an intermediate path for the output if data needs reformatting for SNP6 style loci input files.</p> </dd> 
<dt>get_full_snp6_profile</dt> 
<dd>Writes tab separated allelic counts and depth to specified FH Uses all snps defined in file used by ngs_cn (format slightly different)</dd> 
<dt>get_full_loci_profile</dt> 
<dd>Writes tab separated allelic counts and depth to specified FH Uses all loci defined in specified file</dd> 
<dt>gender_chk</dt> 
<dd>Writes the chromosome name for the Male sex chromosome as defined by loci file and 'Y/N' indicating presence of any of the SNPs. E.g.  <pre>  chrX  Y
    </pre> <p>or</p>  <pre>  X  N
    </pre> </dd>
</dl>
