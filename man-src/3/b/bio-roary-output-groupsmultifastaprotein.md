---
title: "Bio::Roary::Output::GroupsMultifastaProtein(3)"
name: "bio-roary-output-groupsmultifastaprotein"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-groupsmultifastaprotein/"
description: "Bio::Roary::Output::GroupsMultifastaProtein – Take a multifasta nucleotide file and output it as proteins."
---

<p>Bio::Roary::Output::GroupsMultifastaProtein – Take a multifasta nucleotide file and output it as proteins.</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take a multifasta nucleotide file and output it as proteins.
use Bio::Roary::Output::GroupsMultifastaProtein;
   my $obj = Bio::Roary::Output::GroupsMultifastaProtein-&gt;new(
       nucleotide_fasta_file =&gt; 'example.fa'
     );
   $obj-&gt;convert_nucleotide_to_protein();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
