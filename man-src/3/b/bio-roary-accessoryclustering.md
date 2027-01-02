---
title: "Bio::Roary::AccessoryClustering(3)"
name: "bio-roary-accessoryclustering"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-accessoryclustering/"
description: "Bio::Roary::AccessoryClustering – Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters"
---

<p>Bio::Roary::AccessoryClustering – Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters
use Bio::Roary::AccessoryClustering;
   my $obj = Bio::Roary::AccessoryClustering-&gt;new(
       input_file        =&gt; 'accessory_binary_genes.fa',
       identity           =&gt; 0.96,
       cpus =&gt; 10,
     );
   $obj-&gt;sample_weights();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
