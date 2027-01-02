---
title: "Bio::Roary::UniqueGenesPerSample(3)"
name: "bio-roary-uniquegenespersample"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-uniquegenespersample/"
description: "Bio::Roary::UniqueGenesPerSample – Take in the clustered file and produce a sorted file with the frequency of each samples unique genes"
---

<p>Bio::Roary::UniqueGenesPerSample – Take in the clustered file and produce a sorted file with the frequency of each samples unique genes</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in the clustered file and produce a sorted file with the frequency of each samples unique genes
use Bio::Roary::UniqueGenesPerSample;
   my $obj = Bio::Roary::SequenceLengths-&gt;new(
     clustered_proteins   =&gt; 'clustered_proteins',
     output_filename   =&gt; 'output_filename',
   );
   $obj-&gt;write_unique_frequency;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
