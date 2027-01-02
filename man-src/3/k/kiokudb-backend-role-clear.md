---
title: "KiokuDB::Backend::Role::Clear(3)"
name: "kiokudb-backend-role-clear"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-clear/"
description: "KiokuDB::Backend::Role::Clear – Backend clearing api"
---

<p>KiokuDB::Backend::Role::Clear – Backend clearing api</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::Backend::MySpecialBackend;
    use Moose;
    use namespace::clean -except =&gt; 'meta';
    with qw(
        KiokuDB::Backend
        KiokuDB::Backend::Role::Clear
    );
    sub clear {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This backend role provides an api for removing all entries from a backend.</p>
<p>This is optionally used by the dump loader script, and parts of the test suite.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>clear</dt> 
<dd>This method should clear all entries in the backend.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
