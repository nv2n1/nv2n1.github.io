---
title: "Bio::Roary::External::PostAnalysis(3)"
name: "bio-roary-external-postanalysis"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-postanalysis/"
description: "Bio::Roary::External::PostAnalysis – Perform the post analysis"
---

<p>Bio::Roary::External::PostAnalysis – Perform the post analysis</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Perform the post analysis</p><pre><code>   use Bio::Roary::External::PostAnalysis;
   
   my $seg= Bio::Roary::External::PostAnalysis-&gt;new(
     fasta_file =&gt; 'contigs.fa',
   );
   
   $seg-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
