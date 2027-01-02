---
title: "Bio::Roary::External::Makeblastdb(3)"
name: "bio-roary-external-makeblastdb"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-makeblastdb/"
description: "Bio::Roary::External::Makeblastdb – Wrapper around NCBIs makeblastdb command"
---

<p>Bio::Roary::External::Makeblastdb – Wrapper around NCBIs makeblastdb command</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Take in a fasta file and create a temporary blast database.</p><pre><code>   use Bio::Roary::External::Makeblastdb;
   
   my $blast_database= Bio::Roary::External::Makeblastdb-&gt;new(
     fasta_file =&gt; 'contigs.fa',
     exec       =&gt; 'makeblastdb'
   );
   
   $blast_database-&gt;run();</code></pre><h2>METHODS</h2> <h3>output_database</h3>
<p>Returns the path to the temporary blast database files</p> <h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
