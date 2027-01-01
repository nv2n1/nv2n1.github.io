---
title: "samtools-quickcheck(1)"
name: "samtools-quickcheck"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-quickcheck/"
description: "samtools-quickcheck – a rapid sanity check on input files"
---

<p>samtools-quickcheck – a rapid sanity check on input files</p> <h2>SYNOPSIS</h2>
<pre><code>samtools quickcheck [options] in.sam|in.bam|in.cram [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Quickly check that input files appear to be intact. Checks that beginning of the file contains a valid header (all formats) containing at least one target sequence and then seeks to the end of the file and checks that an end-of-file (EOF) is present and intact (BAM and CRAM only).</p>
<p>Data in the middle of the file is not read since that would be much more time consuming, so please note that this command will not detect internal corruption, but is useful for testing that files are not truncated before performing more intensive tasks on them.</p>
<p>This command will exit with a non-zero exit code if any input files don't have a valid header or are missing an EOF block. Otherwise it will exit successfully (with a zero exit code).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose output: will additionally print the names of all input files that don't pass the check to stdout. Multiple -v options will cause additional messages regarding check results to be printed to stderr.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode: disables warning messages on stderr about files that fail. If both -q and -v options are used then the appropriate level of -v takes precedence.</dd> 
<dt><b>-u</b></dt> 
<dd>Expect unmapped input data, so do not require targets in the header.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Josh Randall from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
