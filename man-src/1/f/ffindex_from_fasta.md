---
title: "ffindex_from_fasta(1)"
name: "ffindex_from_fasta"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffindex_from_fasta/"
description: "ffindex_from_fasta – populate index from FASTA file"
---

<p>ffindex_from_fasta – populate index from FASTA file</p> <h2>DESCRIPTION</h2>
<p>USAGE: ffindex_from_fasta <b>-v</b> | [-s] data_filename index_filename fasta_filename</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>sort index file</dd> 
<dt><b>-i</b></dt> 
<dd>use identifier as name (you probably want <b>-s</b> too)</dd> 
<dt><b>-n</b></dt> 
<dd>use incremental number as id (default)</dd> 
<dt><b>-v</b></dt> 
<dd>print version</dd>
</dl>
<p>ENVIRONMENT</p>
<dl> 
 
<dd>FFINDEX_MAX_INDEX_ENTRIES - allocate memory for this number of entries</dd>
</dl>
<p>Designed and implemented by Andreas Hauser &lt;andy@splashground.de&gt;.</p> <h2>BUGS</h2>
<p>User feedback is welcome, especially bugs, performance issues and last but not least convenience of the programs and API.</p>
<p>Email Andreas Hauser hauser@genzentrum.lmu.de.</p>
