---
title: "Bio::Tradis::AddTagsToSeq(3)"
name: "bio-tradis-addtagstoseq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-addtagstoseq/"
description: "Bio::Tradis::AddTagsToSeq"
---

<p>Bio::Tradis::AddTagsToSeq – Takes a BAM file and creates a new BAM with tr and tq tags added to the sequence and quality strings.</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Bio::Tradis::AddTagsToSeq parses BAM files, adds given tags to the start of the sequence and creates temporary SAM file, which is then converted to BAM</p><pre><code>   use Bio::Tradis::AddTagsToSeq;
   
   my $pipeline = Bio::Tradis::AddTagsToSeq-&gt;new(bamfile =&gt; 'abc');
   $pipeline-&gt;add_tags_to_seq();</code></pre><h2>NAME</h2>
<p>Bio::Tradis::AddTagsToSeq</p> <h2>PARAMETERS</h2> <h3>Required</h3>
<p>&quot;bamfile&quot; - path to/name of file containing reads and tags</p> <h3>Optional</h3>
<p>&quot;outfile&quot; - name to assign to output BAM. Defaults to &quot;file.tr.bam&quot; for an input file named &quot;file.bam&quot;</p> <h2>METHODS</h2>
<p>&quot;add_tags_to_seq&quot; - add TraDIS tags to reads. For unmapped reads, the tag 				 is added to the start of the read sequence and quality 				 strings. For reads where the flag indicates that it is 				 mapped and reverse complemented, the reverse complemented tags are added to the end of the read strings. 				 This is because many conversion tools (e.g. picard) takes 				 the read orientation into account and will re-reverse the 				 mapped/rev comp reads during conversion, leaving all tags 				 in the correct orientation at the start of the sequences 				 in the resulting FastQ file.</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
