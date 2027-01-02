---
title: "Bio::Roary::ExtractProteomeFromGFFs(3)"
name: "bio-roary-extractproteomefromgffs"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-extractproteomefromgffs/"
description: "Bio::Roary::ExtractProteomeFromGFFs – Take in GFF files and create protein sequences in FASTA format"
---

<p>Bio::Roary::ExtractProteomeFromGFFs – Take in GFF files and create protein sequences in FASTA format</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in GFF files and create protein sequences in FASTA format
use Bio::Roary::ExtractProteomeFromGFFs;
   my $plot_groups_obj = Bio::Roary::ExtractProteomeFromGFFs-&gt;new(
       gff_files        =&gt; $fasta_files,
     );
   $plot_groups_obj-&gt;fasta_files();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
