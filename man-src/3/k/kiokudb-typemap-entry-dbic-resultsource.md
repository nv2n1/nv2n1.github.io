---
title: "KiokuDB::TypeMap::Entry::DBIC::ResultSource(3)"
name: "kiokudb-typemap-entry-dbic-resultsource"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-dbic-resultsource/"
description: "KiokuDB::TypeMap::Entry::DBIC::ResultSource – KiokuDB::TypeMap::Entry for DBIx::Class::ResultSource objects."
---

<p>KiokuDB::TypeMap::Entry::DBIC::ResultSource – KiokuDB::TypeMap::Entry for DBIx::Class::ResultSource objects.</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>DESCRIPTION</h2>
<p>This tyepmap entry resolves result source handles symbolically by name.</p>
<p>References to the handle receive a special ID in the form:</p>

<pre>    dbic:schema:rs:$name
</pre>
<p>and are not actually written to storage.</p>
<p>Looking up such an ID causes the backend to dynamically search for such a resultset in the DBIx::Class::Schema.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
