---
title: "Bio::Roary::GroupLabels(3)"
name: "bio-roary-grouplabels"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-grouplabels/"
description: "Bio::Roary::GroupLabels – Add labels to the groups"
---

<p>Bio::Roary::GroupLabels – Add labels to the groups</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Add labels to the groups
use Bio::Roary::GroupLabels;
   my $obj = Bio::Roary::GroupLabels-&gt;new(
     groups_filename   =&gt; 'abc.groups',
     output_filename =&gt; 'output.groups'
   );
   $obj-&gt;add_labels;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
