---
title: "sambamba-flagstat(1)"
name: "sambamba-flagstat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-flagstat/"
description: "sambamba-flagstat – getting flag statistics from BAM file"
---

<p><b>sambamba-flagstat</b> - getting flag statistics from BAM file</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba flagstat OPTIONS &lt;input.bam&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Outputs some statistics drawn from read flags.</p>
<p>First line contains numbers of QC-passed and QC-failed reads. Then come pairs of numbers, the former for QC-passed reads, the latter for QC-failed ones:</p>
<ul> <li>duplicates</li> <li>mapped reads (plus percentage relative to the numbers from the first line)</li> <li>reads with ´is_paired´ flag set</li> <li>paired reads which are first mates</li> <li>paired reads which are second mates</li> <li>paired reads with ´proper_pair´ flag set (plus percentage relative to the numbers of QC-passed/failed reads with ´is_paired´ flag set)</li> <li>paired reads where both mates are mapped</li> <li>paired reads where read itself is unmapped but mate is mapped</li> <li>paired reads where mate is mapped to a different chromosome</li> <li>the same as previous but mapping quality is not less than 5</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>Specify number of threads to use for BAM decompression</dd> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>Show progressbar in STDERR  </dd>
</dl>
