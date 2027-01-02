---
title: "Bio::Roary::ContigsToGeneIDsFromGFF(3)"
name: "bio-roary-contigstogeneidsfromgff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-contigstogeneidsfromgff/"
description: "Bio::Roary::ContigsToGeneIDsFromGFF – Parse a GFF and efficiently and extract ordered gene ids on each contig"
---

<p>Bio::Roary::ContigsToGeneIDsFromGFF – Parse a GFF and efficiently and extract ordered gene ids on each contig</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Parse a GFF and efficiently and extract ordered gene ids on each contig
use Bio::Roary::ContigsToGeneIDsFromGFF;
   my $obj = Bio::Roary::ContigsToGeneIDsFromGFF-&gt;new(
     gff_file   =&gt; 'abc.gff'
   );
   $obj-&gt;contig_to_ids;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
