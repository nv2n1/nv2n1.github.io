---
title: "seqtk(1)"
name: "seqtk"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seqtk/"
description: "seqtk – sampling, trimming, fastq2fasta, subsequence, reverse complement"
---

<p>seqtk – sampling, trimming, fastq2fasta, subsequence, reverse complement</p> <h2>SYNOPSIS</h2>
<pre><code>seqtk &lt;command&gt; &lt;arguments&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Currently, seqtk supports quality based trimming with the phred algorithm, converting fastq to fasta, reverse complementing sequences, extracting or masking subsequences in regions given in a BED/name list file, and more. It contains a subsampling module to sample exactly n sequences or a fraction of sequences.</p>
<p>Seqtk supports both fasta and fastq input files, which can be optionally gzip compressed.</p> <h2>COMMANDS</h2>
<p>Command: seq common transformation of FASTA/Q</p>
<dl> 
<dt><i>comp</i></dt> 
<dd>get the nucleotide composition of FASTA/Q</dd> 
<dt><i>sample</i></dt> 
<dd>subsample sequences</dd> 
<dt><i>subseq</i></dt> 
<dd>extract subsequences from FASTA/Q</dd> 
<dt><i>trimfq</i></dt> 
<dd>trim FASTQ using the Phred algorithm</dd> 
<dt><i>hety</i></dt> 
<dd>regional heterozygosity</dd> 
<dt><i>mutfa</i></dt> 
<dd>point mutate FASTA at specified positions</dd> 
<dt><i>mergefa</i></dt> 
<dd>merge two FASTA/Q files</dd> 
<dt><i>randbase</i></dt> 
<dd>choose a random base from hets</dd> 
<dt><i>cutN</i></dt> 
<dd>cut sequence at long N</dd> 
<dt><i>listhet</i></dt> 
<dd>extract the position of each het</dd>
</dl>
