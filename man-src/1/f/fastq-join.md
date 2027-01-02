---
title: "fastq-join(1)"
name: "fastq-join"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-join/"
description: "fastq-join – ea-utils: join two paired-end reads on the overlapping ends"
---

<p>fastq-join – ea-utils: join two paired-end reads on the overlapping ends</p> <h2>SYNOPSIS</h2>
<pre><code>fastq-join [options] &lt;read1.fq&gt; &lt;read2.fq&gt; [mate.fq] -o &lt;read.%.fq&gt;</code></pre><h2>DESCRIPTION</h2>
<p>fastq-join: invalid option <b>--</b> 'h' Unknown option `-h'.</p>
<p>Joins two paired-end reads on the overlapping ends.</p> <h2>OPTIONS</h2>
<p><b>-o</b> FIL See 'Output' below <b>-v</b> C Verifies that the 2 files probe id's match up to char C</p>
<dl> 
 
<dd>use ' ' (space) for Illumina reads</dd>
</dl>
<p><b>-p</b> N N-percent maximum difference (8) <b>-m</b> N N-minimum overlap (6) <b>-r</b> FIL Verbose stitch length report <b>-R</b> No reverse complement <b>-x</b> Allow insert &lt; read length</p>
<p>Output:</p>
<dl> 
 
<dd>You can supply 3 <b>-o</b> arguments, for un1, un2, join files, or one</dd>
</dl>
<p>argument as a file name template. The suffix 'un1, un2, or join' is appended to the file, or they replace a %-character if present.</p>
<dl> 
 
<dd>If a 'mate' input file is present (barcode read), then the files</dd>
</dl>
<p>'un3' and 'join2' are also created.</p>
