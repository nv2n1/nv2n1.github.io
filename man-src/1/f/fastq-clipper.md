---
title: "fastq-clipper(1)"
name: "fastq-clipper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-clipper/"
description: "fastq-clipper – ea-utils: removes one or more adapter sequences from the fastq file"
---

<p>fastq-clipper – ea-utils: removes one or more adapter sequences from the fastq file</p> <h2>DESCRIPTION</h2>
<p>usage: fastq-clipper [options] &lt;fastq-file&gt; &lt;adapters&gt;</p>
<p>Removes one or more adapter sequences from the fastq file. Adapter sequences are colon-delimited. Stats go to stderr, unless <b>-o</b> is specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>This help</dd> 
<dt><b>-o</b> FIL</dt> 
<dd>Output file (stats to stdout)</dd> 
<dt><b>-p</b> N</dt> 
<dd>Maximum difference percentage (10)</dd> 
<dt><b>-m</b> N</dt> 
<dd>Minimum clip length (1)</dd> 
<dt><b>-l</b> N</dt> 
<dd>Minimum remaining sequence length (15)</dd> 
<dt><b>-x</b> [N]</dt> 
<dd>Extra match length past adapter length,</dd>
<dd>N =-1 : search all N = 0 : search only up to adapter length</dd></dl>
<dl> 
<dt><b>-e</b></dt> 
<dd>End-of-line (default)</dd> 
<dt><b>-b</b></dt> 
<dd>Beginning-of-line (not supported yet)</dd>
</dl>
