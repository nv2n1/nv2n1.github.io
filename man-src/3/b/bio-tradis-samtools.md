---
title: "Bio::Tradis::Samtools(3)"
name: "bio-tradis-samtools"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-samtools/"
description: "Bio::Tradis::Samtools – Change samtools syntax depending on version found"
---

<p>Bio::Tradis::Samtools – Change samtools syntax depending on version found</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<pre><code>Change samtools syntax depending on version found
use Bio::Tradis::Samtools;
   my $obj = Bio::Tradis::Samtools-&gt;new(
      exec =&gt; 'samtools'
     );
   $obj-&gt;run_sort();</code></pre><h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
