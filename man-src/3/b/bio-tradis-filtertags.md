---
title: "Bio::Tradis::FilterTags(3)"
name: "bio-tradis-filtertags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-filtertags/"
description: "Bio::Tradis::FilterTags – Filter tags in a fastq file"
---

<p>Bio::Tradis::FilterTags – Filter tags in a fastq file</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Reads in a fastq file with tradis tags already attached to the start of the sequence Filters reads that contain the provided tag Outputs a file *.tag.fastq unless an alternative outfile name is specified</p><pre><code>   use Bio::Tradis::FilterTags;
   
   my $pipeline = Bio::Tradis::FilterTags-&gt;new(fastqfile =&gt; 'abc', tag =&gt; 'abc');
   $pipeline-&gt;filter_tags();</code></pre><h2>PARAMETERS</h2> <h3>Required</h3>
<ul> <li>&quot;fastqfile&quot; - path to/name of file to filter. This may be a gzipped fastq file, in which case a temporary unzipped version is used and removed on completion.</li> <li>&quot;tag&quot; - TraDIS tag to match</li>
</ul> <h3>Optional</h3>
<ul> <li>&quot;mismatch&quot; - number of mismatches to allow when matching the tag. Default = 0</li> <li>&quot;outfile&quot; - output file name. Defaults to &quot;file.tag.fastq&quot; for an input file named &quot;file.fastq&quot;</li>
</ul> <h2>METHODS</h2>
<p>&quot;filter_tags&quot; - outputs all reads containing the provided tag to &quot;outfile&quot;</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
