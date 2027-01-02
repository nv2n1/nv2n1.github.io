---
title: "Bio::Roary::ExtractCoreGenesFromSpreadsheet(3)"
name: "bio-roary-extractcoregenesfromspreadsheet"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-extractcoregenesfromspreadsheet/"
description: "Bio::Roary::ExtractCoreGenesFromSpreadsheet – Take in a spreadsheet produced by the pipeline and identify the core genes."
---

<p>Bio::Roary::ExtractCoreGenesFromSpreadsheet – Take in a spreadsheet produced by the pipeline and identify the core genes.</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a spreadsheet produced by the pipeline and identify the core genes.
use Bio::Roary::ExtractCoreGenesFromSpreadsheet;
   my $obj = Bio::Roary::ExtractCoreGenesFromSpreadsheet-&gt;new(
       spreadsheet        =&gt; 'group_statistics.csv',
     );
   $obj-&gt;ordered_core_genes();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
