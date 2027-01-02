---
title: "bamgroupreads.py(1)"
name: "bamgroupreads-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bamgroupreads-py/"
description: "bamgroupreads.py – Group BAM file by read IDs without sorting"
---

<p>bamgroupreads.py – Group BAM file by read IDs without sorting</p> <h2>SYNOPSIS</h2>
<pre><code>bamgroupreads.py [-h] [-i BAM] [-r STR] [-d] [-f] [-S] [-b] [-u] [-M]</code></pre><h2>DESCRIPTION</h2>
<p>Group BAM file by read IDs without sorting</p> <h2>OPTIONS</h2> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b> BAM, <b>--input</b> BAM</dt> 
<dd>Input BAM file</dd> 
<dt><b>-r</b> STR, <b>--readgroup</b> STR</dt> 
<dd>Read group(s) to extract (comma separated)</dd> 
<dt><b>-d</b>, <b>--reset_dups</b></dt> 
<dd>Reset duplicate flags</dd> 
<dt><b>-f</b>, <b>--fix_flags</b></dt> 
<dd>Fix mate flags for secondary reads</dd> 
<dt><b>-S</b></dt> 
<dd>Input is SAM format</dd> 
<dt><b>-b</b></dt> 
<dd>Output BAM format</dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed BAM format (implies <b>-b</b>)</dd> 
<dt><b>-M</b></dt> 
<dd>split reads are flagged as secondary, not supplementary. For compatibility with legacy BWA-MEM &quot;-M&quot; flag</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
