---
title: "Bio::Roary::Output::GroupsMultifastas(3)"
name: "bio-roary-output-groupsmultifastas"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-groupsmultifastas/"
description: "Bio::Roary::Output::GroupsMultifastas – Take in a list of groups and create multifastas files for each group"
---

<p>Bio::Roary::Output::GroupsMultifastas – Take in a list of groups and create multifastas files for each group</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a list of groups and create multifastas files for each group
use Bio::Roary::Output::GroupsMultifastas;
   my $obj = Bio::Roary::Output::GroupsMultifastas-&gt;new(
       group_names      =&gt; ['aaa','bbb'],
       analyse_groups  =&gt; $analyse_groups
     );
   $obj-&gt;create_files();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
