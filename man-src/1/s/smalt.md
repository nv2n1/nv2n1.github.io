---
title: "smalt(1)"
name: "smalt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smalt/"
description: "smalt – Sequence Mapping and Alignment Tool"
---

<p>smalt – Sequence Mapping and Alignment Tool</p> <h2>DESCRIPTION</h2>
<p>SMALT efficiently aligns DNA sequencing reads with a reference genome. It Reads from a wide range of sequencing platforms, for example Illumina, Roche-454, Ion Torrent, PacBio or ABI-Sanger, can be processed including paired reads.</p>
<p>The software employs a perfect hash index of short words (&lt; 20 nucleotides long), sampled at equidistant steps along the genomic reference sequences.</p>
<p>For each read, potentially matching segments in the reference are identified from seed matches in the index and subsequently aligned with the read using a banded Smith-Waterman algorithm.</p>
<p>The best gapped alignments of each read is reported including a score for the reliability of the best mapping. The user can adjust the trade-off between sensitivity and speed by tuning the length and spacing of the hashed words.</p>
<p>A mode for the detection of split (chimeric) reads is provided. Multi-threaded program execution is supported.</p> <h2>SYNOPSIS</h2>
<p>smalt &lt;task&gt; [TASK_OPTIONS] [&lt;index_name&gt; &lt;file_name_A&gt; [&lt;file_name_B&gt;]]</p><h3>Available tasks:</h3><dl> 
<dt>smalt check</dt> 
<dd>- checks FASTA/FASTQ input</dd> 
<dt>smalt help</dt> 
<dd>- prints a brief summary of this software</dd> 
<dt>smalt index</dt> 
<dd>- builds an index of k-mer words for the reference</dd> 
<dt>smalt map</dt> 
<dd>- maps single or paired reads onto the reference</dd> 
<dt>smalt sample</dt> 
<dd>- sample insert sizes for paired reads</dd>
<dd>smalt version - prints version information</dd></dl><h3>Help on individual tasks:</h3><dl> 
 
<dd>smalt &lt;task&gt; <b>-H</b></dd>
</dl>
