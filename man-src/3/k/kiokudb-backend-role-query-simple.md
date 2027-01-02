---
title: "KiokuDB::Backend::Role::Query::Simple(3)"
name: "kiokudb-backend-role-query-simple"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-query-simple/"
description: "KiokuDB::Backend::Role::Query::Simple – Simple query api"
---

<p>KiokuDB::Backend::Role::Query::Simple – Simple query api</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Role::Query::Simple);
    sub simple_search {
        my ( $self, $proto ) = @_;
        # return all candidate entries in the root set matching fields in $proto
        return Data::Stream::Bulk::Foo-&gt;new(...);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This role requires a &quot;simple_search&quot; method to be implemented.</p>
<p>The method accepts one argument, the hash of the proto to search for.</p>
<p>This is still loosely defined, but the basic functionality is based on attribute matching:</p>

<pre>    $kiokudb-&gt;search({ name =&gt; &quot;Mia&quot; });
</pre>
<p>will search for objects whose &quot;name&quot; attribute contains the string &quot;Mia&quot;.</p>
<p>More complex operations will be defined in the future.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
