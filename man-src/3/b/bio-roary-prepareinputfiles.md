---
title: "Bio::Roary::PrepareInputFiles(3)"
name: "bio-roary-prepareinputfiles"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-prepareinputfiles/"
description: "Bio::Roary::PrepareInputFiles – Take in a mixture of FASTA and GFF input files and output FASTA proteomes only"
---

<p>Bio::Roary::PrepareInputFiles – Take in a mixture of FASTA and GFF input files and output FASTA proteomes only</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a mixture of FASTA and GFF input files and output FASTA proteomes only
use Bio::Roary::PrepareInputFiles;
   my $obj = Bio::Roary::PrepareInputFiles-&gt;new(
     input_files   =&gt; ['abc.gff','ddd.faa'],
   );
   $obj-&gt;fasta_files;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
