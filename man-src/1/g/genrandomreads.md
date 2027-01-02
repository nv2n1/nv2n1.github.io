---
title: "genRandomReads(1)"
name: "genrandomreads"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genrandomreads/"
description: "genRandomReads – toolkit for processing next-gen sequencing data"
---

<p>genRandomReads – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>Error: a transcript file must be provide. Error: the output prefix must be provide. Error: the wanted expression levels must be provided. Warning: no read number is specified. Generating one million reads.</p>
<p>Usage:</p>
<dl> 
 
<dd>For scanning a FASTA/gz file:</dd> 
 
<dd><i>/usr/lib/subread/genRandomReads</i> <b>--summarizeFasta</b> \</dd>
</dl>
<p><b>--transcriptFasta</b> &lt;file&gt; <b>--outputPrefix</b> &lt;string&gt; [--simpleTranscriptId]</p>
<dl> 
 
<dd>For generating read/pairs:</dd> 
 
<dd><i>/usr/lib/subread/genRandomReads</i> <b>--transcriptFasta</b> &lt;file&gt;\</dd>
</dl>
<p><b>--outputPrefix</b> &lt;string&gt; <b>--expressionLevels</b> &lt;file&gt; [other options]</p>
<dl> 
<dt><b>--summarizeFasta</b></dt> 
<dd>Only output the transcript names and lengths.</dd> 
<dt><b>--transcriptFasta</b> &lt;file&gt;</dt> 
<dd>The transcript database in FASTA/gz format.</dd> 
<dt><b>--outputPrefix</b> &lt;string&gt;</dt> 
<dd>The prefix of the output files.</dd> 
<dt><b>--totalReads</b></dt> 
<dd>&lt;int&gt; Total read/pairs in output.</dd> 
<dt><b>--expressionLevels</b> &lt;file&gt;</dt> 
<dd>Two column table delimited by &lt;TAB&gt;, giving the wanted TPM values. Columns: TranscriptID and TPM</dd> 
<dt><b>--readLen</b> &lt;int&gt;</dt> 
<dd>The length of the output reads. 100 by default.</dd> 
<dt><b>--totalReads</b> &lt;int&gt;</dt> 
<dd>Total read/pairs in the output.</dd> 
<dt><b>--randSeed</b> &lt;int64&gt;</dt> 
<dd>Seed to generate random numbers. UNIXTIME is used as the random seed by default.</dd> 
<dt><b>--qualityRefFile</b> &lt;file&gt;</dt> 
<dd>A textual file containing Phred+33 quanlity strings for simulating sequencing errors. The quality strings have to have the same length as the output reads. No sequencing errors are simulated when this option is omitted.</dd> 
<dt><b>--floorStrategy</b></dt> 
<dd>How to deal with round-up errors. 'FLOOR': generate less than wanted reads; 'RANDOM': randomly assign margin reads to transcripts; 'ITERATIVE': find the best M value to have ~N reads.</dd> 
<dt><b>--pairedEnd</b></dt> 
<dd>Generate paired-end reads.</dd>
</dl>
<p><b>--insertionLenMean</b> &lt;float&gt;,--insertionLenSigma &lt;float&gt;,--insertionLenMin &lt;int&gt;,</p>
<dl> 
<dt><b>--insertionLenMax</b> &lt;int&gt;</dt> 
<dd>Parameters of a truncated normal distribution for deciding insertion lengths of paired-end reads. Default values: mean=160, sigma=30, min=110, max=400</dd> 
<dt><b>--simpleTranscriptId</b></dt> 
<dd>Truncate transcript names to the first '|' or space.</dd> 
<dt><b>--truthInReadNames</b></dt> 
<dd>Encode the true locations of reads in read names.</dd> 
<dt><b>--noActualReads</b></dt> 
<dd>Do not actually generate reads in fastq.gz files.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
