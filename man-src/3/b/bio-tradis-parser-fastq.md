---
title: "Bio::Tradis::Parser::Fastq(3)"
name: "bio-tradis-parser-fastq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-parser-fastq/"
description: "Bio::Tradis::Parser::Fastq – Basic FastQ parser."
---

<p>Bio::Tradis::Parser::Fastq – Basic FastQ parser.</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Parses fastq files.</p><pre><code>   use Bio::Tradis::Parser::Fastq;
   
   my $pipeline = Bio::Tradis::Parser::Fastq-&gt;new(file =&gt; 'abc');
   $pipeline-&gt;next_read;
   $pipeline-&gt;read_info;</code></pre><p>=next_read Moves to the next read. Returns 1 if read exists, returns 0 if EOF</p><p>=read_info Returns an array of info for the read in an array. 0 = id 1 = sequence 2 = quality string</p><h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
