---
title: "KiokuDB::Meta::Attribute::DoNotSerialize(3)"
name: "kiokudb-meta-attribute-donotserialize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-meta-attribute-donotserialize/"
description: "KiokuDB::Meta::Attribute::DoNotSerialize – Trait for skipped attributes"
---

<p>KiokuDB::Meta::Attribute::DoNotSerialize – Trait for skipped attributes</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # in your class:
    package Foo;
    use Moose;
    has bar =&gt; (
        traits =&gt; [qw(KiokuDB::DoNotSerialize)],
        isa =&gt; "Bar",
        is  =&gt; "ro",
        lazy_build =&gt; 1,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This Moose::Meta::Attribute trait provides tells KiokuDB to skip an attribute when serializing.</p>
<p>KiokuDB also recognizes MooseX::Meta::Attribute::Trait::DoNotSerialize, but if you don't want to install MooseX::Storage you can use this instead.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
