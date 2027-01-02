---
title: "quorum_error_correct_reads(1)"
name: "quorum_error_correct_reads"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quorum_error_correct_reads/"
description: "quorum_error_correct_reads – error correct reads from a fastq file based on the k-mer frequencies"
---

<p>quorum_error_correct_reads – error correct reads from a fastq file based on the k-mer frequencies</p> <h2>SYNOPSIS</h2>
<pre><code>error_correct_reads [options] db:path sequence:path+</code></pre><h2>DESCRIPTION</h2>
<p>Error correct reads from a fastq file based on the k-mer frequencies.</p> <h2>OPTIONS</h2>
<p>default value in (), *required:</p>
<dl> 
<dt><b>-t</b>, <b>--thread</b>=<i>uint32</i></dt> 
<dd>Number of threads (1)</dd> 
<dt><b>-m</b>, <b>--min-count</b>=<i>uint32</i></dt> 
<dd>Minimum count for a k-mer to be considered &quot;good&quot; (1)</dd> 
<dt><b>-s</b>, <b>--skip</b>=<i>uint32</i></dt> 
<dd>Number of bases to skip for start k-mer (1)</dd> 
<dt><b>-g</b>, <b>--good</b>=<i>uint32</i></dt> 
<dd>Number of good k-mer in a row for anchor (2)</dd> 
<dt><b>-a</b>, <b>--anchor-count</b>=<i>uint32</i></dt> 
<dd>Minimum count for an anchor k-mer (3)</dd> 
<dt><b>-w</b>, <b>--window</b>=<i>uint32</i></dt> 
<dd>Size of window (10)</dd> 
<dt><b>-e</b>, <b>--error</b>=<i>uint32</i></dt> 
<dd>Maximum number of error in a window (3)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>prefix</i></dt> 
<dd>Output file prefix (error_corrected)</dd> 
<dt><b>--contaminant</b>=<i>path</i></dt> 
<dd>Jellyfish database of contaminant k-mers</dd> 
<dt><b>--trim-contaminant</b></dt> 
<dd>Trim reads containing contaminated k-mers instead of discarding (false)</dd> 
<dt><b>--homo-trim</b>=<i>int32</i></dt> 
<dd>Trim homo-polymer run at the 3' end</dd> 
<dt><b>--gzip</b></dt> 
<dd>Gzip output file (false)</dd> 
<dt><b>-M</b>, <b>--no-mmap</b></dt> 
<dd>Do not memory map the input mer database (false)</dd> 
<dt><b>--apriori-error-rate</b>=<i>double</i></dt> 
<dd>Probability of a base being an error (0.01)</dd> 
<dt><b>--poisson-threshold</b>=<i>double</i></dt> 
<dd>Error probability threshold in Poisson test (1.0e-06)</dd> 
<dt><b>-p</b>, <b>--cutoff</b>=<i>uint32</i></dt> 
<dd>Poisson cutoff when there are multiple choices</dd> 
<dt><b>-q</b>, <b>--qual-cutoff-value</b>=<i>uint32</i></dt> 
<dd>Any base above with quality equal or greater is untouched when there are multiple choices</dd> 
<dt><b>-Q</b>, <b>--qual-cutoff-char</b>=<i>string</i></dt> 
<dd>Any base above with quality equal or greater is untouched when there are multiple choices</dd> 
<dt><b>-d</b>, <b>--no-discard</b></dt> 
<dd>Do not discard reads, output a single N (false)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose (false)</dd> 
<dt><b>-U</b>, <b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Version</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
