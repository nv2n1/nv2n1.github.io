---
title: "Bio::Roary::Output::EmblGroups(3)"
name: "bio-roary-output-emblgroups"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-emblgroups/"
description: "Bio::Roary::Output::EmblGroups – Create a tab/embl file with the features for drawing pretty pictures"
---

<p>Bio::Roary::Output::EmblGroups – Create a tab/embl file with the features for drawing pretty pictures</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>reate a tab/embl file with the features for drawing pretty pictures
use Bio::Roary::Output::EmblGroups;
   my $obj = Bio::Roary::Output::EmblGroups-&gt;new(
     output_filename =&gt; 'group_statitics.csv',
     annotate_groups_obj =&gt; $annotate_groups_obj,
     analyse_groups_obj  =&gt; $analyse_groups_obj
   );
   $obj-&gt;create_file;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
