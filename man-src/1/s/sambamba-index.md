---
title: "sambamba-index(1)"
name: "sambamba-index"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-index/"
description: "sambamba-index – tool for building standard index files for BAM data"
---

<p><b>sambamba-index</b> - tool for building standard index files for BAM data</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba index [-p|--show-progress] [-t|--nthreads=NTHREADS] &lt;input.bam&gt; [&lt;output.bai&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>sambamba index</b> builds an index for a sorted by coordinate BAM file. This step is required for effective region querying in most tools for working with BAM data.</p>
<p>An index is by default written to the file with the same filename except <b>.bai</b> extension added to the end. The user can, however, override this default by providing desired output filename explicitly as an optional command-line argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--show-progress</b></dt> 
<dd>Show a wget-like progressbar in STDERR.</dd> 
<dt><b>-t</b>, <b>--nthreads</b>=<i>NTHREADS</i></dt> 
<dd>Number of threads to use.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Build index file example.bam.bai given a sorted BAM file example.bam:</p>
<p>$ sambamba index example.bam</p>
<p>Build index file at custom location showing progress:</p>
<p>$ sambamba index --show-progress example.bam /tmp/example.bam.bai</p> <h2>SEE ALSO</h2>
<p>For more information on the original samtools INDEX behaviour, check out the samtools documentation <i>http://samtools.sourceforge.net/samtools.shtml</i></p>
