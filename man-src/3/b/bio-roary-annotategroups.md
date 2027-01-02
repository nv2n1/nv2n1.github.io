---
title: "Bio::Roary::AnnotateGroups(3)"
name: "bio-roary-annotategroups"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-annotategroups/"
description: "Bio::Roary::AnnotateGroups – Take in a group file and associated GFF files for the isolates and update the group name to the gene name"
---

<p>Bio::Roary::AnnotateGroups – Take in a group file and associated GFF files for the isolates and update the group name to the gene name</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a group file and associated GFF files for the isolates and update the group name to the gene name
use Bio::Roary::AnnotateGroups;
   my $obj = Bio::Roary::AnnotateGroups-&gt;new(
     gff_files   =&gt; ['abc.gff','efg.gff'],
     output_filename   =&gt; 'example_output.fa',
     groups_filename =&gt; 'groupsfile',
   );
   $obj-&gt;reannotate;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
