---
title: "xtractore(1)"
name: "xtractore"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtractore/"
description: "xtractore – extract sequences corresponding to annotated features from the given sequence file"
---

<p>xtractore – extract sequences corresponding to annotated features from the given sequence file</p> <h2>SYNOPSIS</h2>
<pre><code>xtractore [options] features.gff3 sequences.fasta</code></pre><h2>DESCRIPTION</h2>
<p>Options:</p>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>print debugging output</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>print this help message and exit</dd> 
<dt><b>-i</b>|--idfile: FILE</dt> 
<dd>file containing a list of feature IDs (1 per line with no spaces); if provided, only features with IDs in this file will be extracted</dd> 
<dt><b>-o</b>|--outfile: FILE</dt> 
<dd>file to which output sequences will be written; default is terminal (stdout)</dd> 
<dt><b>-t</b>|--type: STRING</dt> 
<dd>feature type to extract; can be used multiple times to extract features of multiple types</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>print version number and exit</dd> 
<dt><b>-V</b>|--verbose</dt> 
<dd>print verbose warning and error messages</dd> 
<dt><b>-w</b>|--width: INT</dt> 
<dd>width of each line of sequence in the Fasta output; default is 80; set to 0 for no formatting</dd>
</dl>
