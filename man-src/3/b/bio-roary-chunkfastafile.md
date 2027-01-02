---
title: "Bio::Roary::ChunkFastaFile(3)"
name: "bio-roary-chunkfastafile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-chunkfastafile/"
description: "Bio::Roary::ChunkFastaFile – Take in a FASTA file and chunk it up into smaller pieces."
---

<p>Bio::Roary::ChunkFastaFile – Take in a FASTA file and chunk it up into smaller pieces.</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a FASTA file and chunk it up into smaller pieces.
use Bio::Roary::ChunkFastaFile;
   my $obj = Bio::Roary::ChunkFastaFile-&gt;new(
     fasta_file   =&gt; 'abc.fa',
   );
   $obj-&gt;sequence_file_names;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
