---
title: "Bio::Roary::FilterUnknownsFromFasta(3)"
name: "bio-roary-filterunknownsfromfasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-filterunknownsfromfasta/"
description: "Bio::Roary::FilterUnknownsFromFasta – Take in fasta files, remove sequences with too many unknowns and return a list of the new files"
---

<p>Bio::Roary::FilterUnknownsFromFasta – Take in fasta files, remove sequences with too many unknowns and return a list of the new files</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in fasta files, remove sequences with too many unknowns and return a list of the new files
use Bio::Roary::FilterUnknownsFromFasta;
   my $obj = Bio::Roary::FilterUnknownsFromFasta-&gt;new(
       fasta_files        =&gt; [],
     );
   $obj-&gt;filtered_fasta_files();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
