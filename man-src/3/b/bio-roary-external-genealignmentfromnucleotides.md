---
title: "Bio::Roary::External::GeneAlignmentFromNucleotides(3)"
name: "bio-roary-external-genealignmentfromnucleotides"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-external-genealignmentfromnucleotides/"
description: "Bio::Roary::External::GeneAlignmentFromNucleotides – Take in multi-FASTA files of nucleotides and align each file with PRANK or MAFFT"
---

<p>Bio::Roary::External::GeneAlignmentFromNucleotides – Take in multi-FASTA files of nucleotides and align each file with PRANK or MAFFT</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<p>Take in multi-FASTA files of nucleotides and align each file with PRANK or MAFFT</p><pre><code>   use Bio::Roary::External::GeneAlignmentFromNucleotides;
   
   my $seg = Bio::Roary::External::GeneAlignmentFromNucleotides-&gt;new(
     fasta_files =&gt; [],
   );
   
   $seg-&gt;run();</code></pre><h2>METHODS</h2> <h3>output_file</h3>
<p>Returns the path to the results file</p> <h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
