---
title: "gmod_sort_gff3.pl(1)"
name: "gmod_sort_gff3-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_sort_gff3-pl/"
description: "gmod_sort_gff3.pl – Sorts a GFF3 file to put lines with Parent tags after their parent."
---

<p>gmod_sort_gff3.pl – Sorts a GFF3 file to put lines with Parent tags after their parent.</p> <h2>SYNOPSIS</h2>
<pre><code>  % gmod_sort_gff3.pl --infile &lt;gff file name&gt;</code></pre><h2>COMMAND-LINE OPTIONS</h2>
<pre>  --infile              Name of the input gff3 file (required)
  --outfile             Name of the output gff3 file
                           (default: sorted.gff)
</pre> <h2>DESCRIPTION</h2>
<p>This is a very simple (and only lightly tested) script for sorting gff3 files so that all lines that have Parent tags come after the line that contains the parent ID tag. Files thusly sorted are required for the GMOD chado bulk loader, gmod_bulk_load_gff3.pl.</p> <h2>AUTHORS</h2>
<p>Scott Cain &lt;cain@cshl.org&gt;</p>
<p>Copyright (c) 2006</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
