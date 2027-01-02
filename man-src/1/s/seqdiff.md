---
title: "seqdiff(1)"
name: "seqdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seqdiff/"
description: "seqdiff – <short_description>"
---

<p>seqdiff – &lt;short_description&gt;</p> <h2>DESCRIPTION</h2>
<p>seqdiff - a bioinformatics tool for comparing sequences in two files</p>
<p>(Written by bct - 2013) Usage: seqdiff <b>-1</b> &lt;first input fasta/fastq file&gt; <b>-2</b> &lt;second fasta/fastq file&gt;</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-1</b>, <b>--first</b>,</dt> 
<dd>First sequence file (required)</dd> 
<dt><b>-2</b>, <b>--second</b>,</dt> 
<dd>Second sequence file (required)</dd> 
<dt><b>-a</b>, <b>--a_output</b>,</dt> 
<dd>File name for uniques from first file</dd> 
<dt><b>-b</b>, <b>--b_output</b>,</dt> 
<dd>File name for uniques from second file</dd> 
<dt><b>-c</b>, <b>--c_output</b>,</dt> 
<dd>File name for common entries</dd> 
<dt><b>-d</b>, <b>--headers</b>,</dt> 
<dd>Compare headers instead of sequences (default: false)</dd>
</dl>
<p><b>-s</b>, <b>--summary</b>, Just show summary stats? (default: false)</p>
<dl> 
<dt><b>-h</b>, <b>--help</b>,</dt> 
<dd>Display this help and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b>,</dt> 
<dd>Print extra details during the run</dd> 
<dt><b>--version</b>,</dt> 
<dd>Output version information and exit</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
