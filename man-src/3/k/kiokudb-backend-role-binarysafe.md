---
title: "KiokuDB::Backend::Role::BinarySafe(3)"
name: "kiokudb-backend-role-binarysafe"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-binarysafe/"
description: "KiokuDB::Backend::Role::BinarySafe – An informational role for binary data safe backends."
---

<p>KiokuDB::Backend::Role::BinarySafe – An informational role for binary data safe backends.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::Backend::MySpecialBackend;
    use Moose;
    use namespace::clean -except =&gt; 'meta';
    with qw(KiokuDB::Backend::Role::BinarySafe);</code></pre><h2>DESCRIPTION</h2>
<p>This backend is an informational role for backends which can store arbitrary binary strings, especially utf8 data as bytes (without reinterpreting it as unicode strings when inflating).</p>
<p>This mostly has to do with KiokuDB::Backend::Serialize variants (for example KiokuDB::Backend::Serialize::Storable is binary safe, while KiokuDB::Backend::Serialize::JSON is not).</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
