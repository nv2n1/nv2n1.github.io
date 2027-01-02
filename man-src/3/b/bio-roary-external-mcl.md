---
title: "Bio::Roary::External::Mcl(3)"
name: "bio-roary-external-mcl"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-mcl/"
description: "Bio::Roary::External::Mcl – Wrapper around MCL which takes in blast results and outputs clustered results"
---

<p>Bio::Roary::External::Mcl – Wrapper around MCL which takes in blast results and outputs clustered results</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Wrapper around MCL which takes in blast results and outputs clustered results</p><pre><code>   use Bio::Roary::External::Mcl;
   
   my $mcl= Bio::Roary::External::Mcl-&gt;new(
     blast_results     =&gt; 'db',
     mcxdeblast_exec   =&gt; 'mcxdeblast',
     mcl_exec          =&gt; 'mcl',
     output_file       =&gt; 'output.groups'
   );
   
   $mcl-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
