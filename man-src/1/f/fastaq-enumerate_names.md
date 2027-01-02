---
title: "fastaq-enumerate_names(1)"
name: "fastaq-enumerate_names"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-enumerate_names/"
description: "fastaq_enumerate_names – Renames sequences in a file, calling them 1,2,3... etc"
---

<p>fastaq_enumerate_names – Renames sequences in a file, calling them 1,2,3... etc</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_enumerate_names [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Renames sequences in a file, calling them 1,2,3... etc</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of fasta/q file to be read</dd> 
<dt>outfile</dt> 
<dd>Name of output fasta/q file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--start_index</b> START_INDEX</dt> 
<dd>Starting number [1]</dd> 
<dt><b>--rename_file</b> RENAME_FILE</dt> 
<dd>If used, will write a file of old name to new name</dd> 
<dt><b>--keep_suffix</b></dt> 
<dd>Use this to keep a <i>/1</i> or <i>/2</i> suffix at the end of each name</dd> 
<dt><b>--suffix</b> SUFFIX</dt> 
<dd>Add the given string to the end of every name</dd>
</dl>
