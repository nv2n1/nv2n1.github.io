---
title: "bamtofastq.py(1)"
name: "bamtofastq-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bamtofastq-py/"
description: "bamtofastq.py – Convert a coordinate sorted BAM file to FASTQ"
---

<p>bamtofastq.py – Convert a coordinate sorted BAM file to FASTQ</p> <h2>SYNOPSIS</h2>
<pre><code>bamtofastq.py [-h] [-r STR] [-n] [-S] [-H FILE] [BAM [BAM ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Convert a coordinate sorted BAM file to FASTQ (ignores unpaired reads)</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>BAM</dt> 
<dd>Input BAM file(s). If absent then defaults to stdin.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b> STR, <b>--readgroup</b> STR</dt> 
<dd>Read group(s) to extract (comma separated)</dd> 
<dt><b>-n</b>, <b>--rename</b></dt> 
<dd>Rename reads</dd> 
<dt><b>-S</b>, <b>--is_sam</b></dt> 
<dd>Input is SAM format</dd> 
<dt><b>-H</b> FILE, <b>--header</b> FILE</dt> 
<dd>Write BAM header to file</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
