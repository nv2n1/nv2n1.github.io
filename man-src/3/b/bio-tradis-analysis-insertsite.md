---
title: "Bio::Tradis::Analysis::InsertSite(3)"
name: "bio-tradis-analysis-insertsite"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-analysis-insertsite/"
description: "InsertSite.pm – Take in a bam file and plot the start position of each read"
---

<p>Bio::Tradis::Analysis::InsertSite – Take in a bam file and plot the start position of each read</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Takes in a mapped BAM file and plot the start position of each read</p><pre><code>   use Bio::Tradis::Analysis::InsertSite;
   my $insertsite_plots_from_bam = Bio::Tradis::Analysis::InsertSite-&gt;new(
      filename =&gt; 'my_file.bam',
      output_base_filename =&gt; 'my_output_file'
     );
   $insertsite_plots_from_bam-&gt;create_plots();</code></pre><h2>NAME</h2>
<p>InsertSite.pm - Take in a bam file and plot the start position of each read</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
