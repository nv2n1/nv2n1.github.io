---
title: "KiokuDB::Class(3)"
name: "kiokudb-class"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-class/"
description: "KiokuDB::Class – KiokuDB specific metaclass"
---

<p>KiokuDB::Class – KiokuDB specific metaclass</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use KiokuDB::Class; # instead of Moose
    has bar =&gt; (
        traits =&gt; [qw(KiokuDB::Lazy)],
        ...
    );</code></pre><h2>DESCRIPTION</h2>
<p>This Moose wrapper provides some metaclass extensions in order to more tightly integrate your class with KiokuDB.</p>
<p>Currently only KiokuDB::Meta::Attribute::Lazy is set up (by extending Moose::Meta::Instance with a custom role to support it), but in the future indexing, identity, and various optimizations will be supported by this.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
