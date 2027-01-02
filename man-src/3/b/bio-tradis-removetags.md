---
title: "Bio::Tradis::RemoveTags(3)"
name: "bio-tradis-removetags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-removetags/"
description: "Bio::Tradis::RemoveTags – Remove tags from seqs a fastq file"
---

<p>Bio::Tradis::RemoveTags – Remove tags from seqs a fastq file</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Reads in a fastq file with tradis tags already attached to the start of the sequence Removes tags from the sequence and quality strings Outputs a file *.rmtag.fastq unless an out file is specified</p><pre><code>   use Bio::Tradis::RemoveTags;
   
   my $pipeline = Bio::Tradis::RemoveTags-&gt;new(fastqfile =&gt; 'abc', tag =&gt; 'abc');
   $pipeline-&gt;remove_tags();</code></pre><h2>PARAMETERS</h2> <h3>Required</h3>
<ul> <li>&quot;fastqfile&quot; - path to/name of file to filter</li> <li>&quot;tag&quot; - TraDIS tag to remove</li>
</ul> <h3>Optional</h3>
<ul> <li>&quot;mismatch&quot; - number of mismatches to allow when removing the tag. Default = 0</li> <li>&quot;outfile&quot; - defaults to &quot;file.rmtag.fastq&quot; for and input file named &quot;file.fastq&quot;</li>
</ul> <h2>METHODS</h2>
<p>&quot;remove_tags&quot; - output all reads with the tags removed to &quot;outfile&quot;</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
