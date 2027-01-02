---
title: "Bio::Tradis::Parser::Bam(3)"
name: "bio-tradis-parser-bam"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-parser-bam/"
description: "Bio::Tradis::Parser::Bam – Very basic BAM parser. Limited functionality."
---

<p>Bio::Tradis::Parser::Bam – Very basic BAM parser. Limited functionality.</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Parses BAM files and gives access to basic info in them.</p><pre><code>   use Bio::Tradis::Parser::Bam;
   
   my $pipeline = Bio::Tradis::Parser::Bam-&gt;new(file =&gt; 'abc');
   $pipeline-&gt;read_info;
   $pipeline-&gt;next_read;
   $pipeline-&gt;seq_info;
   $pipeline-&gt;is_mapped;
   $pipeline-&gt;is_reverse;
=seq_info Reads BAM header and returns a hash (keys are sequence ids, values are hash refs with keys as tags (like LN and M5))</code></pre><p>=next_read Moves _currentread to the next entry in the BAM. Returns 0 if EOF.</p><p>=read_info Returns info from _currentread = hash reference with field name as key. Standard fields are named as per the SAM format specification: 1 : QNAME 2 : FLAG 3 : RNAME 4 : POS 5 : MAPQ 6 : CIGAR 7 : RNEXT 8 : PNEXT 9 : TLEN 10 : SEQ 11 : QUAL Additional fields will use their tag names. Complete line is returned with key READ</p><p>=is_mapped Parses the flag for the current read and determines if mapped. Returns 0 or 1.</p><p>=is_reverse Parses the flag for the current read and determines if reverse complemented. Returns 0 or 1.</p><h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
