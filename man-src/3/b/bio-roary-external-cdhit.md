---
title: "Bio::Roary::External::Cdhit(3)"
name: "bio-roary-external-cdhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-cdhit/"
description: "Bio::Roary::External::Cdhit – Wrapper to run cd-hit"
---

<p>Bio::Roary::External::Cdhit – Wrapper to run cd-hit</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Wrapper to run cd-hit
use Bio::Roary::External::Cdhit;
   my $obj = Bio::Roary::External::Cdhit-&gt;new(
     input_file   =&gt; 'abc.fa',
     exec         =&gt; 'cd-hit',
     output_base  =&gt; 'efg',
   );
  $obj-&gt;run;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
