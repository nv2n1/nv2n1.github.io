---
title: "pullseq(1)"
name: "pullseq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pullseq/"
description: "pullseq – <short_description>"
---

<p>pullseq – &lt;short_description&gt;</p> <h2>DESCRIPTION</h2>
<p>pullseq - a bioinformatics tool for manipulating fasta and fastq files</p>
<p>Version: 1.0.2 Name lookup method: UTHASH (Written by bct - copyright 2012-2015)</p> <h3>Usage:</h3>
<dl> 
 
<dd>pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-n</b> &lt;header names to select&gt;</dd> 
 
<dd>pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-m</b> &lt;minimum sequence length&gt;</dd> 
 
<dd>pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-g</b> &lt;regex name to match&gt;</dd> 
 
<dd>pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-m</b> &lt;minimum sequence length&gt; <b>-a</b> &lt;max sequence length&gt;</dd> 
 
<dd>pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-t</b></dd> 
 
<dd>cat &lt;names to select from STDIN&gt; | pullseq <b>-i</b> &lt;input fasta/fastq file&gt; <b>-N</b></dd> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--input</b>,</dt> 
<dd>Input fasta/fastq file (required)</dd> 
<dt><b>-n</b>, <b>--names</b>,</dt> 
<dd>File of header id names to search for</dd>
</dl>
<p><b>-N</b>, <b>--names_stdin</b>, Use STDIN for header id names</p>
<dl> 
<dt><b>-g</b>, <b>--regex</b>,</dt> 
<dd>Regular expression to match (PERL compatible; always case-insensitive)</dd> 
<dt><b>-m</b>, <b>--min</b>,</dt> 
<dd>Minimum sequence length</dd> 
<dt><b>-a</b>, <b>--max</b>,</dt> 
<dd>Maximum sequence length</dd> 
<dt><b>-l</b>, <b>--length</b>,</dt> 
<dd>Sequence characters per line (default 50)</dd> 
<dt><b>-c</b>, <b>--convert</b>,</dt> 
<dd>Convert input to fastq/fasta (e.g. if input is fastq, output will be fasta)</dd> 
<dt><b>-q</b>, <b>--quality</b>,</dt> 
<dd>ASCII code to use for fasta-&gt;fastq quality conversions</dd> 
<dt><b>-e</b>, <b>--excluded</b>,</dt> 
<dd>Exclude the header id names in the list (<b>-n</b>)</dd> 
<dt><b>-t</b>, <b>--count</b>,</dt> 
<dd>Just count the possible output, but don't write it</dd> 
<dt><b>-h</b>, <b>--help</b>,</dt> 
<dd>Display this help and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b>,</dt> 
<dd>Print extra details during the run</dd> 
<dt><b>--version</b>,</dt> 
<dd>Output version information and exit</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
