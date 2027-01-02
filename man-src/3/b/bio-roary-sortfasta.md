---
title: "Bio::Roary::SortFasta(3)"
name: "bio-roary-sortfasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-sortfasta/"
description: "Bio::Roary::SortFasta – sort a fasta file by name"
---

<p>Bio::Roary::SortFasta – sort a fasta file by name</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>sort a fasta file by name
use Bio::Roary::SortFasta;
   my $obj = Bio::Roary::SortFasta-&gt;new(
     input_filename   =&gt; 'infasta.fa',
   );
   $obj-&gt;sort_fasta-&gt;replace_input_with_output_file;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
