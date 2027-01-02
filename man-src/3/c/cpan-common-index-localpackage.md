---
title: "CPAN::Common::Index::LocalPackage(3)"
name: "cpan-common-index-localpackage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-common-index-localpackage/"
description: "CPAN::Common::Index::LocalPackage – Search index via custom local CPAN package flatfile"
---

<p>CPAN::Common::Index::LocalPackage – Search index via custom local CPAN package flatfile</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Common::Index::LocalPackage;
  $index = CPAN::Common::Index::LocalPackage-&gt;new(
    { source =&gt; "mypackages.details.txt" }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a CPAN::Common::Index that searches for packages in a local index file in the same form as the CPAN 02packages.details.txt file.</p>
<p>There is no support for searching on authors.</p> <h2>ATTRIBUTES</h2> <h3>source (REQUIRED)</h3>
<p>Path to a local file in the form of 02packages.details.txt. It may be compressed with a &quot;.gz&quot; suffix or it may be uncompressed.</p> <h3>cache</h3>
<p>Path to a local directory to store a (possibly uncompressed) copy of the source index. Defaults to a temporary directory if not specified.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
