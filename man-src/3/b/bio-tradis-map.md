---
title: "Bio::Tradis::Map(3)"
name: "bio-tradis-map"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tradis-map/"
description: "Bio::Tradis::Map – Perform mapping"
---

<p>Bio::Tradis::Map – Perform mapping</p> <h2>VERSION</h2>
<p>version 1.4.5</p> <h2>SYNOPSIS</h2>
<p>Takes a reference genome and indexes it. Maps given fastq files to ref.</p><pre><code>   use Bio::Tradis::Map;
   
   my $pipeline = Bio::Tradis::Map-&gt;new(fastqfile =&gt; 'abc', reference =&gt; 'abc');
   $pipeline-&gt;index_ref();
   $pipeline-&gt;do_mapping();</code></pre><h2>PARAMETERS</h2> <h3>Required</h3>
<ul> <li>&quot;fastqfile&quot; - path to/name of file containing reads to map to the reference</li> <li>&quot;reference&quot; - path to/name of reference genome in fasta format (.fa)</li>
</ul> <h3>Optional</h3>
<ul> <li>&quot;refname&quot; - name to assign to the reference index files. Default = ref.index</li> <li>&quot;outfile&quot; - name to assign to the mapped SAM file. Default = mapped.sam</li>
</ul> <h2>METHODS</h2>
<ul> <li>&quot;index_ref&quot; - create index files of the reference genome. These are required 			for the mapping step. Only skip this step if index files already 			exist. -k and -s options for referencing are calculated based 			on the length of the reads being mapped as per table:</li> <li>&quot;do_mapping&quot; - map &quot;fastqfile&quot; to &quot;reference&quot;. Options used for mapping are: &quot;-r -1 -x -y 0.96&quot;</li>
</ul>
<p>For more information on the mapping and indexing options discussed here, see the SMALT manual &lt;ftp://ftp.sanger.ac.uk/pub4/resources/software/smalt/smalt-manual-0.7.4.pdf&gt;</p> <h2>AUTHOR</h2>
<p>Carla Cummins &lt;path-help@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
