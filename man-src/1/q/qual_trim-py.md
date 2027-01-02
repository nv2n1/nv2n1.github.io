---
title: "qual_trim.py(1)"
name: "qual_trim-py"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qual_trim-py/"
description: "qual_trim.py – Perform quality trimming for single-end reads."
---

<p>qual_trim.py – Perform quality trimming for single-end reads.</p> <h2>DESCRIPTION</h2>
<p>usage: qual_trim.py [-h] [-b BASE] [-p PROB] [-q SCORE] [-l BP] [--illumina5]</p>
<dl> 
<dt>[--solexa]</dt> 
<dd>FASTQ</dd>
</dl>
<p>Perform quality trimming for single-end reads.</p> <h3>positional arguments:</h3>
<dl> 
<dt>FASTQ</dt> 
<dd>including stdin or compressed file {zip,gz,tar,bz}</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> BASE</dt> 
<dd>ASCII-encoded quality offset, e.g. 33 or 64 (default: 33)</dd> 
<dt><b>-p</b> PROB</dt> 
<dd>error probability cutoff (default: 0.1)</dd> 
<dt><b>-q</b> SCORE</dt> 
<dd>quality score cutoff (default: '-p 0.1')</dd> 
<dt><b>-l</b> BP</dt> 
<dd>minimum read length in bp (default: 16)</dd> 
<dt><b>--illumina5</b></dt> 
<dd>Illumina 1.5+ encoding marked with 'B'</dd> 
<dt><b>--solexa</b></dt> 
<dd>Solexa encoding</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
