---
title: "fastaq-sequence_trim(1)"
name: "fastaq-sequence_trim"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-sequence_trim/"
description: "fastaq_sequence_trim – Trim exact matches to a given string off the start of every sequence"
---

<p>fastaq_sequence_trim – Trim exact matches to a given string off the start of every sequence</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_sequence_trim [options] &lt;infile_1&gt; &lt;infile_2&gt; &lt;outfile_1&gt; &lt;outfile_2&gt; &lt;trim_seqs&gt;</p>
<p>Trims sequences off the start of all sequences in a pair of sequence files, whenever there is a perfect match. Only keeps a read pair if both reads of the pair are at least a minimum length after any trimming</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile_1</dt> 
<dd>Name of forward fasta/q file to be trimmed</dd> 
<dt>infile_2</dt> 
<dd>Name of reverse fasta/q file to be trimmed</dd> 
<dt>outfile_1</dt> 
<dd>Name of output forward fasta/q file</dd> 
<dt>outfile_2</dt> 
<dd>Name of output reverse fasta/q file</dd> 
<dt>trim_seqs</dt> 
<dd>Name of file of sequences to search for at the start of each input sequence</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--min_length</b> INT</dt> 
<dd>Minimum length of output sequences [50]</dd> 
<dt><b>--revcomp</b></dt> 
<dd>Trim the end of each sequence if it matches the reverse complement. This option is intended for PCR primer trimming</dd>
</dl>
