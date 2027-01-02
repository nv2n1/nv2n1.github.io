---
title: "bowtie2-build(1)"
name: "bowtie2-build"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bowtie2-build/"
description: "bowtie2-build – wrapper for bowtie2-build-*"
---

<p>bowtie2-build – wrapper for bowtie2-build-*</p> <h2>SYNOPSIS</h2>
<pre><code>bowtie2-build [options]* &lt;reference_in&gt; &lt;bt2_index_base&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>Bowtie 2 version 2.5.5 by Ben Langmead (langmea@cs.jhu.edu, www.cs.jhu.edu/~langmea)</dt> 
 
<dt>reference_in</dt> 
<dd>comma-separated list of files with ref sequences</dd> 
<dt>bt2_index_base</dt> 
<dd>write bt2 data to files with this dir/basename</dd>
</dl>
<p>*** Bowtie 2 indexes will work with Bowtie v1.2.3 and later. ***</p> <h2>OPTIONS</h2>
<p><b>-f</b> reference files are Fasta (default)</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>reference sequences given on cmd line (as &lt;reference_in&gt;)</dd> 
<dt><b>--large-index</b></dt> 
<dd>force generated index to be 'large', even if ref has fewer than 4 billion nucleotides</dd> 
<dt><b>--debug</b></dt> 
<dd>use the debug binary; slower, assertions enabled</dd> 
<dt><b>--verbose</b></dt> 
<dd>log the issued command</dd> 
<dt><b>-a</b>/--noauto</dt> 
<dd>disable automatic <b>-p</b>/--bmax/--dcv memory-fitting</dd> 
<dt><b>-p</b>/--packed</dt> 
<dd>use packed strings internally; slower, less memory</dd> 
<dt><b>--bmax</b> &lt;int&gt;</dt> 
<dd>max bucket sz for blockwise suffix-array builder</dd> 
<dt><b>--bmaxdivn</b> &lt;int&gt;</dt> 
<dd>max bucket sz as divisor of ref len (default: 4)</dd> 
<dt><b>--dcv</b> &lt;int&gt;</dt> 
<dd>diff-cover period for blockwise (default: 1024)</dd> 
<dt><b>--nodc</b></dt> 
<dd>disable diff-cover (algorithm becomes quadratic)</dd> 
<dt><b>-r</b>/--noref</dt> 
<dd>don't build .3/.4 index files</dd> 
<dt><b>-3</b>/--justref</dt> 
<dd>just build .3/.4 index files</dd> 
<dt><b>-o</b>/--offrate &lt;int&gt;</dt> 
<dd>SA is sampled every 2^&lt;int&gt; BWT chars (default: 5)</dd> 
<dt><b>-t</b>/--ftabchars &lt;int&gt;</dt> 
<dd># of chars consumed in initial lookup (default: 10)</dd> 
<dt><b>--threads</b> &lt;int&gt;</dt> 
<dd># of threads</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator</dd> 
<dt><b>-q</b>/--quiet</dt> 
<dd>verbose output (for debugging)</dd> 
<dt><b>--h</b>/--help</dt> 
<dd>print this message and quit</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd>
</dl>
