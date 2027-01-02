---
title: "KiokuDB::Backend::Hash(3)"
name: "kiokudb-backend-hash"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-hash/"
description: "KiokuDB::Backend::Hash – In memory backend for testing purposes."
---

<p>KiokuDB::Backend::Hash – In memory backend for testing purposes.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dir = KiokuDB-&gt;new(
        backend =&gt; KiokuDB::Backend::Hash-&gt;new(),
    );</code></pre><h2>DESCRIPTION</h2>
<p>This KiokuDB backend provides in memory storage and retrieval of KiokuDB::Entry objects using Storable's &quot;dclone&quot; to make dumps of the backend clear.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
