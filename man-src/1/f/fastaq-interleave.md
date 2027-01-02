---
title: "fastaq-interleave(1)"
name: "fastaq-interleave"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-interleave/"
description: "fastaq_interleave – Interleaves two files, output is alternating between fwd/rev reads"
---

<p>fastaq_interleave – Interleaves two files, output is alternating between fwd/rev reads</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_interleave &lt;infile_1&gt; &lt;infile_2&gt; &lt;outfile&gt;</p>
<p>Interleaves two files, output is alternating between fwd/rev reads</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile_1</dt> 
<dd>Name of first input file</dd> 
<dt>infile_2</dt> 
<dd>Name of second input file</dd> 
<dt>outfile</dt> 
<dd>Name of output file of interleaved reads</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--suffix1</b> SUFFIX1</dt> 
<dd>Suffix to add to all names from infile_1 (if suffix not already present)</dd> 
<dt><b>--suffix2</b> SUFFIX2</dt> 
<dd>Suffix to add to all names from infile_2 (if suffix not already present)</dd>
</dl>
