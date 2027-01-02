---
title: "Bio::Roary::IterativeCdhit(3)"
name: "bio-roary-iterativecdhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-iterativecdhit/"
description: "Bio::Roary::IterativeCdhit – Run CDhit iteratively with reducing thresholds, removing full clusters each time"
---

<p>Bio::Roary::IterativeCdhit – Run CDhit iteratively with reducing thresholds, removing full clusters each time</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Run CDhit iteratively with reducing thresholds, removing full clusters each time
use Bio::Roary::IterativeCdhit;
   my $obj = Bio::Roary::IterativeCdhit-&gt;new(
     output_cd_hit_filename   =&gt; 'output_cd_hit_filename.fa',
     output_combined_filename =&gt; 'output_combined_filename.fa',
     number_of_input_files     =&gt; 5,
     output_filtered_clustered_fasta= &gt; 'output_filtered_clustered_fasta.fa',
   );
   $obj-&gt;run;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
