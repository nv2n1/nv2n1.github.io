---
title: "Bio::Roary::ParallelAllAgainstAllBlast(3)"
name: "bio-roary-parallelallagainstallblast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-parallelallagainstallblast/"
description: "Bio::Roary::ParallelAllAgainstAllBlast – Run all against all blast in parallel"
---

<p>Bio::Roary::ParallelAllAgainstAllBlast – Run all against all blast in parallel</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Run blastp in parallel over a FASTA file of proteins
use Bio::Roary::ParallelAllAgainstAllBlast;
   my $obj = Bio::Roary::ParallelAllAgainstAllBlast-&gt;new(
     fasta_file   =&gt; 'abc.fa',
   );
   $obj-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
