---
title: "reapr-perfectfrombam(1)"
name: "reapr-perfectfrombam"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-perfectfrombam/"
description: "reapr-perfectfrombam – generate perfect mapping plots from a bam file"
---

<p>reapr-perfectfrombam – generate perfect mapping plots from a bam file</p> <h2>SYNOPSIS</h2>
<pre><code>reapr perfectfrombam [options] &lt;in.bam&gt; &lt;outfileprefix&gt; &lt;mininsert&gt; &lt;maxinsert&gt; &lt;repetitive-max-qual&gt; &lt;perfect-min-qual&gt; &lt;perfect-min-alignment-score&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Alternative to using <b>perfectmap</b>, for large genomes.</p>
<p>Takes a BAM, which must have AS:... tags in each line. Makes file of perfect mapping depth, for use with the REAPR pipeline. Recommended to use <b>perfectmap</b> instead, unless your genome is large (more than ~300MB), since although very fast to run, 'reapr perfectmap' uses a lot of memory.</p>
<p>A BAM file made by <b>smaltmap</b> is suitable input.</p>
<p>Reads in pair pointing towards each other, with the given minimum alignment score and mapping quality and within the given insert size range are used to generate the coverage across the genome.</p>
<p>Additionally, regions with repetitive coverage are called, by taking read pairs where at least one read of the pair (is mapped and) has mapping quality less than or equal to &lt;repetitive max qual&gt;.</p> <h2>OPTIONS</h2>
<p><b>-noclean</b></p>
<p>Use this to not delete the temporary bam file</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
