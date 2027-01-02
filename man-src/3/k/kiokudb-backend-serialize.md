---
title: "KiokuDB::Backend::Serialize(3)"
name: "kiokudb-backend-serialize"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize/"
description: "KiokuDB::Backend::Serialize – Serialization role for backends"
---

<p>KiokuDB::Backend::Serialize – Serialization role for backends</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::Backend::Serialize::Foo;
    use Moose::Role;
    use Foo;
    use namespace::clean -except =&gt; 'meta';
    with qw(KiokuDB::Backend::Serialize);
    sub serialize {
        my ( $self, $entry ) = @_;
        Foo::serialize($entry)
    }
    sub deserialize {
        my ( $self, $blob ) = @_;
        Foo::deserialize($blob);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role provides provides a consistent way to use serialization modules to handle backend serialization.</p>
<p>See KiokuDB::Backend::Serialize::Storable, KiokuDB::Backend::Serialize::YAML and KiokuDB::Backend::Serialize::JSON for examples.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>serializate $entry</dt> 
<dd>Takes a KiokuDB::Entry as an argument. Should return a value suitable for storage by the backend.</dd> 
<dt>deserialize $blob</dt> 
<dd>Takes whatever &quot;serializate&quot; returned and should inflate and return a KiokuDB::Entry.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
