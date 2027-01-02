---
title: "Bio::Roary::AccessoryBinaryFasta(3)"
name: "bio-roary-accessorybinaryfasta"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-accessorybinaryfasta/"
description: "Bio::Roary::AccessoryBinaryFasta – Output a FASTA file which represents the binary presence and absence of genes in the accessory genome"
---

<p>Bio::Roary::AccessoryBinaryFasta – Output a FASTA file which represents the binary presence and absence of genes in the accessory genome</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Output a FASTA file which represents the binary presence and absence of genes in the accessory genome
use Bio::Roary::AccessoryBinaryFasta;
my $obj = Bio::Roary::AccessoryBinaryFasta-&gt;new(input_files =&gt; ['abc','efg'], groups_to_files =&gt; {'group_1' =&gt; ['abc'], group_2 =&gt; ['abc', 'efg']}
);
$obj-&gt;create_accessory_binary_fasta();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
