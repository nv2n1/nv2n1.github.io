---
title: "fastq-stats(1)"
name: "fastq-stats"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-stats/"
description: "fastq-stats – ea-utils: produce lots of easily digested statistics"
---

<p>fastq-stats – ea-utils: produce lots of easily digested statistics</p> <h2>SYNOPSIS</h2>
<pre><code>fastq-stats [options] &lt;fastq-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Version: 1.01 $Id: fastq-stats.cpp 652 2013-09-17 17:40:32Z earonesty $</p>
<p>Produces lots of easily digested statistics for the files listed</p>
<p>Options</p>
<p><b>-c</b> cyclemax: max cycles for which following quality stats are produced [35] <b>-w</b> INT window: max window size for generating duplicate read statistics [2000000] <b>-d</b> debug: prints out debug statements <b>-D</b> don't do duplicate read statistics <b>-s</b> INT number of top duplicate reads to display <b>-x</b> FIL output fastx statistics (requires an output filename) <b>-b</b> FIL output base breakdown by per phred quality at every cycle.</p>
<dl> 
 
<dd>It sets cylemax to longest read length</dd>
</dl>
<p><b>-L</b> FIL Output length counts</p>
<p>The following data are printed to stdout:</p>
<dl> 
<dt>reads</dt> 
<dd>: #reads in the fastq file</dd> 
<dt>len</dt> 
<dd>: read length. mean and stdev are provided for variable read lengths</dd> 
<dt>phred</dt> 
<dd>: phred scale used</dd> 
<dt>window-size</dt> 
<dd>: Number of reads used to generate duplicate read statistics</dd> 
<dt>cycle-max</dt> 
<dd>: Number of bases to assess for duplicity</dd> 
<dt>dups</dt> 
<dd>: Number of reads that are duplicates</dd> 
<dt>%dup</dt> 
<dd>: Pct reads that are duplcate</dd> 
<dt>unique-dup seq</dt> 
<dd>: Number sequences that are duplicated</dd> 
<dt>min dup count</dt> 
<dd>: Smallest duplicate tally for any duplicate sequence</dd> 
<dt>dup seq &lt;rank&gt; &lt;count&gt; &lt;sequence&gt;</dt> 
<dd>: Lists top 10 most frequent duplicate reads along with count mean and stdev</dd> 
<dt>qual</dt> 
<dd>: Base Quality min, max and mean</dd> 
<dt>%A,%T,%C,%G</dt> 
<dd>: base percentages</dd> 
<dt>total bases</dt> 
<dd>: total number of bases</dd>
</dl>
