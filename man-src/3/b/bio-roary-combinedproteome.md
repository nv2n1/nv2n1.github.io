---
title: "Bio::Roary::CombinedProteome(3)"
name: "bio-roary-combinedproteome"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-combinedproteome/"
description: "Bio::Roary::CombinedProteome – Take in multiple FASTA sequences containing proteomes and concat them together and output a FASTA file, filtering out more than 5% X's"
---

<p>Bio::Roary::CombinedProteome – Take in multiple FASTA sequences containing proteomes and concat them together and output a FASTA file, filtering out more than 5% X's</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in multiple FASTA sequences containing proteomes and concat them together and output a FASTA file, filtering out more than 5% X's
use Bio::Roary::CombinedProteome;
   my $obj = Bio::Roary::CombinedProteome-&gt;new(
     proteome_files   =&gt; ['abc.fa','efg.fa'],
     output_filename   =&gt; 'example_output.fa',
     maximum_percentage_of_unknowns =&gt; 5.0,
   );
   $obj-&gt;create_combined_proteome_file;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
