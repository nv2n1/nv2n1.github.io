---
title: "extractTranscriptInfo(1)"
name: "extracttranscriptinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extracttranscriptinfo/"
description: "extractTranscriptInfo.py – extracts information about transcripts from reference Fasta file"
---

<p>extractTranscriptInfo.py – extracts information about transcripts from reference Fasta file</p> <h2>SYNOPSIS</h2>
<pre><code>extractTranscriptInfo.py [options] &lt;inputFile&gt; &lt;outputFile&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>This program extracts information about transcripts from reference Fasta file. This is partially replaced by using SAM header, which however does not include information about transcript-gene grouping. Current version of parseAlignment extracts this information from a reference sequence file (making this script obsolete).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>-t</b> TYPE, <b>--type</b>=<i>TYPE</i></dt> 
<dd>Type of file to parse: ensembl, cuff, other</dd>
</dl>
