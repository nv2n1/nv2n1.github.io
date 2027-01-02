---
title: "fastaq-chunker(1)"
name: "fastaq-chunker"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-chunker/"
description: "fastaq_chunker – Splits sequences into equal sized chunks"
---

<p>fastaq_chunker – Splits sequences into equal sized chunks</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_chunker [options] &lt;infile&gt; &lt;out&gt; &lt;chunk size&gt; &lt;tolerance&gt;</p>
<p>Splits a multi sequence file into separate files. Splits sequences into chunks of a fixed size. Aims for chunk_size chunks in each file, but allows a little extra, so chunk can be up to (chunk_size + tolerance), to prevent tiny chunks made from the ends of sequences</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file to be split</dd> 
<dt>out</dt> 
<dd>Prefix of output file. If <b>--onefile</b> used, then name of single output file</dd> 
<dt>chunk_size</dt> 
<dd>Size of each chunk</dd> 
<dt>tolerance</dt> 
<dd>Tolerance allowed in chunk size</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--onefile</b></dt> 
<dd>Output all the sequences in one file</dd> 
<dt><b>--skip_all_Ns</b></dt> 
<dd>Do not output any sequence that consists of all Ns</dd>
</dl>
