---
title: "bp_meta_gff(1)"
name: "bp_meta_gff"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_meta_gff/"
description: "bp_meta_gff.pl – Get/set Bio::DB::GFF meta-data"
---

<p>bp_meta_gff.pl – Get/set Bio::DB::GFF meta-data</p> <h2>SYNOPSIS</h2>
<pre><code>  # set the following meta data values
  % bp_meta_gff.pl -d testdb tag1=value1 tag2=value2
  # get the indicated meta data value
  % bp_meta_gff.pl -d testdb tag1 tag2</code></pre><h2>DESCRIPTION</h2>
<p>This script gets or sets metadata in a Bio::DB::GFF database. Not all adaptors support this operation! To set a series of tags, pass a set of tag=value pairs to the script. To get the contents of a series of tags, pass the bare tag names.</p>
<p>The output from the get operation will be an easily parseable set of tag=value pairs, one per line.</p> <h2>COMMAND-LINE OPTIONS</h2>
<p>Command-line options can be abbreviated to single-letter options. e.g. -d instead of --database.</p>

<pre>   --database &lt;dsn&gt;      Mysql database name (default dbi:mysql:test)
   --adaptor &lt;adaptor&gt;   Mysql adaptor (default dbi::mysqlopt)
   --user    &lt;user&gt;      Username for mysql authentication
   --pass    &lt;password&gt;  Password for mysql authentication
</pre> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF</p> <h2>AUTHOR</h2>
<p>Lincoln Stein, lstein@cshl.org</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
