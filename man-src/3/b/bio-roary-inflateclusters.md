---
title: "Bio::Roary::InflateClusters(3)"
name: "bio-roary-inflateclusters"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-inflateclusters/"
description: "Bio::Roary::InflateClusters – Take the clusters file from cd-hit and use it to inflate the output of MCL"
---

<p>Bio::Roary::InflateClusters – Take the clusters file from cd-hit and use it to inflate the output of MCL</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take the clusters file from cd-hit and use it to inflate the output of MCL
use Bio::Roary::InflateClusters;
   my $obj = Bio::Roary::InflateClusters-&gt;new(
     clusters_filename  =&gt; 'example.clstr',
     mcl_filename       =&gt; 'example.mcl',
     output_file        =&gt; 'example.output'
   );
   $obj-&gt;inflate;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
