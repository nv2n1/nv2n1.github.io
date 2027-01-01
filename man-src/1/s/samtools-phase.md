---
title: "samtools-phase(1)"
name: "samtools-phase"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-phase/"
description: "samtools-phase – call and phase heterozygous SNPs"
---

<p>samtools-phase – call and phase heterozygous SNPs</p> <h2>SYNOPSIS</h2>
<pre><code>samtools phase [-AF] [-k len] [-b prefix] [-q minLOD] [-Q minBaseQ] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Call and phase heterozygous SNPs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Drop reads with ambiguous phase.</dd> 
<dt><b>-b</b><i> STR</i></dt> 
<dd>Prefix of BAM output. When this option is in use, phase-0 reads will be saved in file <b>STR</b>.0.bam and phase-1 reads in <b>STR</b>.1.bam. Phase unknown reads will be randomly allocated to one of the two files. Chimeric reads with switch errors will be saved in <b>STR</b>.chimeric.bam. [null]</dd> 
<dt><b>-F</b></dt> 
<dd>Do not attempt to fix chimeric reads.</dd> 
<dt><b>-k</b><i> INT</i></dt> 
<dd>Maximum length for local phasing. [13]</dd> 
<dt><b>-q</b><i> INT</i></dt> 
<dd>Minimum Phred-scaled LOD to call a heterozygote. [40]</dd> 
<dt><b>-Q, --min-BQ </b><i>INT</i></dt> 
<dd>Minimum base quality to be used in het calling. [13]</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
