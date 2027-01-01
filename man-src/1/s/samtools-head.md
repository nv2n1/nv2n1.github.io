---
title: "samtools-head(1)"
name: "samtools-head"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-head/"
description: "samtools-head – view SAM/BAM/CRAM file headers"
---

<p>samtools-head – view SAM/BAM/CRAM file headers</p>
 <h2>SYNOPSIS</h2>
<pre><code>samtools head [-h INT] [-n INT] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>By default, prints all headers from the specified input file to standard output in SAM format. The input alignment file may be in SAM, BAM, or CRAM format; if no <i>FILE</i> is specified, standard input will be read. With appropriate options, only some of the headers and/or additionally some of the alignment records will be printed.</p>
<p>The <b>samtools head</b> command outputs SAM headers exactly as they appear in the input file; in particular, it never adds an @PG header itself. (Other <b>samtools</b> commands add such @PG headers to facilitate provenance tracking in analysis pipelines, but because <b>samtools head</b> never outputs more than a handful of alignment records it is unsuitable for use in such contexts anyway.)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --headers </b><i>INT</i></dt> 
<dd>Display only the first <i>INT</i> header lines. By default, all header lines are displayed.</dd> 
<dt><b>-n, --records </b><i>INT</i></dt> 
<dd>Also display the first <i>INT</i> alignment records. By default, no alignment records are displayed.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by John Marshall from the University of Glasgow.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-view</i>(1)</p>
