---
title: "samtools-idxstats(1)"
name: "samtools-idxstats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-idxstats/"
description: "samtools-idxstats – reports alignment summary statistics"
---

<p>samtools-idxstats – reports alignment summary statistics</p> <h2>SYNOPSIS</h2>
<pre><code>samtools idxstats in.sam|in.bam|in.cram</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve and print stats in the index file corresponding to the input file. Before calling idxstats, the input BAM file should be indexed by samtools index.</p>
<p>If run on a SAM or CRAM file or an unindexed BAM file, this command will still produce the same summary statistics, but does so by reading through the entire file. This is far slower than using the BAM indices.</p>
<p>The output is TAB-delimited with each line consisting of reference sequence name, sequence length, # mapped read-segments and # unmapped read-segments. It is written to stdout. Note this may count reads multiple times if they are mapped more than once or in multiple fragments.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b></dt> 
<dd>This option will allow the user to specify a customised index file location. e.g. <p><b>samtools idxstat [options] -X /data_folder/data.bam /index_folder/index.bai</b></p>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-flagstat</i>(1), <i>samtools-index</i>(1), <i>samtools-stats</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
