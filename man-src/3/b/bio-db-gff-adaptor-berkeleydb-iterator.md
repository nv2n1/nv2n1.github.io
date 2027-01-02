---
title: "Bio::DB::GFF::Adaptor::berkeleydb::iterator(3)"
name: "bio-db-gff-adaptor-berkeleydb-iterator"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-berkeleydb-iterator/"
description: "Bio::DB::GFF::Adaptor::berkeleydb::iterator – iterator for Bio::DB::GFF::Adaptor::berkeleydb"
---

<p>Bio::DB::GFF::Adaptor::berkeleydb::iterator – iterator for Bio::DB::GFF::Adaptor::berkeleydb</p> <h2>SYNOPSIS</h2>
<pre><code>For internal use only</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module that is used by the Bio::DB::GFF in-memory adaptor to return an iterator across a sequence feature query. The object has a single method, <b>next_feature()</b>, that returns the next feature from the query. The method <b>next_seq()</b> is an alias for <b>next_feature()</b>.</p> <h2>BUGS</h2>
<p>None known yet.</p> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF,</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
