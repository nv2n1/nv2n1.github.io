---
title: "samtools-bedcov(1)"
name: "samtools-bedcov"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-bedcov/"
description: "samtools-bedcov – reports coverage over regions in a supplied BED file"
---

<p>samtools-bedcov – reports coverage over regions in a supplied BED file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools bedcov [options] region.bed in1.sam|in1.bam|in1.cram[...]</code></pre><h2>DESCRIPTION</h2>
<p>Reports the total read base count (i.e. the sum of per base read depths) for each genomic region specified in the supplied BED file. The regions are output as they appear in the BED file and are 0-based. Columns 1-3 are chrom/start/end as per the input BED file, followed by N columns of coverages (for N input BAMs), then (if given -d), N columns of bases-at-depth-X, then (if given -c) N columns of read counts.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-Q, --min-MQ </b><i>INT</i></dt> 
<dd>Only count reads with mapping quality greater than or equal to <i>INT</i></dd> 
<dt><b>-g </b><i>FLAGS</i></dt> 
<dd>By default, reads that have any of the flags UNMAP, SECONDARY, QCFAIL, or DUP set are skipped. To include these reads back in the analysis, use this option together with the desired flag or flag combination. <i>FLAGS</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names. [0] <p>For a list of flag names see <i>samtools-flags</i>(1).</p> </dd> 
<dt><b>-G </b><i>FLAGS</i></dt> 
<dd>Discard any read that has any of the flags specified by <i>FLAGS</i> set. FLAGS are specified as for the <b>-g</b> option. [UNMAP,SECONDARY,QCFAIL,DUP]</dd> 
<dt><b>-j</b></dt> 
<dd>Do not include deletions (D) and ref skips (N) in bedcov computation.</dd> 
<dt><b>-d </b><i>INT</i></dt> 
<dd>Print an additional column, for each file, containing the number of bases having a depth above and including the given threshold. If the option is not used, the extra column is not displayed. The option value must be an integer &gt;= 0.</dd> 
<dt><b>--max-depth </b><i>INT</i></dt> 
<dd>Specifies the maximum depth used for the mpileup algorithm. If <b>-d</b> is used and is larger then this value will be used instead. Defaults to 2 billion, but smaller values may be used when we do not require an exact count in excessively deep regions and are interested in maximizing speed of results.</dd> 
<dt><b>-c</b></dt> 
<dd>Print an additional column with the read count for this region. This will be +1 for every read covering the region, not just starting within in. The whole read filtering options <b>-Q</b>, <b>-g</b> and <b>-G</b> options will also have an effect on this count, but <b>-d</b> will not.</dd> 
<dt><b>-X</b></dt> 
<dd>If this option is set, it will allows user to specify customized index file location(s) if the data folder does not contain any index file. Example usage: samtools bedcov [options] -X &lt;in.bed&gt; &lt;/data_folder/in1.bam&gt; [...] &lt;/index_folder/index1.bai&gt; [...]</dd> 
<dt><b>-H</b></dt> 
<dd>When a header starting in #chrom is available in the input bed file, it is copied to the output. When it is not available, a header is created with field names matching the fields listed in the GA4GH BED specification. The <b>-c</b> and <b>-d</b> options can add further per-file columns named <i>in1.sam</i>_count and <i>in1.sam</i>_depth along with <i>in1.sam</i>_count.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
