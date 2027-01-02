---
title: "GO::Metadata::Panther(3)"
name: "go-metadata-panther"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-metadata-panther/"
description: "GO::Metadata::Panther – Species info for data used by Panther Clusters"
---

<p>GO::Metadata::Panther – Species info for data used by Panther Clusters</p> <h2>SYNOPSIS</h2>
<pre><code> use GO::Metadata::Panther;
 my $s = GO::Metadata::Panther-&gt;code('YEAST');</code></pre><h2>DESCRIPTION</h2>
<p>Inherits functions from GO::Metadata::UniProt::Species.</p>
<p>Accesses information related to species in the Panther <i>seq2pthr.gz</i> file. This file can be fetched from: &lt;ftp://ftp.pantherdb.org/genome/pthr7.0/&gt;</p> <h3>Exportable Subroutines</h3>
<dl> 
<dt><b>panther_codes()</b></dt> 
<dd>Returns the list of UniProt species codes that are used in Panther clusters.</dd> 
<dt>GO::Metadata::Panther-&gt;<b>panther_all()</b></dt> 
<dd>Returns a list of &quot;GO::Metadata::Panther&quot; objects that are used in Panther clusters.</dd> 
<dt>valid_codes(...)</dt> 
<dd>Returns a true value in every argument is a UniProt species code used in Panther cluster. Otherwise returns false.</dd>
</dl> <h3>OO Function</h3>
<dl> 
<dt>GO::Metadata::Panther-&gt;new(...);</dt> 
<dd>This basically hands things off to GO::Metadata::UniProt::Species's new function. Populates that with other Panther/GO specific information, and does some error correction.</dd> 
<dt>$s-&gt;<b>ncbi_taxa_ids()</b></dt> 
<dd>Returns the list of NCBI taxa identifiers associated with the UniProt species code. In a perfect word this will only every return one value. In any case, the first value will be the actual numeric identifier associated.</dd> 
<dt>$s-&gt;<b>prefers()</b></dt> 
<dd>Returns a list of id types (generally to be populated in &quot;dbxref.xref_dbname&quot;) in order of preference of use. If a null list, we have never encountered a conflict that needed resolving.</dd>
</dl> <h3>SEE ALSO</h3>
<p>GO::Metadata::UniProt::Species</p> <h3>AUTHOR</h3>
<p>Sven Heinicke &lt;sven@genomics.princeton.edu&lt;/gt&gt;</p>
