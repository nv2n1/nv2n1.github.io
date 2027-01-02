---
title: "Bio::Roary::FilterFullClusters(3)"
name: "bio-roary-filterfullclusters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-filterfullclusters/"
description: "Bio::Roary::FilterFullClusters – Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters"
---

<p>Bio::Roary::FilterFullClusters – Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take an a clusters file from CD-hit and the fasta file and output a fasta file without full clusters
use Bio::Roary::FilterFullClusters;
   my $obj = Bio::Roary::FilterFullClusters-&gt;new(
       clusters_filename        =&gt; $cluster_file,
       fasta_file           =&gt; $fasta_file,
       number_of_input_files =&gt; 10,
       output_file =&gt; 'filtered_file'
     );
   $obj-&gt;filter_full_clusters_from_fasta();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
