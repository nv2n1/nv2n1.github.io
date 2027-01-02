---
title: "Bio::Roary::AnalyseGroups(3)"
name: "bio-roary-analysegroups"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-analysegroups/"
description: "Bio::Roary::AnalyseGroups – Take in a groups file and the original FASTA files and create plots and stats"
---

<p>Bio::Roary::AnalyseGroups – Take in a groups file and the original FASTA files and create plots and stats</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a groups file and the original FASTA files and create plots and stats
use Bio::Roary::AnalyseGroups;
   my $plot_groups_obj = Bio::Roary::AnalyseGroups-&gt;new(
       fasta_files      =&gt; $fasta_files,
       groups_filename  =&gt; $groups_filename,
       output_filename  =&gt; $output_filename
     );
   $plot_groups_obj-&gt;create_plots();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
