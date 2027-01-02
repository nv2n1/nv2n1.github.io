---
title: "KiokuDB::Serializer(3)"
name: "kiokudb-serializer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-serializer/"
description: "KiokuDB::Serializer – Standalone serializer object"
---

<p>KiokuDB::Serializer – Standalone serializer object</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    Backend-&gt;new(
        serializer =&gt; KiokuDB::Serializer::Storable-&gt;new( ... ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>This role is for objects which perform the serialization roles (e.g. KiokuDB::Backend::Serialize::Storable) but can be used independently.</p>
<p>This is used by KiokuDB::Backend::Serialize::Delegate and KiokuDB::Cmd::DumpFormatter.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
