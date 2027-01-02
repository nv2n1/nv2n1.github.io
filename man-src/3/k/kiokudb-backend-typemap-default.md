---
title: "KiokuDB::Backend::TypeMap::Default(3)"
name: "kiokudb-backend-typemap-default"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-typemap-default/"
description: "KiokuDB::Backend::TypeMap::Default – A role for backends with a default typemap"
---

<p>KiokuDB::Backend::TypeMap::Default – A role for backends with a default typemap</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    with qw(
        ...
        KiokuDB::Backend::TypeMap::Default
    );
    sub _build_default_typemap {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role requires that you implement a single method, &quot;_build_default_typemap&quot; that will return a KiokuDB::TypeMap instance.</p>
<p>See KiokuDB::TypeMap::Default for details.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
