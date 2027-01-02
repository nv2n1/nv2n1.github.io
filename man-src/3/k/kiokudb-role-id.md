---
title: "KiokuDB::Role::ID(3)"
name: "kiokudb-role-id"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-id/"
description: "KiokuDB::Role::ID – A role for objects who choose their own ID."
---

<p>KiokuDB::Role::ID – A role for objects who choose their own ID.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # typically you set up your own ID role, and map the C&lt;kiokudb_object_id&gt;
    # method to your schema's ID
    package MySchema::ID;
    use Moose::Role;
    with qw(KiokuDB::Role::ID);
    sub kiokudb_object_id { shift-&gt;id };
    requires "id";
    package MySchema::Foo;
    use Moose;
    with qw(MySchema::ID);
    sub id { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a way for objects to determine their own IDs.</p>
<p>You must implement or alias the &quot;kiokudb_object_id&quot; method to return a string.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>kiokudb_object_id</dt> 
<dd>Should return a string to be used as the ID of the object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
