---
title: "Bio::Roary::Output::GroupMultifasta(3)"
name: "bio-roary-output-groupmultifasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-groupmultifasta/"
description: "Bio::Roary::Output::GroupMultifasta – Take in a group and create a multifasta file"
---

<p>Bio::Roary::Output::GroupMultifasta – Take in a group and create a multifasta file</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a group and create a multifasta file
use Bio::Roary::Output::GroupMultifasta;
   my $obj = Bio::Roary::Output::GroupMultifasta-&gt;new(
       group_name      =&gt; 'aaa',
       analyse_groups  =&gt; $analyse_groups,
       output_filename_base =&gt; 'abc'
     );
   $obj-&gt;create_file();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
