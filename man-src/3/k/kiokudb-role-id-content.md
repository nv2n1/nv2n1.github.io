---
title: "KiokuDB::Role::ID::Content(3)"
name: "kiokudb-role-id-content"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-id-content/"
description: "KiokuDB::Role::ID::Content – Content dependent object IDs"
---

<p>KiokuDB::Role::ID::Content – Content dependent object IDs</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package BLOB;
    use Moose;
    use Digest::SHA1;
    with qw(KiokuDB::Role::ID::Content);
    sub kiokudb_object_id {
        my $self = shift;
        sha1_hex($self-&gt;data);
    }
    has data =&gt; (
        isa =&gt; "Str",
        is  =&gt; "ro",
        required =&gt; 1,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This is a role for KiokuDB::Role::Immutable objects whose IDs depend on their content, or in other words content addressable objects.</p>
<p>A canonical example is a string identified by its SHA-1 hash, as is demonstrated in the &quot;SYNOPSIS&quot;.</p>
<p>Objects which do this role are never updated in the database just like KiokuDB::Role::Immutable objects.</p>
<p>Additionally, it is not an error to insert such objects twice since the objects are assumed to be identical.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
