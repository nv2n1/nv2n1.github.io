---
title: "DBIx::Class::KiokuDB::EntryProxy(3)"
name: "dbix-class-kiokudb-entryproxy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-kiokudb-entryproxy/"
description: "DBIx::Class::KiokuDB::EntryProxy – A proxying result class for KiokuDB objects"
---

<p>DBIx::Class::KiokuDB::EntryProxy – A proxying result class for KiokuDB objects</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kiokudb_object = $schema-&gt;resultset("entries")-&gt;find($id);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the necessary glue to properly inflate resultsets for KiokuDB object into proper instances using KiokuDB.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
