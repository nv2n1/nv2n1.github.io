---
title: "Bio::Roary::Output::CoreGeneAlignmentCoordinatesEMBL(3)"
name: "bio-roary-output-coregenealignmentcoordinatesembl"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-output-coregenealignmentcoordinatesembl/"
description: "Bio::Roary::Output::CoreGeneAlignmentCoordinatesEMBL – Create an embl file for the header with locations of where genes are in the multifasta alignment of core genes"
---

<p>Bio::Roary::Output::CoreGeneAlignmentCoordinatesEMBL – Create an embl file for the header with locations of where genes are in the multifasta alignment of core genes</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Create an embl file for the header with locations of where genes are in the multifasta alignment of core genes
use Bio::Roary::Output::CoreGeneAlignmentCoordinatesEMBL;
   my $obj = Bio::Roary::Output::CoreGeneAlignmentCoordinatesEMBL-&gt;new(
        output_filename =&gt; 'core_alignment_header.embl',
        multifasta_files =&gt; [
            't/data/multifasta_files/1.aln', 't/data/multifasta_files/outof_order.aln',
            't/data/multifasta_files/2.aln', 't/data/multifasta_files/3.aln'
        ],
        gene_lengths =&gt; {
            't/data/multifasta_files/1.aln'           =&gt; 1,
            't/data/multifasta_files/outof_order.aln' =&gt; 10,
            't/data/multifasta_files/2.aln'           =&gt; 100,
            't/data/multifasta_files/3.aln'           =&gt; 1000
        },
   );
   $obj-&gt;create_file;</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
