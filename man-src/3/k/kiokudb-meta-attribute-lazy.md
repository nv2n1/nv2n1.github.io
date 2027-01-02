---
title: "KiokuDB::Meta::Attribute::Lazy(3)"
name: "kiokudb-meta-attribute-lazy"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-meta-attribute-lazy/"
description: "KiokuDB::Meta::Attribute::Lazy – Trait for lazy loaded attributes"
---

<p>KiokuDB::Meta::Attribute::Lazy – Trait for lazy loaded attributes</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # in your class:
    package Foo;
    use KiokuDB::Class;
    has bar =&gt; (
        traits =&gt; [qw(KiokuDB::Lazy)],
        isa =&gt; "Bar",
        is  =&gt; "ro",
    );
    # Later:
    my $foo = $dir-&gt;lookup($id);
    # bar is not yet loaded, it will be lazily fetched during this call:
    $foo-&gt;bar;</code></pre><h2>DESCRIPTION</h2>
<p>This Moose::Meta::Attribute trait provides lazy loading on a per field basis for objects stored in KiokuDB.</p>
<p>Instead of using proxy objects with AUTOLOAD, overloading, or similar hacks, you can declaratively specify which attributes you want to make lazy, and this will be done cleanly through the MOP.</p>
<p>This is implemented by using a placeholder object, KiokuDB::Thunk which contains references to the ID and the linker, and KiokuDB::Meta::Instance will know to replace the placeholder with the actual loaded object when it is fetched from the object by an accessor.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
