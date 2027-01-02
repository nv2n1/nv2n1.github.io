---
title: "Bio::Roary::Output::DifferenceBetweenSets(3)"
name: "bio-roary-output-differencebetweensets"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-differencebetweensets/"
description: "Bio::Roary::Output::DifferenceBetweenSets – Given two sets of isolates and a group file, output whats unique in each and whats in common"
---

<p>Bio::Roary::Output::DifferenceBetweenSets – Given two sets of isolates and a group file, output whats unique in each and whats in common</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Given two sets of isolates and a group file, output whats unique in each and whats in common
use Bio::Roary::Output::DifferenceBetweenSets;
   my $obj = Bio::Roary::Output::DifferenceBetweenSets-&gt;new(
       analyse_groups  =&gt; $analyse_groups,
       input_filenames_sets =&gt; 
       [
         ['aaa.faa','bbb.faa'],
         ['ccc.faa','ddd.faa']
       ],
     );
   $obj-&gt;groups_set_one_unique();
   $obj-&gt;groups_set_two_unique();
   $obj-&gt;groups_in_common();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
