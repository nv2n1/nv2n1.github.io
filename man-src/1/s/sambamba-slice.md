---
title: "sambamba-slice(1)"
name: "sambamba-slice"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-slice/"
description: "sambamba-slice – copying a slice of BAM file"
---

<p><b>sambamba-slice</b> - copying a slice of BAM file</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba slice OPTIONS &lt;input.bam&gt; region</code></pre><h2>DESCRIPTION</h2>
<p>Outputs reads overlapping specified region into new BAM file. (Default destination is STDOUT.) Input file must be coordinate-sorted and indexed.</p>
<p>While the same can be done with <i>sambamba-view</i>, that would be much slower due to a lot of compression/decompression work. Instead of naive method, <i>sambamba-slice</i> leverages knowledge about structure of BAM file and recompresses only a few BGZF blocks at the beginning and the end of the region, while the BGZF blocks in the middle are copied as is. As such, this tool doesn´t offer any options related to number of threads or compression level - most of the time is spent on I/O operations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output-filename</b>=<i>OUTPUTFILE</i></dt> 
<dd>Name of output file  </dd>
</dl>
