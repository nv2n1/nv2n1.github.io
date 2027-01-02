---
title: "maf2anchors.pl(1)"
name: "maf2anchors-pl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maf2anchors-pl/"
description: "maf2anchors – Converts maf files into Murasaki anchor sets"
---

<p>maf2anchors -- Converts maf files into Murasaki anchor sets</p> <h2>SYNOPSIS</h2>
<pre><code>maf2anchors &lt;file.maf&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--prefix=&lt;S&gt;</dt> 
<dd>use &lt;S&gt; as a prefix for output file names (otherwise uses &lt;file.maf&gt;)</dd> 
<dt>--rifts=&lt;I&gt;</dt> 
<dd>allow up to &lt;I&gt; rifts.</dd> 
<dt>--fakeseqs</dt> 
<dd>generate fake sequence length files and sequence stubs based on sequence length data in MAF file</dd> 
<dt>--trust</dt> 
<dd>trust the comment annotation added by TBA on the second line of the file (if present) that it lists tree used in the alignment and all of the sequences involved. Defaults to on. use --notrust to distrust TBA tags (technically this data isn't part of the file format specification and is just crammed into comments that TBA produces, but might not be present or accurate on all MAF files, thus we give you the option to distrust it).</dd> 
<dt>--sort</dt> 
<dd>Sort the sequences found by --trust (so as to match the output that would have happened with --notrust).</dd>
</dl>
