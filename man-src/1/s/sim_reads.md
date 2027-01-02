---
title: "sim_reads(1)"
name: "sim_reads"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sim_reads/"
description: "sim_reads – Convert Fastq sequences to Fasta sequences."
---

<p>sim_reads – Convert Fastq sequences to Fasta sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>sim_reads ref.fa reads.fa</code></pre><h2>DESCRIPTION</h2>
<p>sim_reads - Simulate sequencing reads from references.</p> <h3>Allowed Options:</h3>
<dl> 
<dt><b>--depth</b> arg (=30)</dt> 
<dd>sequencing depth of the sample</dd> 
<dt><b>--error_rate</b> arg (=0.01)</dt> 
<dd>error rate</dd> 
<dt><b>--read_length</b> arg (=100)</dt> 
<dd>read length</dd> 
<dt><b>--paired</b></dt> 
<dd>if paired-end</dd> 
<dt><b>--sd</b> arg (=-1)</dt> 
<dd>sd</dd> 
<dt><b>--insert_distance</b> arg (=500)</dt> 
<dd>insert distance</dd> 
<dt><b>--print_correct</b></dt> 
<dd>output correct reads</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
