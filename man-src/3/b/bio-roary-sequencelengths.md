---
title: "Bio::Roary::SequenceLengths(3)"
name: "bio-roary-sequencelengths"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-sequencelengths/"
description: "Bio::Roary::SequenceLengths – Take in a fasta file and create a hash with the length of each sequence"
---

<p>Bio::Roary::SequenceLengths – Take in a fasta file and create a hash with the length of each sequence</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Add labels to the groups
use Bio::Roary::SequenceLengths;
   my $obj = Bio::Roary::SequenceLengths-&gt;new(
     fasta_file   =&gt; 'abc.fa',
   );
   $obj-&gt;sequence_lengths;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
