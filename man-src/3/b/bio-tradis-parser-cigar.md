---
title: "Bio::Tradis::Parser::Cigar(3)"
name: "bio-tradis-parser-cigar"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-parser-cigar/"
description: "Bio::Tradis::Parser::Cigar – Take in a cigar string and output start and end relative to the reference sequence"
---

<p>Bio::Tradis::Parser::Cigar – Take in a cigar string and output start and end relative to the reference sequence</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Take in a cigar string and output start and end relative to the reference sequence</p><pre><code>   use Bio::Tradis::Parser::Cigar;
   
   my $cigar = Bio::Tradis::Parser::Cigar-&gt;new(coordinate =&gt; 123, cigar =&gt; '10S90M');
   $cigar-&gt;start;
   $cigar-&gt;end;</code></pre><h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
