---
title: "fastaq-to_perfect_reads(1)"
name: "fastaq-to_perfect_reads"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-to_perfect_reads/"
description: "fastaq_to_perfect_reads – Make perfect paired reads from reference"
---

<p>fastaq_to_perfect_reads – Make perfect paired reads from reference</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_to_perfect_reads [options] &lt;infile&gt; &lt;outfile&gt; &lt;mean insert size&gt; &lt;insert std deviation&gt; &lt;mean coverage&gt; &lt;read length&gt;</p>
<p>Makes perfect paired end fastq reads from a sequence file, with insert sizes sampled from a normal distribution. Read orientation is innies. Output is an interleaved FASTQ file.</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd> 
<dt>mean insert size</dt> 
<dd>Mean insert size of read pairs</dd> 
<dt>insert std deviation</dt> 
<dd>Standard devation of insert size</dd> 
<dt>mean coverage</dt> 
<dd>Mean coverage of the reads</dd> 
<dt>read length</dt> 
<dd>Length of each read</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--fragments</b> FILENAME</dt> 
<dd>Write FASTA sequences of fragments (i.e. read pairs plus sequences in between them) to the given filename</dd> 
<dt><b>--no_n</b></dt> 
<dd>Don't allow any N or n characters in the reads</dd> 
<dt><b>--seed</b> INT</dt> 
<dd>Seed for random number generator. Default is to use python's default</dd>
</dl>
