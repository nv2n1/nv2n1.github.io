---
title: "KiokuDB::Thunk(3)"
name: "kiokudb-thunk"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-thunk/"
description: "KiokuDB::Thunk – Internal only placeholder for deferred objects"
---

<p>KiokuDB::Thunk – Internal only placeholder for deferred objects</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # do not use directly,
    # KiokuDB::Meta::Attribute::Lazy, KiokuDB::Meta::Instance and
    # KiokuDB::TypeMap::Entry::MOP will do the actual thunking of data so that
    # the thunk will never be visible unless you break encapsulation.</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal placeholder object. It will be used on attributes that you mark with KiokuDB::Meta::Attribute::Lazy automatically, and should never be visible to the user because KiokuDB::Meta::Instance will automatically inflate it before it's even seen by the accessor's code.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
