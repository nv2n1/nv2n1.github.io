---
title: "bamtools(1)"
name: "bamtools"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bamtools/"
description: "bamtools – toolkit for manipulating BAM (genome alignment) files"
---

<p>bamtools – toolkit for manipulating BAM (genome alignment) files</p> <h2>SYNOPSIS</h2>
<pre><code>bamtools [--help] COMMAND [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>BamTools facilitates research analysis and data management using BAM files. It copes with the enormous amount of data produced by current sequencing technologies that is typically stored in compressed, binary formats that are not easily handled by the text-based parsers commonly used in bioinformatics research.</p> <h2>OPTIONS</h2>
<dl> 
<dt>convert</dt> 
<dd>Converts between BAM and a number of other formats</dd> 
<dt>count</dt> 
<dd>Prints number of alignments in BAM file(s)</dd> 
<dt>coverage</dt> 
<dd>Prints coverage statistics from the input BAM file</dd> 
<dt>filter</dt> 
<dd>Filters BAM file(s) by user-specified criteria</dd> 
<dt>header</dt> 
<dd>Prints BAM header information</dd> 
<dt>index</dt> 
<dd>Generates index for BAM file</dd> 
<dt>merge</dt> 
<dd>Merge multiple BAM files into single file</dd> 
<dt>random</dt> 
<dd>Select random alignments from existing BAM file(s), intended more as a testing tool.</dd> 
<dt>resolve</dt> 
<dd>Resolves paired-end reads (marking the IsProperPair flag as needed)</dd> 
<dt>revert</dt> 
<dd>Removes duplicate marks and restores original base qualities</dd> 
<dt>sort</dt> 
<dd>Sorts the BAM file according to some criteria</dd> 
<dt>split</dt> 
<dd>Splits a BAM file on user-specified property, creating a new BAM output file for each value found</dd> 
<dt>stats</dt> 
<dd>Prints some basic statistics from input BAM file(s)</dd>
</dl>
<p>See 'bamtools help COMMAND' for more information on a specific command.</p>
