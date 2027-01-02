---
title: "Bio::Roary::Output::QueryGroups(3)"
name: "bio-roary-output-querygroups"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-querygroups/"
description: "Bio::Roary::Output::QueryGroups – Output the groups of the union of a set of input isolates"
---

<p>Bio::Roary::Output::QueryGroups – Output the groups of the union of a set of input isolates</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Output the groups of the union of a set of input isolates
use Bio::Roary::Output::QueryGroups;
   my $obj = Bio::Roary::Output::QueryGroups-&gt;new(
       analyse_groups  =&gt; $analyse_groups
     );
   $obj-&gt;groups_union();
   $obj-&gt;groups_intersection();
   $obj-&gt;groups_complement();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
