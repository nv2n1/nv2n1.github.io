---
title: "Bio::Tradis::RunTradis(3)"
name: "bio-tradis-runtradis"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-runtradis/"
description: "Bio::Tradis::RunTradis – Perform all steps required for a tradis analysis"
---

<p>Bio::Tradis::RunTradis – Perform all steps required for a tradis analysis</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Takes a fastq file with tags already attached, filters the tags matching user input, removes the tags, maps to a reference (.fa) and generates insertion site plots for use in Artemis (or other genome browsers), mapped BAM files for each lane and a statistical summary of the analysis.</p><pre><code>   use Bio::Tradis::RunTradis;
   
   my $pipeline = Bio::Tradis::RunTradis-&gt;new(
                                        fastqfile =&gt; 'abc',  
                                        reference =&gt; 'abc',
                                        tag =&gt; 'abc',
                                        tagdirection =&gt; '5'|'3'
   );
   $pipeline-&gt;run_tradis();</code></pre><h2>PARAMETERS</h2> <h3>Required</h3>
<ul> <li>&quot;fastqfile&quot; - file containing a list of fastqs (gzipped or raw) to run the 			complete analysis on. This includes all (including 			intermediary format conversion and sorting) steps starting from 			filtering.</li> <li>&quot;reference&quot; - path to/name of reference genome in fasta format (.fa)</li>
</ul> <h3>Optional</h3>
<ul> <li>&quot;mismatch&quot; - number of mismatches to allow when filtering/removing the tag. Default = 0</li> <li>&quot;tagdirection&quot; - direction of the tag, 5' or 3'. Default = 3</li> <li>&quot;mapping_score&quot; - cutoff value for mapping score when creating insertion site plots. Default = 30</li> <li>&quot;tag&quot; - TraDIS tag to filter and then remove</li>
</ul> <h2>METHODS</h2>
<p>&quot;run_tradis&quot; - run complete analysis with given parameters</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
