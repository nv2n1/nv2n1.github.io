---
title: "art_profiler_illumina(1)"
name: "art_profiler_illumina"
section: "1"
letter: "a"
url: "/docs/linux/man/1-art_profiler_illumina/"
description: "art_profiler_illumina – program for generating empirical 454 read profiles"
---

<p>art_profiler_illumina – program for generating empirical 454 read profiles</p> <h2>DESCRIPTION</h2>
<p>This tool is to create an illumina read quality profile from multiple fastq or gzipped fastq files</p> <h2>USAGE</h2>
<p><b>art_profiler_illumina</b> out_profile_name input_fastq_dir [fastq_filename_extension (default: fq)]</p> <h2>OPTIONS</h2>
<dl> 
<dt>out_profile_name:</dt> 
<dd>the name of read quality profile</dd> 
<dt>input_fastq_dir:</dt> 
<dd>the directory of input fastq or zipped fastq files</dd>
<dd>fastq_filename_extension: fastq or gzipped fastq filename extension (default: fq)</dd></dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1) create hiseq2k profiles from all *.fq.gz in the directory fastq_dat_dir</dt> 

<dd>art_profiler_illumina hiseq2k fastq_dat_dir fq.gz</dd></dl>
<dl> 
<dt>2) create miseq2500 profiles from all *.fq in the directory fastq_dat_dir</dt> 

<dd>art_profiler_illumina miseq250 fastq_dat_dir fq</dd></dl>
<dl> 
<dt>3) create hiseq1k profiles from all *.fq in the directory fastq_dat_dir</dt> 

<dd>art_profiler_illumina hiseq1k fastq_dat_dir</dd></dl>
<p>NOTES: For paired-end fastq files, e.g., *.fq or *.fq.gz, the filenames of the 1st reads must be *_1.fq/*_1.fq.gz, or *.1.fq/*.1.fq.gz and those of the 2nd reads must be *_2.fq./*_2.fq.gz, or *.2.fq or *.2.fq.gz</p> <h2>AUTHOR</h2>
<p>This program was written by Weichun Huang &lt;whduke@gmail.com&gt;</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
