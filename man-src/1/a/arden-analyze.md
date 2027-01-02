---
title: "arden-analyze(1)"
name: "arden-analyze"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arden-analyze/"
description: "arden-analyze – analyze the results of the artificial reference genome mapping"
---

<p>arden-analyze – analyze the results of the artificial reference genome mapping</p> <h2>SYNOPSIS</h2>
<pre><code>arden-analyze [options] [INPUT FILE] [OUTPUTFOLDER] ...</code></pre><h2>DESCRIPTION</h2>
<p>Script to analyze the results of the artificial reference genome mapping. This script identifies the putative TPs / FPs on a specific data set (reads).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>OUTPUTFOLDER</i></dt> 
<dd>path to output destination folder.</dd> 
<dt><i>INPUT FILE</i></dt> 
<dd>ppath to ini file. To get the required format have a look at the example files.</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b> PHRED, <b>--phred</b>=<i>PHRED</i></dt> 
<dd>Specify the PHRED encoding of the input reads i.e. Illumina 1.3+ = <b>-p</b> 33.[default: 33]</dd> 
<dt><b>-r</b> RANK, <b>--internalrank</b>=<i>RANK</i></dt> 
<dd>Use internal ranking for reads (needed if the read names cannot be lexicographically be sorted in the same way in python and your OS by sam tools).[default:1]</dd>
</dl>
