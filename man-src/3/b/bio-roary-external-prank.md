---
title: "Bio::Roary::External::Prank(3)"
name: "bio-roary-external-prank"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-prank/"
description: "Bio::Roary::External::Prank – Wrapper to run prank"
---

<p>Bio::Roary::External::Prank – Wrapper to run prank</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Wrapper to run cd-hit
use Bio::Roary::External::Prank;
        my $prank_obj = Bio::Roary::External::Prank-&gt;new(
          input_filename  =&gt; $fasta_file,
          output_filename =&gt; $fasta_file.'.aln',
          job_runner      =&gt; 'Local'
        );
        $prank_obj-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
