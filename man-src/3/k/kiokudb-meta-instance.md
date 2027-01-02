---
title: "KiokuDB::Meta::Instance(3)"
name: "kiokudb-meta-instance"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-meta-instance/"
description: "KiokuDB::Meta::Instance – Moose::Meta::Instance level support for lazy loading."
---

<p>KiokuDB::Meta::Instance – Moose::Meta::Instance level support for lazy loading.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # use KiokuDB::Meta::Attribute::Lazy</code></pre><h2>DESCRIPTION</h2>
<p>This role is applied to the meta instance class automatically by KiokuDB::Class. When it finds KiokuDB::Thunk objects in the low level attribute storage it will cause them to be loaded.</p>
<p>This allows your Moose::Meta::Attributes to remain oblivious to the fact that the value is deferred, making sure that all the type constraints, lazy defaults, and various other Moose features continue to work normally.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
