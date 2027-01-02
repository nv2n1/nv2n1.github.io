---
title: "Bio::Roary::External::Mafft(3)"
name: "bio-roary-external-mafft"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-mafft/"
description: "Bio::Roary::External::Mafft – Wrapper to run mafft"
---

<p>Bio::Roary::External::Mafft – Wrapper to run mafft</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Wrapper to run mafft
use Bio::Roary::External::Mafft;
        my $mafft_obj = Bio::Roary::External::Mafft-&gt;new(
          input_filename  =&gt; $fasta_file,
          output_filename =&gt; $fasta_file.'.aln',
          job_runner      =&gt; 'Local'
        );
        $mafft_obj-&gt;run();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
