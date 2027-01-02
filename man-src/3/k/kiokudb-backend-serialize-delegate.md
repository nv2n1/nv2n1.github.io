---
title: "KiokuDB::Backend::Serialize::Delegate(3)"
name: "kiokudb-backend-serialize-delegate"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-delegate/"
description: "KiokuDB::Backend::Serialize::Delegate – Use a KiokuDB::Serializer object instead of a role to handle serialization in a backend."
---

<p>KiokuDB::Backend::Serialize::Delegate – Use a KiokuDB::Serializer object instead of a role to handle serialization in a backend.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    use Moose;
    with qw(
        ...
        KiokuDB::Backend::Serialize::Delegate
    );
    MyBackend-&gt;new(
        serializer =&gt; "yaml",
    );</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a &quot;serialzier&quot; attribute (by default KiokuDB::Serializer::Storable) with coercions from a moniker string for easy serialization format selection.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
