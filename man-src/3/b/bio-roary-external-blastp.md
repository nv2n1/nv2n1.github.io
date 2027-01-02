---
title: "Bio::Roary::External::Blastp(3)"
name: "bio-roary-external-blastp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-blastp/"
description: "Bio::Roary::External::Blastp – Wrapper around NCBIs blastp command"
---

<p>Bio::Roary::External::Blastp – Wrapper around NCBIs blastp command</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Wrapper around NCBIs blastp command</p><pre><code>   use Bio::Roary::External::Blastp;
   
   my $blast_database= Bio::Roary::External::Blastp-&gt;new(
     fasta_file =&gt; 'contigs.fa',
     blast_database =&gt; 'db',
     exec       =&gt; 'blastp',
     output_file =&gt; 'results.out'
   );
   
   $blast_database-&gt;run();</code></pre><h2>METHODS</h2> <h3>result_file</h3>
<p>Returns the path to the results file</p> <h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
