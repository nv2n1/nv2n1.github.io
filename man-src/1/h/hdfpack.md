---
title: "hdfpack(1)"
name: "hdfpack"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdfpack/"
description: "hdfpack – compress an HDF file"
---

<p>hdfpack – compress an HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdfpack [-i|-b] [-d data-descriptors-per-block] [-t linked-blocks-per-table-entry] input-hdf-file output-hdf-file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdfpack</b> compresses all of the data in an HDF file and writes the compressed data to a second HDF file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Non-coalesced Blocks. <b>hdfpack</b> will not coalesce linked-block elements.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive Mode. <b>hdfpack</b> will prompt for each linked-block element.</dd> 
<dt><b>-d</b><i> num</i></dt> 
<dd>Write an output file with the specified number of data descriptors per block of data descriptors.</dd> 
<dt><b>-t</b><i> num</i></dt> 
<dd>Write an output file with the specified number of linked blocks per table entry.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To compress the data in the file named &quot;aa.hdf&quot; and store the compressed data in the file named &quot;aa.cmp&quot;, use the following hdfpack command:</p>
<pre>        hdfpack aa.hdf aa.cmp
</pre>
<p>Suppose a file named &quot;bb.hdf&quot; contains data elements stored as sequences of linked blocks. The following hdfpack command compresses the file while leaving the linked-block elements intact, and writes the compressed data to a file named &quot;bb.blk&quot;.</p>
<pre>        hdfpack -b bb.hdf bb.blk
</pre> <h2>SEE ALSO</h2>
<p><b>hdfcomp</b>(1), <b>hdf</b>(5)</p>
