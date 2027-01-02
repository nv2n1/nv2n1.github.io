---
title: "sambamba-merge(1)"
name: "sambamba-merge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-merge/"
description: "sambamba-merge – tool for merging several BAM files into one"
---

<p><b>sambamba-merge</b> - tool for merging several BAM files into one</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba merge OPTIONS &lt;output.bam&gt; &lt;input1.bam&gt; &lt;input2.bam&gt; [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sambamba merge</b> is used for merging several sorted BAM files into one. The sorting order of all the files must be the same, and it is maintained in the output file.</p>
<p>SAM headers are merged automatically like in Picard merging tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>Specify number of threads to use for compression/decompression tasks.</dd> 
<dt><b>-l</b>, <b>--compression-level</b>=<i>COMPRESSION_LEVEL</i></dt> 
<dd>Specify compression level of output file as a number from 0 to 9</dd> 
<dt><b>-H</b>, <b>--header</b></dt> 
<dd>Output only merged header to stdout in SAM format (e.g. for debugging purposes). Other options are ignored.</dd> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>Show progressbar in STDERR. For more information on the original samtools MERGE behaviour, check out the [samtools documentation](http://samtools.sourceforge.net/samtools.shtml</dd>
</dl>
