---
title: "CPAN::Common::Index::Mirror(3)"
name: "cpan-common-index-mirror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-common-index-mirror/"
description: "CPAN::Common::Index::Mirror – Search index via CPAN mirror flatfiles"
---

<p>CPAN::Common::Index::Mirror – Search index via CPAN mirror flatfiles</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use CPAN::Common::Index::Mirror;
  # default mirror is http://www.cpan.org/
  $index = CPAN::Common::Index::Mirror-&gt;new;
  # custom mirror
  $index = CPAN::Common::Index::Mirror-&gt;new(
    { mirror =&gt; "http://cpan.cpantesters.org" }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a CPAN::Common::Index that retrieves and searches 02packages.details.txt and 01mailrc.txt indices.</p>
<p>The default mirror is &lt;http://www.cpan.org/&gt;. This is a globally balanced fast mirror and is a great choice if you don't have a local fast mirror.</p> <h2>ATTRIBUTES</h2> <h3>mirror</h3>
<p>URI to a CPAN mirror. Defaults to &quot;http://www.cpan.org/&quot;.</p> <h3>cache</h3>
<p>Path to a local directory to store copies of the source indices. Defaults to a temporary directory if not specified.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
