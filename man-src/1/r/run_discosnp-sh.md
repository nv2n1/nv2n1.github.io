---
title: "run_discoSnp++.sh(1)"
name: "run_discosnp-sh"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_discosnp-sh/"
description: "run_discoSnp++.sh – pipelining kissnp2 and kissreads for calling SNPs and small indels from NGS reads without the need of a reference genome"
---

<p>run_discoSnp++.sh – pipelining kissnp2 and kissreads for calling SNPs and small indels from NGS reads without the need of a reference genome</p> <h2>SYNOPSIS</h2>
<pre><code>run_discoSnp++.sh -r read_file_of_files [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>run_discoSnp++.sh, a pipelining kissnp2 and kissreads for calling SNPs and small indels from NGS reads without the need of a reference genome Version 2.3.X</p>
<dl> 
 
<dd>MANDATORY:</dd>
</dl>
<dl> 
<dt><b>-r</b> read_file_of_files</dt> 
<dd>Example: <b>-r</b> bank.fof with bank.fof containing the two lines</dd> 
<dt>data_sample/reads_sequence1.fasta</dt> 
<dd>data_sample/reads_sequence2.fasta.gz</dd>
<dd>DISCOSNP++ OPTIONS:</dd> 
 
<dd><b>-g</b>: reuse a previously created graph (.h5 file) with same prefix and same k and c parameters. <b>-b</b> value.</dd></dl>
<dl> 
<dt>0: forbid variants for which any of the two paths is branching (high precision, lowers the recall in complex genomes). Default value</dt> 
<dd>1: (smart branching) forbid SNPs for which the two paths are branching (e.g. the two paths can be created either with a 'A' or a 'C' at the same position 2: No limitation on branching (lowers the precision, high recall)</dd>
<dd><b>-s</b> value. In b2 mode only: maximal number of symmetrical croasroads traversed while trying to close a bubble. Default: no limit <b>-D</b> value. discoSnp++ will search for deletions of size from 1 to D included. Default=100 <b>-a</b> value. Maximal size of ambiguity of INDELs. INDELS whose ambiguity is higher than this value are not output [default '20'] <b>-P</b> value. discoSnp++ will search up to P SNPs in a unique bubble. Default=1 <b>-p</b> prefix. All out files will start with this prefix. Default=&quot;discoRes&quot; <b>-l</b>: remove low complexity bubbles <b>-k</b> value. Set the length of used kmers. Must fit the compiled value. Default=31 <b>-t</b>: extend found polymorphisms with unitigs - Forced usage when using discoSnpRad <b>-T</b>: extend found polymorphisms with contigs <b>-c</b> value. Set the minimal coverage per read set: Used by kissnp2 (don't use kmers with lower coverage) and kissreads (read coherency threshold). This coverage can be automatically detected per read set or specified per read set, see the documentation. Default=auto <b>-C</b> value. Set the maximal coverage for each read set: Used by kissnp2 (don't use kmers with higher coverage). Default=2^31-1 <b>-d</b> value. Set the number of authorized substitutions used while mapping reads on found SNPs (kissreads). Default=1 <b>-n</b>: do not compute the genotypes <b>-u</b>: max number of used threads <b>-v</b>: verbose 0 (avoids progress output) or 1 (enables progress output) <b>--</b> default=1.</dd> 
 
<dd>REFERENCE GENOME AND/OR VCF CREATION OPTIONS</dd> 
 
<dd><b>-G</b>: reference genome file (fasta, fastq, gzipped or nor). In absence of this file the VCF created by VCF_creator won't contain mapping related results. <b>-R</b>: use the reference file also in the variant calling, not only for mapping results <b>-B</b>: bwa path. e.g. <i>/home/me/my_programs/bwa-0.7</i>.12/ (note that bwa must be pre-compiled)</dd> 
 
<dd>Optional unless option <b>-G</b> used and bwa is not in the binary path.</dd></dl>
<dl> 
<dt><b>-M</b>: Maximal number of mapping errors during BWA mapping phase.</dt> 
<dd>Useless unless mapping on reference genome is required (option <b>-G</b>). Default=4.</dd>
<dd><b>-h</b>: Prints this message and exist <b>-e</b>: map SNP predictions on reference genome with their extensions. - Forced usage when using discoSnpRad</dd></dl>
<p>Any further question: read the readme file or contact us via the Biostar forum: https://www.biostars.org/t/discosnp/</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
