---
title: "bp_process_sgd(1)"
name: "bp_process_sgd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_process_sgd/"
description: "bp_process_sgd.pl – Massage SGD annotation flat files into a version suitable for the Generic Genome Browser"
---

<p>bp_process_sgd.pl – Massage SGD annotation flat files into a version suitable for the Generic Genome Browser</p> <h2>SYNOPSIS</h2>
<pre><code>  % bp_process_sgd.pl chromosomal_features.tab &gt; yeast.gff</code></pre><h2>DESCRIPTION</h2>
<p>This script massages the SGD sequence annotation flat files located at ftp://genome-ftp.stanford.edu/pub/yeast/data_dump/feature/chromosomal_features.tab into a version of the GFF format suitable for display by the generic genome browser.</p>
<p>To use this script, get the SGD chromosomal_features.tab file from the FTP site listed above, and run the following command:</p>

<pre>  % bp_process_sgd.pl chromosomal_features.tab &gt; yeast.gff
</pre>
<p>The yeast.gff file can then be loaded into a Bio::DB::GFF database using the following command:</p>

<pre>  % bulk_load_gff.pl -d &lt;databasename&gt; yeast.gff
</pre> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bulk_load_gff.pl, load_gff.pl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, lstein@cshl.org</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
