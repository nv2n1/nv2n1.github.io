---
title: "Bio::Roary::LookupGeneFiles(3)"
name: "bio-roary-lookupgenefiles"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-lookupgenefiles/"
description: "Bio::Roary::LookupGeneFiles – Take in an ordering of genes and a directory and return an ordered list of file locations"
---

<p>Bio::Roary::LookupGeneFiles – Take in an ordering of genes and a directory and return an ordered list of file locations</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in an ordering of genes and a directory and return an ordered list of file locations
use Bio::Roary::LookupGeneFiles;
   my $obj = Bio::Roary::LookupGeneFiles-&gt;new(
       multifasta_directory        =&gt; 'pan_genome_sequences',
       ordered_genes           =&gt; ['gene5','gene2','gene3'],
     );
   $obj-&gt;ordered_gene_files();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
