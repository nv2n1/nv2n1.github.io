---
title: "Bio::Roary::GeneNamesFromGFF(3)"
name: "bio-roary-genenamesfromgff"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-genenamesfromgff/"
description: "Bio::Roary::GeneNamesFromGFF – Parse a GFF and efficiently extract ID -> Gene Name"
---

<p>Bio::Roary::GeneNamesFromGFF – Parse a GFF and efficiently extract ID -&gt; Gene Name</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Parse a GFF and efficiently extract ID -&gt; Gene Name
use Bio::Roary::GeneNamesFromGFF;
   my $obj = Bio::Roary::GeneNamesFromGFF-&gt;new(
     gff_file   =&gt; 'abc.gff'
   );
   $obj-&gt;ids_to_gene_name;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
