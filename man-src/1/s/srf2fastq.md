---
title: "srf2fastq(1)"
name: "srf2fastq"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf2fastq/"
description: "srf2fastq – Converts SRF files to Sanger fastq format"
---

<p><b>srf2fastq</b> - Converts SRF files to Sanger fastq format</p>
 <h2>SYNOPSIS</h2>
<pre><code>srf2fastq [options] srf_archive ...</code></pre><h2>DESCRIPTION</h2>
<p><b>srf2fastq</b> extracts sequences and qualities from one or more SRF archives and writes them in Sanger fastq format to stdout.</p>
<p>Note that Illumina also have a fastq format (used in the GERALD directories) which differs slightly in the use of log-odds scores for the quality values. The format described here is using the traditional <i>Phred</i> style of quality encoding.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Outputs calibrated confidence values using the ZTR <b>CNF1</b> chunk type for a single quality per base. Without this use the original Illumina <i>_prb.txt</i> files consisting of four quality values per base, stored in the ZTR <b>CNF4</b> chunks.</dd> 
<dt><b>-C</b></dt> 
<dd>Masks out sequences tagged as bad quality.</dd> 
<dt><b>-s</b> <i>root</i></dt> 
<dd>Generates files on disk with filenames starting <i>root</i>, one file per non-explicit element in the SRF/ZTR region (REGN) chunk. Typically this results in two files for paired end runs. The filename suffixes come from the names listed in the SRF region chunks. This option conflicts with the <b>-S</b> parameter.</dd> 
<dt><b>-S</b></dt> 
<dd>Splits sequences into regions, but sequentially lists each sequence region to stdout instead of splitting to separate files on disk. This option conflicts with the <b>-s</b> parameter.</dd> 
<dt><b>-n</b></dt> 
<dd>When using -s the filename suffixes are simply numbered (starting with 1) instead of using the names listed in the SRF region chunks.</dd> 
<dt><b>-a</b></dt> 
<dd>Appends region index to the sequence names. Ie generate &quot;name/1&quot; and &quot;name/2&quot; for a paired read.</dd> 
<dt><b>-e</b></dt> 
<dd>Include any explicit sequence (ZTR region chunk of type 'E') in the sequence output. The explicit sequence is also included in the quality line too. Currently this is utilised by ABI SOLiD to store the last base of the primer.</dd> 
<dt><b>-r</b> <i>region list</i></dt> 
<dd>Reverse complements the sequence and reverses the quality values for all regions in the <i>region list</i>. This is a comma separated list of integer values enumerating the regions, starting from 1. Note that this option only works when either <b>-s</b> or <b>-S</b> are specified.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To extract only the good quality sequences from all srf files in the current directory using calibrated confidence values (if available).</p>

<pre>    srf2fastq -c -C *.srf &gt; runX.fastq</pre>
<p>To extract a paired end run into two separate files with sequences named <i>name</i>/1 and <i>name</i>/2.</p>

<pre>    srf2fastq -s runX -a -n runX.srf</pre>
<p>To extract a paired end run as a single file, alternating forward and reverse sequences, with the second read being reverse complemented.</p>

<pre>    srf2fastq -S -r 2 runX.srf &gt; runX.fastq</pre> <h2>AUTHOR</h2>
<p>James Bonfield, Steven Leonard - Wellcome Trust Sanger Institute</p>
