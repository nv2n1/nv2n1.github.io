---
title: "Bio::Roary::Output::BlastIdentityFrequency(3)"
name: "bio-roary-output-blastidentityfrequency"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-blastidentityfrequency/"
description: "Bio::Roary::Output::BlastIdentityFrequency – Take in blast results and find the percentage identity graph"
---

<p>Bio::Roary::Output::BlastIdentityFrequency – Take in blast results and find the percentage identity graph</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in blast results and find the percentage identity graph
use Bio::Roary::Output::BlastIdentityFrequency;
   my $obj = Bio::Roary::Output::BlastIdentityFrequency-&gt;new(
       input_filename      =&gt; '_blast_results',
       output_filename  =&gt; 'blast_identity_frequency.Rtab',
     );
   $obj-&gt;create_file();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
