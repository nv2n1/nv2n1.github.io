---
title: "KiokuDB::Backend::Role::Query(3)"
name: "kiokudb-backend-role-query"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-query/"
description: "KiokuDB::Backend::Role::Query – Backend specific query API"
---

<p>KiokuDB::Backend::Role::Query – Backend specific query API</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Role::Query);
    sub search {
        my ( $self, @args ) = @_;
        # return all entries in the root set matching @args (backend specific)
        return Data::Stream::Bulk::Foo-&gt;new(...);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role is for backend specific searching. Anything that is not KiokuDB::Backend::Role::Query::Simple is a backend specific search, be it a Search::GIN::Query, or something else.</p>
<p>The backend is expected to interpret the search arguments which are passed through from &quot;search&quot; in KiokuDB as is, and return a Data::Stream::Bulk of matching entries.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
