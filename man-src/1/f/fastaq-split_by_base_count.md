---
title: "fastaq-split_by_base_count(1)"
name: "fastaq-split_by_base_count"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-split_by_base_count/"
description: "fastaq_split_by_base_count – Split multi sequence file into separate files"
---

<p>fastaq_split_by_base_count – Split multi sequence file into separate files</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_split_by_base_count [options] &lt;infile&gt; &lt;outprefix&gt; &lt;max_bases&gt;</p>
<p>Splits a multi sequence file into separate files. Does not split sequences. Puts up to max_bases into each split file. The exception is that any sequence longer than max_bases is put into its own file.</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file to be split</dd> 
<dt>outprefix</dt> 
<dd>Name of output file</dd> 
<dt>max_bases</dt> 
<dd>Max bases in each output split file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--max_seqs</b> INT</dt> 
<dd>Max number of sequences in each output split file [no limit]</dd>
</dl>
