---
title: "Bio::Roary::External::IterativeCdhit(3)"
name: "bio-roary-external-iterativecdhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-iterativecdhit/"
description: "Bio::Roary::External::IterativeCdhit – Iteratively run CDhit"
---

<p>Bio::Roary::External::IterativeCdhit – Iteratively run CDhit</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Iteratively run CDhit</p><pre><code>   use Bio::Roary::External::IterativeCdhit;
   
   my $seg= Bio::Roary::External::IterativeCdhit-&gt;new(
     output_cd_hit_filename =&gt; '',
     output_combined_filename  =&gt; '',
     number_of_input_files =&gt; 10, 
     output_filtered_clustered_fasta  =&gt; '',
   );
   
   $seg-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
