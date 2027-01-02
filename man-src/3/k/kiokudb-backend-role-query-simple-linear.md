---
title: "KiokuDB::Backend::Role::Query::Simple::Linear(3)"
name: "kiokudb-backend-role-query-simple-linear"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-query-simple-linear/"
description: "KiokuDB::Backend::Role::Query::Simple::Linear – Query::Simple implemented with a linear scan of all entries."
---

<p>KiokuDB::Backend::Role::Query::Simple::Linear – Query::Simple implemented with a linear scan of all entries.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyBackend;
    use Moose;
    with qw(
        KiokuDB::Backend::Role::Scan
        KiokuDB::Backend::Role::Query::Simple::Linear
    );</code></pre><h2>DESCRIPTION</h2>
<p>This role can provide a primitive &quot;search&quot; facility (the API described in KiokuDB::Backend::Role::Query::Simple) using the api provided by KiokuDB::Backend::Role::Scan. While very inefficient for large data sets, of your databases are small this can be useful.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
