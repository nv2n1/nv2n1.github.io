---
title: "Data::Stream::Bulk::DBIC(3)"
name: "data-stream-bulk-dbic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stream-bulk-dbic/"
description: "Data::Stream::Bulk::DBIC – Iterate DBIC resultsets with Data::Stream::Bulk"
---

<p>Data::Stream::Bulk::DBIC – Iterate DBIC resultsets with Data::Stream::Bulk</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        Data::Stream::Bulk::DBIC-&gt;new(
                resultset =&gt; scalar($schema-&gt;rs("Foo")-&gt;search(...))
        );</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper for DBIx::Class::ResultSet that fits the Data::Stream::Bulk api.</p>
<p>Due to the fact that DBIC inflation overhead is fairly negligiable to that of iteration though, I haven't actually bothered to make it bulk.</p>
<p>If DBIx::Class::Cursor will support n-at-a-time fetching as opposed to one-at-a-time or all-at-a-time at some point in the future this class will be updated to match.</p> <h2>METHODS</h2>
<dl> 
<dt>get_more</dt> 
<dd>See Data::Stream::Bulk::DoneFlag. <p>Returns a single row. In the future this should return more than one row.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
