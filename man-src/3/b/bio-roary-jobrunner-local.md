---
title: "Bio::Roary::JobRunner::Local(3)"
name: "bio-roary-jobrunner-local"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-jobrunner-local/"
description: "Bio::Roary::JobRunner::Local – Execute a set of commands locally"
---

<p>Bio::Roary::JobRunner::Local – Execute a set of commands locally</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code> Execute a set of commands locally
   use Bio::Roary::JobRunner::Local;
   
   my $obj = Bio::Roary::JobRunner::Local-&gt;new(
     commands_to_run   =&gt; ['ls', 'echo "abc"'],
   );
   $obj-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
