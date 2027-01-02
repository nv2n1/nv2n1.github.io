---
title: "Bio::Tradis::DetectTags(3)"
name: "bio-tradis-detecttags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-detecttags/"
description: "Bio::Tradis::DetectTags"
---

<p>Bio::Tradis::DetectTags – Detect tr tags in BAM file</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<pre><code>Detects presence of tr/tq tags in BAM files from Tradis analyses
use Bio::Tradis::DetectTags;
   my $pipeline = Bio::Tradis::DetectTags-&gt;new(bamfile =&gt; 'abc');
   $pipeline-&gt;tags_present();</code></pre><h2>NAME</h2>
<p>Bio::Tradis::DetectTags</p> <h2>PARAMETERS</h2> <h3>Required</h3>
<p>&quot;bamfile&quot; - path to/name of file to check</p> <h2>METHODS</h2>
<p>&quot;tags_present&quot; - returns true if TraDIS tags are detected in &quot;bamfile&quot;</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
