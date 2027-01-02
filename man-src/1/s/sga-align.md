---
title: "sga-align(1)"
name: "sga-align"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga-align/"
description: "sga-aligm – align reads to contigs"
---

<p>sga-aligm – align reads to contigs</p> <h2>SYNOPSIS</h2>
<pre><code>sga-align [options] &lt;contigs file&gt; &lt;input files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The major goal of SGA is to be very memory efficient, which is achieved by using a compressed representation of DNA sequence reads.</p>
<p>SGA is a de novo assembler for DNA sequence reads. It is based on Gene Myers' string graph formulation of assembly and uses the FM-index/Burrows-Wheeler transform to efficiently find overlaps between sequence reads.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--name=STR</dt> 
<dd>Use STR as the basename for the output files.</dd> 
<dt>-t,--threads=N</dt> 
<dd>Use N threads when running bwa.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
