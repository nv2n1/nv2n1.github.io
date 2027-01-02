---
title: "sambamba-sort(1)"
name: "sambamba-sort"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-sort/"
description: "sambamba-sort – tool for sorting BAM files"
---

<p><b>sambamba-sort</b> - tool for sorting BAM files</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba sort OPTIONS &lt;input.bam&gt;</code></pre><h2>DESCRIPTION</h2>
<p>BAM files can have either ´coordinate´ sort order, or ´qname´ one.</p>
<p>The first one means to sort the file by (integer) reference ID, and for each reference sort corresponding reads by start coordinate.</p>
<p>´qname´ sorting order is when reads are sorted lexicographically by their names.</p>
<p><b>sambamba sort</b> does an external <b>stable</b>-type sort on input file. That means it reads the source BAM file in chunks that fit into memory, sorts them and writes to a temporary directory, and then merges them. After merging temporary files are removed automatically.</p>
<p>Both sorting orders are supported. Default one is ´coordinate´ because this is the one used for building index later. In order to switch to ´qname´ sorting order, use <b>-n</b>|<b>--sort-by-name</b> flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--memory-limit</b>=<i>LIMIT</i></dt> 
<dd>Sets an upper bound for used memory. However, this is very approximate. Default memory limit is 512MiB. Increasing it will allow to make chunk sizes larger and also reduce amount of I/O seeks thus improving the overall performance.</dd>
<dd><i>LIMIT</i> must be a number with an optional suffix specyfying unit of measumerent. The following endings are recognized: K, KiB, KB, M, MiB, MB, G, GiB, GB.</dd></dl>
<dl> 
<dt><b>--tmpdir</b>=<i>TMPDIR</i></dt> 
<dd>Use <i>TMPDIR</i> to output sorted chunks. Default behaviour is to use system temporary directory.</dd> 
<dt><b>-o</b>, <b>--out</b>=<i>OUTPUTFILE</i></dt> 
<dd>Output file name. If not provided, the result is written to a file with .sorted.bam extension.</dd> 
<dt><b>-n</b>, <b>--sort-by-name</b></dt> 
<dd>Sort by read name instead of doing coordinate sort.</dd> 
<dt><b>-l</b>, <b>--compression-level</b>=<i>COMPRESSION_LEVEL</i></dt> 
<dd>Compression level to use for <i>sorted</i> BAM, from 0 (known as uncompressed BAM in samtools) to 9.</dd> 
<dt><b>-u</b>, <b>--uncompressed-chunks</b></dt> 
<dd>Write sorted chunks as uncompressed BAM. Default behaviour is to write them with compression level 1, because that reduces time spent on I/O, but in some cases using this option can give you a better speed. Note, however, that the disk space needed for sorting will typically be 3-4 times more than without enabling this option.</dd> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>Show wget-like progressbar in STDERR (in fact, two of them one after another, first one for sorting, and then another one for merging).</dd> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>Number of threads to use.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For more information on the original samtools SORT behaviour, check out the samtools documentation <i>http://samtools.sourceforge.net/samtools.shtml</i>.</p> <h2>BUGS</h2>
<p>At the moment, the memory is used quite ineffectively for really large files.</p>
