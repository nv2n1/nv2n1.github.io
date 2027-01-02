---
title: "Bio::Roary::GroupStatistics(3)"
name: "bio-roary-groupstatistics"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-groupstatistics/"
description: "Bio::Roary::GroupStatistics – Add labels to the groups"
---

<p>Bio::Roary::GroupStatistics – Add labels to the groups</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Add labels to the groups
use Bio::Roary::GroupStatistics;
   my $obj = Bio::Roary::GroupStatistics-&gt;new(
     output_filename =&gt; 'group_statitics.csv',
     annotate_groups_obj =&gt; $annotate_groups_obj,
     analyse_groups_obj  =&gt; $analyse_groups_obj
   );
   $obj-&gt;create_spreadsheet;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
