---
title: "ntcard(1)"
name: "ntcard"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntcard/"
description: "ntcard – Streaming algorithm to estimate cardinality in genomics datasets"
---

<p>ntcard – Streaming algorithm to estimate cardinality in genomics datasets</p> <h2>SYNOPSIS</h2>
<pre><code>ntCard [OPTION]... FILE(S)...</code></pre><h2>DESCRIPTION</h2>
<p>Estimates k-mer coverage histogram in FILE(S).</p>
<p>Acceptable file formats: fastq, fasta, sam, bam and in compressed formats gz, bz, zip, xz. A list of files containing file names in each row can be passed with @ prefix.</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--threads</b>=<i>N</i></dt> 
<dd>use N parallel threads [1] (N&gt;=2 should be used when input files are &gt;=2)</dd> 
<dt><b>-k</b>, <b>--kmer</b>=<i>N</i></dt> 
<dd>the length of kmer</dd> 
<dt><b>-g</b>, <b>--gap</b>=<i>N</i></dt> 
<dd>the length of gap in the gap seed [0]. g mod 2 must equal k mod 2 unless g == 0 <b>-g</b> does not support multiple k currently.</dd> 
<dt><b>-c</b>, <b>--cov</b>=<i>N</i></dt> 
<dd>the maximum coverage of kmer in output [1000]</dd> 
<dt><b>-p</b>, <b>--pref</b>=<i>STRING</i></dt> 
<dd>the prefix for output file name(s)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STRING</i></dt> 
<dd>the name for output file name (used when output should be a single file)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd>
</dl>
<p><b>--version</b> output version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/bcgsc/ntCard/issues</p> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
