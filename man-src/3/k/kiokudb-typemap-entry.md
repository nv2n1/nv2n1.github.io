---
title: "KiokuDB::TypeMap::Entry(3)"
name: "kiokudb-typemap-entry"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry/"
description: "KiokuDB::TypeMap::Entry – Role for KiokuDB::TypeMap entries"
---

<p>KiokuDB::TypeMap::Entry – Role for KiokuDB::TypeMap entries</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::TypeMap::Foo;
    use Moose;
    with qw(KiokuDB::TypeMap::Entry);
    # or just use KiokuDB::TypeMap::Entry::Std
    sub compile {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the role consumed by all typemap entries.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>compile $class</dt> 
<dd>This method is called by KiokuDB::TypeMap::Resolver for a given class, and should return a KiokuDB::TypeMap::Entry::Compiled object for collapsing and expanding the object. <p>KiokuDB::TypeMap::Entry::Std provides a more concise way of defining typemap entries.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
