---
title: "ssw-align(1)"
name: "ssw-align"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssw-align/"
description: "ssw-align – fast Smith-Waterman aligner"
---

<p>ssw-align – fast Smith-Waterman aligner</p> <h2>SYNOPSIS</h2>
<pre><code>ssw-align [options] ... &lt;target.fasta&gt; &lt;query.fasta&gt;(or &lt;query.fastq&gt;)</code></pre><h2>DESCRIPTION</h2>
<p>This command line tool uses SSW, a fast SIMD optimized alignment library, to perform alignments on input files.</p>
<p>The input files can be in FASTA or FASTQ format. Both target and query files can contain multiple sequences. Each sequence in the query file will be aligned with all sequences in the target file. If the target file has N sequences and the query file has M sequences, the results will have M*N alignments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> N</dt> 
<dd>N is a positive integer for weight match in genome sequence alignment. [default: 2]</dd> 
<dt><b>-x</b> N</dt> 
<dd>N is a positive integer. <b>-N</b> will be used as weight mismatch in genome sequence alignment. [default: 2]</dd> 
<dt><b>-o</b> N</dt> 
<dd>N is a positive integer. <b>-N</b> will be used as the weight for the gap opening. [default: 3]</dd> 
<dt><b>-e</b> N</dt> 
<dd>N is a positive integer. <b>-N</b> will be used as the weight for the gap extension. [default: 1]</dd> 
<dt><b>-p</b></dt> 
<dd>Do protein sequence alignment. Without this option, the ssw_test will do genome sequence alignment.</dd>
</dl>
<p><b>-a</b> FILE FILE is either the Blosum or Pam weight matrix. [default: Blosum50]</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Return the alignment path.</dd> 
<dt><b>-f</b> N</dt> 
<dd>N is a positive integer. Only output the alignments with the Smith-Waterman score &gt;= N.</dd> 
<dt><b>-r</b></dt> 
<dd>The best alignment will be picked between the original read alignment and the reverse complement read alignment.</dd> 
<dt><b>-s</b></dt> 
<dd>Output in SAM format. [default: no header]</dd> 
<dt><b>-h</b></dt> 
<dd>If <b>-s</b> is used, include header in SAM output.</dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>The software can output SAM format or BLAST like format results. For a specification of the SAM format, please see http://samtools.sourceforge.net/SAM1.pdf. The additional optional field &quot;ZS&quot; indicates the suboptimal alignment score.</p>
