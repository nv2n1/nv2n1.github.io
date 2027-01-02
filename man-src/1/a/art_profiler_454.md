---
title: "art_profiler_454(1)"
name: "art_profiler_454"
section: "1"
letter: "a"
url: "/docs/linux/man/1-art_profiler_454/"
description: "art_profiler_454 – create an illumina read quality profile from multiple fastq or gzipped fastq files"
---

<p>art_profiler_454 – create an illumina read quality profile from multiple fastq or gzipped fastq files</p> <h2>DESCRIPTION</h2>
<p>art_profiler_454 is a program for generating empirical 454 read profiles for ART 454 simulator from 454 read data files</p> <h2>USAGE</h2>
<p><b>art_profiler_454</b> input_fastq_files_dir output_profile_dir [fastq_filename_extension]</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>/usr/bin/art_profiler_454 454_dat_dir 454_profile_dir</dd> 
 
<dd>/usr/bin/art_profiler_454 454_dat_dir 454_profile_dir fastq</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>1)the default filename extension for fastq files is fq</dt> 
 
<dt>2)the program can read gzipped fastq data files with filename extension fq.gz</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
