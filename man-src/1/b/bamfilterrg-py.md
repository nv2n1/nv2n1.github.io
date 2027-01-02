---
title: "bamfilterrg.py(1)"
name: "bamfilterrg-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bamfilterrg-py/"
description: "bamfilterrg.py – filter readgroup(s) from a BAM file"
---

<p>bamfilterrg.py – filter readgroup(s) from a BAM file</p> <h2>SYNOPSIS</h2>
<pre><code>bamfilterrg.py [-h] [-i BAM] [-r STR] [-n INT] [-S] [-b] [-u]</code></pre><h2>DESCRIPTION</h2>
<p>filter readgroup(s) from a BAM file</p> <h2>OPTIONS</h2> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b> BAM, <b>--input</b> BAM</dt> 
<dd>Input BAM file</dd> 
<dt><b>-r</b> STR, <b>--readgroup</b> STR</dt> 
<dd>Read group(s) to extract (comma separated)</dd> 
<dt><b>-n</b> INT</dt> 
<dd>Output first n alignments and quit</dd> 
<dt><b>-S</b></dt> 
<dd>Input is SAM format</dd> 
<dt><b>-b</b></dt> 
<dd>Output BAM format</dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed BAM format (implies <b>-b</b>)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
