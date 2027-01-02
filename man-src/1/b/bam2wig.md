---
title: "bam2wig(1)"
name: "bam2wig"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bam2wig/"
description: "bam2wig – Convert bam files to wiggle files. Can be used to generate exonpart hints for AUGUSTUS."
---

<p>bam2wig – Convert bam files to wiggle files. Can be used to generate exonpart hints for AUGUSTUS.</p> <h2>SYNOPSIS</h2>
<pre><code>bam2wig [-r region] [-t trackname] &lt;in.bam&gt;</code></pre><h2>OPTIONS</h2>
<p>File needs to be sorted by Reference ID (i.e. target name) Use &quot;samtools sort &lt;in.bam&gt;&quot; to such effect. Use &quot;samtools stats &lt;in.bam&gt; | grep 'is sorted' &quot; to check if the file is sorted.</p> <h3>Parameters:</h3>
<p><b>-r</b></p>
<p>Allows to specify a target region, e.g. 'chr3L:10-250' This option can only be used if an index file exists, see: samtools index</p>
<p><b>-t</b></p>
<p>string provided as track name</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>
