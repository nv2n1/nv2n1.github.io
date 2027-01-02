---
title: "to_fasta.py(1)"
name: "to_fasta-py"
section: "1"
letter: "t"
url: "/docs/linux/man/1-to_fasta-py/"
description: "to_fasta.py – Remove adapters and collapse reads from FASTQ to FASTA"
---

<p>to_fasta.py – Remove adapters and collapse reads from FASTQ to FASTA</p> <h2>DESCRIPTION</h2>
<p>usage: to_fasta.py [-h] [-3 SEQ] [-5 SEQ] [--trim-5p BP] [--trim-3p BP]</p>
<dl> 
 
<dd>[--seed-5p BP] [--seed-3p BP] [-m BP] [-x BP] [-s] [-B] [-a] FASTQ</dd>
</dl>
<p>Remove adapters and collapse reads from FASTQ to FASTA</p> <h3>positional arguments:</h3>
<dl> 
<dt>FASTQ</dt> 
<dd>including stdin or compressed file {zip,gz,tar,bz}</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-3</b> SEQ</dt> 
<dd>3'adapter sequence</dd> 
<dt><b>-5</b> SEQ</dt> 
<dd>5'adapter sequence</dd> 
<dt><b>--trim-5p</b> BP</dt> 
<dd>trim specified number of bases from 5'ends</dd> 
<dt><b>--trim-3p</b> BP</dt> 
<dd>trim specified number of bases from 3'ends</dd> 
<dt><b>--seed-5p</b> BP</dt> 
<dd>5' adapter match length in bp (default: 7)</dd> 
<dt><b>--seed-3p</b> BP</dt> 
<dd>3' adapter match length in bp (default: 7)</dd> 
<dt><b>-m</b> BP</dt> 
<dd>minimum read length in bp (default: 16)</dd> 
<dt><b>-x</b> BP</dt> 
<dd>maximum read length in bp (default: 36)</dd> 
<dt><b>-s</b></dt> 
<dd>sensitive adapter search with 1 mismatch (default: off)</dd> 
<dt><b>-B</b></dt> 
<dd>only print the reads with both 5' and 3' adapter matches</dd> 
<dt><b>-a</b></dt> 
<dd>print all reads with and without adapter matches if the reads are in the range specified with '-m' and '-x'</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
