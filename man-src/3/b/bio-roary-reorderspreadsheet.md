---
title: "Bio::Roary::ReorderSpreadsheet(3)"
name: "bio-roary-reorderspreadsheet"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-roary-reorderspreadsheet/"
description: "Bio::Roary::ReorderSpreadsheet – Take in a tree file and a spreadsheet and output a spreadsheet with reordered columns"
---

<p>Bio::Roary::ReorderSpreadsheet – Take in a tree file and a spreadsheet and output a spreadsheet with reordered columns</p> <h2>VERSION</h2>
<p>version 3.13.0</p> <h2>SYNOPSIS</h2>
<pre><code>Take in a tree file and a spreadsheet and output a spreadsheet with reordered columns
use Bio::Roary::ReorderSpreadsheet;
   my $obj = Bio::Roary::ReorderSpreadsheet-&gt;new(
       tree_file        =&gt; $tree_file,
       spreadsheet   =&gt; 'groups.csv'
     );
   $obj-&gt;reorder_spreadsheet();</code></pre><h2>AUTHOR</h2>
<p>Andrew J. Page &lt;ap13@sanger.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Wellcome Trust Sanger Institute.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
