---
title: "fastaq-add_indels(1)"
name: "fastaq-add_indels"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-add_indels/"
description: "fastaq_add_indels – Deletes or inserts bases at given position(s)"
---

<p>fastaq_add_indels – Deletes or inserts bases at given position(s)</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_add_indels [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Deletes or inserts bases at given position(s)</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b>, <b>--delete</b> Name:start:bases</dt> 
<dd>Delete the given bases from the given sequence. Format same as samtools view: name:start-end. This option can be used multiple times (once for each region to delete). Overlapping coords will be merged before deleting</dd> 
<dt><b>--delete_range</b> P,start,step</dt> 
<dd>Deletes bases starting at position P in each sequence of the input file. Deletes start + (n-1)*step bases from sequence n.</dd> 
<dt><b>-i</b>, <b>--insert</b> Name:start:bases</dt> 
<dd>Insert a random string of bases at the given position. Format is name:position:number_to_add. Bases are added after the position. This option can be used multiple times</dd> 
<dt><b>--insert_range</b> P,start,step</dt> 
<dd>Inserts random bases starting after position P in each sequence of the input file. Inserts start + (n-1)*step bases into sequence n.</dd>
</dl>
