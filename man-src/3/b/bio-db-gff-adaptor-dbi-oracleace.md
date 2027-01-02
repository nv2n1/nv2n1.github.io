---
title: "Bio::DB::GFF::Adaptor::dbi::oracleace(3)"
name: "bio-db-gff-adaptor-dbi-oracleace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-adaptor-dbi-oracleace/"
description: "Bio::DB::GFF::Adaptor::dbi::oracleace – Unholy union between oracle GFF database and acedb database"
---

<p>Bio::DB::GFF::Adaptor::dbi::oracleace -- Unholy union between oracle GFF database and acedb database</p> <h2>SYNOPSIS</h2>
<p>Pending</p><p>See Bio::DB::GFF and Bio::DB::GFF::Adaptor::dbi::oracle</p><h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bioperl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>freshen_ace</h3>
<pre> Title   : freshen
 Usage   : $flag = Bio::DB::GFF-&gt;freshen_ace;
 Function: Refresh internal acedb handle
 Returns : flag if correctly freshened
 Args    : none
 Status  : Public
</pre>
<p>ACeDB has an annoying way of timing out, leaving dangling database handles. This method will invoke the ACeDB <b>reopen()</b> method, which causes dangling handles to be refreshed. It has no effect if you are not using ACeDB to create ACeDB objects.</p>
