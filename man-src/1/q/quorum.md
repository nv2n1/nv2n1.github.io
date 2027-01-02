---
title: "quorum(1)"
name: "quorum"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quorum/"
description: "quorum – run quorum error corrector on fastq file"
---

<p>quorum – run quorum error corrector on fastq file</p> <h2>DESCRIPTION</h2>
<p><b>quorum</b> [options] &lt;fastq&gt; [fastq]</p> <h2>DESCRIPTION</h2>
<p>Run the quorum error corrector on the given fastq file. If the <b>--paired-files</b> switch is given, quorum expect an even number of files on the command line, each pair files containing pair end reads. The output will be two files (&lt;prefix&gt;_1.fa and &lt;prefix&gt;_2.fa) containing error corrected pair end reads.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--size</b></dt> 
<dd>Mer database size (default 200M)</dd> 
<dt><b>-t</b>, <b>--threads</b></dt> 
<dd>Number of threads (default number of cpus)</dd> 
<dt><b>-p</b>, <b>--prefix</b></dt> 
<dd>Output prefix (default quorum_corrected)</dd> 
<dt><b>-k</b>, <b>--kmer-len</b></dt> 
<dd>Kmer length (default 24)</dd> 
<dt><b>-q</b>, <b>--min-q-char</b></dt> 
<dd>Minimum quality char. Usually 33 or 64 (autodetect)</dd> 
<dt><b>-m</b>, <b>--min-quality</b></dt> 
<dd>Minimum above <b>-q</b> for high quality base (5)</dd> 
<dt><b>-w</b>, <b>--window</b></dt> 
<dd>Window size for trimming</dd> 
<dt><b>-e</b>, <b>--error</b></dt> 
<dd>Maximum number of errors in a window</dd> 
<dt><b>--min-count</b></dt> 
<dd>Minimum count for a k-mer to be good</dd> 
<dt><b>--skip</b></dt> 
<dd>Number of bases to skip to find anchor kmer</dd> 
<dt><b>--anchor</b></dt> 
<dd>Numer of good kmer in a row for anchor</dd> 
<dt><b>--anchor-count</b></dt> 
<dd>Minimum count for an anchor kmer</dd> 
<dt><b>--contaminant</b></dt> 
<dd>Contaminant sequences</dd> 
<dt><b>--trim-contaminant</b></dt> 
<dd>Trim sequences with contaminant mers</dd> 
<dt><b>-d</b>, <b>--no-discard</b></dt> 
<dd>Do not discard reads, output a single N (false)</dd> 
<dt><b>-P</b>, <b>--paired-files</b></dt> 
<dd>Preserve mate pairs in two files</dd> 
<dt><b>--homo-trim</b></dt> 
<dd>Trim homo-polymer on 3' end</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debugging information</dd> 
<dt><b>--version</b></dt> 
<dd>Display version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
