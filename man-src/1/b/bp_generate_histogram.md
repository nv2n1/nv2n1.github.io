---
title: "bp_generate_histogram(1)"
name: "bp_generate_histogram"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_generate_histogram/"
description: "bp_generate_histogram.pl – Generate a histogram of Bio::DB::GFF features"
---

<p>bp_generate_histogram.pl -- Generate a histogram of Bio::DB::GFF features</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_generate_histogram.pl -d gadfly variation gene:curated</code></pre><h2>DESCRIPTION</h2>
<p>Use this utility to generate feature density histograms from Bio::DB::GFF databases. The result is a GFF data file that is suitable for loading with load_gff.pl.</p> <h3>OPTIONS</h3>
<p>The following options are recognized:</p>

<pre>  Option        Description
  ------        -----------
   --dsn        &lt;dsn&gt;       Data source (default dbi:mysql:test)
   --adaptor    &lt;adaptor&gt;   Schema adaptor (default dbi::mysqlopt)
   --user       &lt;user&gt;      Username for mysql authentication
   --pass       &lt;password&gt;  Password for mysql authentication
   --aggregator &lt;list&gt;      Comma-separated list of aggregators
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
