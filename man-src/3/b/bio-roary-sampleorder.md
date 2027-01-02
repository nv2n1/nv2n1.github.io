---
title: "Bio::Roary::SampleOrder(3)"
name: "bio-roary-sampleorder"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-sampleorder/"
description: "Bio::Roary::SampleOrder – Take in a tree file and return an ordering of the samples"
---

<p>Bio::Roary::SampleOrder – Take in a tree file and return an ordering of the samples</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a tree file and return an ordering of the samples. Defaults to depth first search
use Bio::Roary::SampleOrder;
   my $obj = Bio::Roary::SampleOrder-&gt;new(
       tree_file        =&gt; $tree_file,
     );
   $obj-&gt;ordered_samples();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
