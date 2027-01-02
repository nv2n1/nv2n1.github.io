---
title: "exactSNP(1)"
name: "exactsnp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exactsnp/"
description: "exactSNP – toolkit for processing next-gen sequencing data"
---

<p>exactSNP – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>Version 2.0.4</p>
<p>Usage:</p>
<dl> 
 
<dd>./exactSNP [options] <b>-i</b> input <b>-g</b> reference_genome <b>-o</b> output</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-i</b> &lt;file&gt;</dt> 
<dd>Specify name of an input file including read mapping results. The</dd>
<dd>[-b if BAM] format of input file can be SAM or BAM (<b>-b</b> needs to be specified</dd> 
 
<dd>if a BAM file is provided).</dd></dl>
<dl> 
<dt><b>-g</b> &lt;file&gt;</dt> 
<dd>Specify name of the file including all reference sequences. Only one single FASTA format file should be provided.</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>Specify name of the output file. This program outputs a VCF format file that includes discovered SNPs.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-a</b> &lt;file&gt;</dt> 
<dd>Provide a set of annotated SNPs (e.g. SNPs included in the dbSNP database). The supplied file should be in VCF format (gzipped file is accepted). Providing known SNPs to the program should improve its SNP calling performance. Note that the provided SNPs may or may not be called.</dd> 
<dt><b>-b</b></dt> 
<dd>Indicate the input file provided via <b>-i</b> is in BAM format.</dd> 
<dt><b>-Q</b> &lt;int&gt;</dt> 
<dd>Specify the q-value cutoff for SNP calling at sequencing depth of 50X. 12 by default. The corresponding p-value cutoff is 10^(<b>-1</b>*Q). Note that this program automatically adjusts the q-value cutoff according to the sequencing depth at each chromosomal location.</dd>
</dl>
<p><b>-f</b> &lt;float&gt; Specify the minimum fraction of mis-matched bases a SNP-containing</p>
<dl> 
 
<dd>location must have. Its value must between 0 and 1. 0 by default.</dd>
</dl>
<dl> 
<dt><b>-n</b> &lt;int&gt;</dt> 
<dd>Specify the minimum number of mis-matched bases a SNP-containing location must have. 1 by default.</dd> 
<dt><b>-r</b> &lt;int&gt;</dt> 
<dd>Specify the minimum number of mapped reads a SNP-containing location must have (ie. the minimum coverage). 1 by default.</dd> 
<dt><b>-x</b> &lt;int&gt;</dt> 
<dd>Specify the maximum depth a SNP location is allowed to have. 1,000,000 reads by default. This option is useful for removing PCR artefacts.</dd> 
<dt><b>-s</b> &lt;int&gt;</dt> 
<dd>Specify the minimum base quality scores (Phred scores) read bases must satisfy to be used for SNP calling. 13 by default. Read bases with quality scores less than 13 will be excluded from the analysis.</dd> 
<dt><b>-t</b> &lt;int&gt;</dt> 
<dd>Specify the number of bases trimmed off from each end of the read. 3 by default.</dd> 
<dt><b>-T</b> &lt;int&gt;</dt> 
<dd>Specify the number of threads. 1 by default.</dd> 
<dt><b>-v</b></dt> 
<dd>output version of the program.</dd> 
<dt><b>-C</b> &lt;path&gt;</dt> 
<dd>Specify the path to save the temporary files.</dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd>./exactSNP <b>-i</b> my-alignment.sam <b>-g</b> mm10.fa <b>-o</b> my-SNPs.txt</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
