---
title: "CPAN::Common::Index::MetaDB(3)"
name: "cpan-common-index-metadb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-common-index-metadb/"
description: "CPAN::Common::Index::MetaDB – Search index via CPAN MetaDB"
---

<p>CPAN::Common::Index::MetaDB – Search index via CPAN MetaDB</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Common::Index::MetaDB;
  $index = CPAN::Common::Index::MetaDB-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a CPAN::Common::Index that searches for packages against the same CPAN MetaDB API used by cpanminus.</p>
<p>There is no support for advanced package queries or searching authors. It just takes a package name and returns the corresponding version and distribution.</p> <h2>ATTRIBUTES</h2> <h3>uri</h3>
<p>A URI for the endpoint of a CPAN MetaDB server. The default is &lt;http://cpanmetadb.plackperl.org/v1.0/&gt;.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
