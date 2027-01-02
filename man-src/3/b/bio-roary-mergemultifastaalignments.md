---
title: "Bio::Roary::MergeMultifastaAlignments(3)"
name: "bio-roary-mergemultifastaalignments"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-mergemultifastaalignments/"
description: "Bio::Roary::MergeMultifastaAlignments – Merge multifasta alignment files with equal numbers of sequences."
---

<p>Bio::Roary::MergeMultifastaAlignments – Merge multifasta alignment files with equal numbers of sequences.</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Merge multifasta alignment files with equal numbers of sequences.So each sequence in each file gets concatenated together. It is assumed the sequences are in the correct order.
use Bio::Roary::MergeMultifastaAlignments;
   my $obj = Bio::Roary::MergeMultifastaAlignments-&gt;new(
     multifasta_files =&gt; [],
     output_filename  =&gt; 'output_merged.aln'
   );
   $obj-&gt;merge_files;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
