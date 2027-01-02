---
title: "Bio::Roary::OrderGenes(3)"
name: "bio-roary-ordergenes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-ordergenes/"
description: "Bio::Roary::OrderGenes – Take in GFF files and create a matrix of what genes are beside what other genes"
---

<p>Bio::Roary::OrderGenes – Take in GFF files and create a matrix of what genes are beside what other genes</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in the analyse groups and create a matrix of what genes are beside what other genes
use Bio::Roary::OrderGenes;
   my $obj = Bio::Roary::OrderGenes-&gt;new(
     analyse_groups_obj =&gt; $analyse_groups_obj,
     gff_files =&gt; ['file1.gff','file2.gff']
   );
   $obj-&gt;groups_to_contigs;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
