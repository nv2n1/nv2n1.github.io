---
title: "KiokuDB::TypeMap::Entry::DBIC::ResultSet(3)"
name: "kiokudb-typemap-entry-dbic-resultset"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-dbic-resultset/"
description: "KiokuDB::TypeMap::Entry::DBIC::ResultSet – KiokuDB::TypeMap::Entry for DBIx::Class::ResultSet objects"
---

<p>KiokuDB::TypeMap::Entry::DBIC::ResultSet – KiokuDB::TypeMap::Entry for DBIx::Class::ResultSet objects</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>DESCRIPTION</h2>
<p>The result set is cloned, the clone will have its cache cleared, and then it is simply serialized normally. This is the only DBIx::Class related object that is literally stored in the database, as it represents a memory resident object, not a database resident one.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
