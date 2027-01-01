---
title: "Bio::DB::GFF::Util::Binning(3)"
name: "bio-db-gff-util-binning"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-util-binning/"
description: "Bio::DB::GFF::Util::Binning – binning utility for Bio::DB::GFF index"
---

<p>Bio::DB::GFF::Util::Binning – binning utility for Bio::DB::GFF index</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::GFF::Util::Binning qw(bin bin_bot bin_top);
 my $tier = bin($start,$stop,$min);</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility module that exports the functions <b>bin()</b>, <b>bin_bot()</b> and <b>bin_top()</b>. These functions translate a range on the genome into a named bin that is used as an index in the Bio::DB::GFF schema. The index makes certain range retrieval queries much faster.</p> <h2>API</h2>
<p>The remainder of the document describes the function calls. No calls are exported by default, but must be imported explicitly.</p>
<dl> 
<dt>$bin_name = bin($start,$stop,$bin_size)</dt> 
<dd>Given a start, stop and bin size on the genome, translate this location into a bin name. In a list context, returns the bin tier name and the position that the bin begins.</dd> 
<dt>$bottom = bin_bot($tier,$start)</dt> 
<dd>Given a tier name and a range start position, returns the lower end of the bin range.</dd> 
<dt>$top = bin_top($tier,$end)</dt> 
<dd>Given a tier name and the end of a range, returns the upper end of the bin range.</dd>
</dl> <h2>BUGS</h2>
<p>None known yet.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
