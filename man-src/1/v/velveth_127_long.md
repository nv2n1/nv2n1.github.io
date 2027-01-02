---
title: "velveth_127_long(1)"
name: "velveth_127_long"
section: "1"
letter: "v"
url: "/docs/linux/man/1-velveth_127_long/"
description: "velveth_127_long – simple hashing program (MAXKMERLENGTH = 127, LONGSEQUENCES)"
---

<p>velveth_127_long – simple hashing program (MAXKMERLENGTH = 127, LONGSEQUENCES)</p> <h2>DESCRIPTION</h2>
<p>velveth - simple hashing program Version 1.2.09</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-strand_specific</b></dt> 
<dd>: for strand specific transcriptome sequencing data (default: off)</dd> 
<dt><b>-reuse_Sequences</b></dt> 
<dd>: reuse Sequences file (or link) already in directory (no need to provide original filenames in this case (default: off)</dd> 
<dt><b>-reuse_binary</b></dt> 
<dd>: reuse binary sequences file (or link) already in directory (no need to provide original filenames in this case (default: off)</dd> 
<dt><b>-noHash</b></dt> 
<dd>: simply prepare Sequences file, do not hash reads or prepare Roadmaps file (default: off)</dd> 
<dt><b>-create_binary</b></dt> 
<dd>: create binary CnyUnifiedSeq file (default: off)</dd>
</dl>
<p>Synopsis:</p> <h3>- Short single end reads:</h3>
<dl> 
 
<dd>velveth Assem 29 <b>-short</b> <b>-fastq</b> s_1_sequence.txt</dd>
</dl> <h3>- Paired-end short reads (remember to interleave paired reads):</h3>
<dl> 
 
<dd>velveth Assem 31 <b>-shortPaired</b> <b>-fasta</b> interleaved.fna</dd>
</dl>
<p>- Paired-end short reads (using separate files for the paired reads)</p>
<dl> 
 
<dd>velveth Assem 31 <b>-shortPaired</b> <b>-fasta</b> <b>-separate</b> left.fa right.fa</dd>
</dl> <h3>- Two channels and some long reads:</h3>
<dl> 
 
<dd>velveth Assem 43 <b>-short</b> <b>-fastq</b> unmapped.fna <b>-longPaired</b> <b>-fasta</b> SangerReads.fasta</dd>
</dl> <h3>- Three channels:</h3>
<dl> 
 
<dd>velveth Assem 35 <b>-shortPaired</b> <b>-fasta</b> pe_lib1.fasta <b>-shortPaired2</b> pe_lib2.fasta <b>-short3</b> se_lib1.fa</dd>
</dl> <h3>Output:</h3>
<dl> 
 
<dd>directory/Roadmaps directory/Sequences</dd> 
 
<dd>[Both files are picked up by graph, so please leave them there]</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2007, 2008 Daniel Zerbino (zerbino@ebi.ac.uk) <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>Compilation settings: CATEGORIES = 2 MAXKMERLENGTH = 127 OPENMP LONGSEQUENCES</p>
<p>Usage: ./velveth directory hash_length {[-file_format][-read_type][-separate|-interleaved] filename1 [filename2 ...]} {...} [options]</p>
<dl> 
<dt>directory</dt> 
<dd>: directory name for output files</dd> 
<dt>hash_length</dt> 
<dd>: EITHER an odd integer (if even, it will be decremented) &lt;= 127 (if above, will be reduced) : OR: m,M,s where m and M are odd integers (if not, they will be decremented) with m &lt; M &lt;= 127 (if above, will be reduced)</dd>
<dd>and s is a step (even number). Velvet will then hash from k=m to k=M with a step of s</dd></dl>
<dl> 
<dt>filename</dt> 
<dd>: path to sequence file or - for standard input</dd>
</dl> <h3>File format options:</h3>
<p><b>-fasta</b> <b>-fastq</b> <b>-raw</b> <b>-fasta</b>.gz <b>-fastq</b>.gz <b>-raw</b>.gz <b>-sam</b> <b>-bam</b> <b>-fmtAuto</b></p>
<dl> 
 
<dd>(Note: <b>-fmtAuto</b> will detect fasta or fastq, and will try the following programs for decompression : gunzip, pbunzip2, bunzip2</dd>
</dl> <h3>File layout options for paired reads (only for fasta and fastq formats):</h3>
<dl> 
<dt><b>-interleaved</b></dt> 
<dd>: File contains paired reads interleaved in the one file (default)</dd> 
<dt><b>-separate</b></dt> 
<dd>: Read 2 separate files for paired reads</dd>
</dl> <h3>Read type options:</h3>
<p><b>-short</b> <b>-shortPaired</b></p>
<p><b>-short2</b> <b>-shortPaired2</b></p>
<p><b>-long</b> <b>-longPaired</b></p>
<p><b>-reference</b></p>
