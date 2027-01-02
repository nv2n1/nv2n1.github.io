---
title: "sambamba-markdup(1)"
name: "sambamba-markdup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-markdup/"
description: "sambamba-markdup – finding duplicate reads in BAM file"
---

<p><b>sambamba-markdup</b> - finding duplicate reads in BAM file</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba markdup OPTIONS &lt;input.bam&gt; &lt;output.bam&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Marks (by default) or removes duplicate reads. For determining whether a read is a duplicate or not, the same `sum of base qualities´ method is used as in Picard <i>https://broadinstitute.github.io/picard/picard-metric-definitions.html</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--remove-duplicates</b></dt> 
<dd>remove duplicates instead of just marking them</dd> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>number of threads to use</dd> 
<dt><b>-l</b>, <b>--compression-level</b>=<i>N</i></dt> 
<dd>specify compression level of the resulting file (from 0 to 9)&quot;);</dd> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>show progressbar in STDERR</dd> 
<dt><b>--tmpdir</b>=<i>TMPDIR</i></dt> 
<dd>specify directory for temporary files; default is <b>/tmp</b></dd> 
<dt><b>--hash-table-size</b>=<i>HASHTABLESIZE</i></dt> 
<dd>size of hash table for finding read pairs (default is 262144 reads); will be rounded down to the nearest power of two; should be <b>&gt; (average coverage) * (insert size)</b> for good performance</dd> 
<dt><b>--overflow-list-size</b>=<i>OVERFLOWLISTSIZE</i></dt> 
<dd>size of the overflow list where reads, thrown away from the hash table, get a second chance to meet their pairs (default is 200000 reads); increasing the size reduces the number of temporary files created</dd> 
<dt><b>--io-buffer-size</b>=<i>BUFFERSIZE</i></dt> 
<dd>controls sizes of two buffers of BUFFERSIZE <i>megabytes</i> each, used for reading and writing BAM during the second pass (default is 128)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Picard <i>https://broadinstitute.github.io/picard/picard-metric-definitions.html</i> metric definitions for removing duplicates.</p> <h2>BUGS</h2>
<p>External sort is not implemented. Thus, memory consumption grows by 2Gb per each 100M reads. Check that you have enough RAM before running the tool.</p>
