---
title: "Bio::Roary::Output::NumberOfGroups(3)"
name: "bio-roary-output-numberofgroups"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-numberofgroups/"
description: "Bio::Roary::Output::NumberOfGroups – Create raw output files of group counts for turning into plots"
---

<p>Bio::Roary::Output::NumberOfGroups – Create raw output files of group counts for turning into plots</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code># ABSTRACT: Create raw output files of group counts for turning into plots use Bio::Roary::Output::NumberOfGroups;
my $obj = Bio::Roary::Output::NumberOfGroups-&gt;new(
group_statistics_obj =&gt; $group_stats
); $obj-&gt;create_files();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
