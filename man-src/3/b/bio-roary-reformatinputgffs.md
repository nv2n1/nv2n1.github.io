---
title: "Bio::Roary::ReformatInputGFFs(3)"
name: "bio-roary-reformatinputgffs"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-reformatinputgffs/"
description: "Bio::Roary::ReformatInputGFFs – Take in gff files and add suffix where a gene id is seen twice"
---

<p>Bio::Roary::ReformatInputGFFs – Take in gff files and add suffix where a gene id is seen twice</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in gff files and add suffix where a gene id is seen twice
use Bio::Roary::ReformatInputGFFs;
   my $obj = Bio::Roary::PrepareInputFiles-&gt;new(
     gff_files   =&gt; ['abc.gff','ddd.faa'],
   );
   $obj-&gt;fix_duplicate_gene_ids;
   $obj-&gt;fixed_gff_files;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
