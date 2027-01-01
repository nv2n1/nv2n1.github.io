---
title: "samtools-rmdup(1)"
name: "samtools-rmdup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-rmdup/"
description: "samtools-rmdup – removes duplicate reads (obsolete)"
---

<p>samtools-rmdup – removes duplicate reads (obsolete)</p> <h2>SYNOPSIS</h2>
<pre><code>samtools rmdup [-sS] input.srt.bam out.bam</code></pre><h2>DESCRIPTION</h2>
<p><b>This command is obsolete. Use markdup instead.</b></p>
<p>Remove potential PCR duplicates: if multiple read pairs have identical external coordinates, only retain the pair with highest mapping quality. In the paired-end mode, this command <b>ONLY</b> works with FR orientation and requires ISIZE is correctly set. It does not work for unpaired reads (e.g. two ends mapped to different chromosomes or orphan reads).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Remove duplicates for single-end reads. By default, the command works for paired-end reads only.</dd> 
<dt><b>-S</b></dt> 
<dd>Treat paired-end reads and single-end reads.  </dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt>o</dt> 
<dd>Samtools paired-end rmdup does not work for unpaired reads (e.g. orphan reads or ends mapped to different chromosomes). If this is a concern, please use Picard's MarkDuplicates which correctly handles these cases, although a little slower.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
