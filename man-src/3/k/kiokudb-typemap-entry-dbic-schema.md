---
title: "KiokuDB::TypeMap::Entry::DBIC::Schema(3)"
name: "kiokudb-typemap-entry-dbic-schema"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-dbic-schema/"
description: "KiokuDB::TypeMap::Entry::DBIC::Schema – KiokuDB::TypeMap::Entry for DBIx::Class::Schema objects."
---

<p>KiokuDB::TypeMap::Entry::DBIC::Schema – KiokuDB::TypeMap::Entry for DBIx::Class::Schema objects.</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>DESCRIPTION</h2>
<p>This typemap entry handles references to DBIx::Class::Schema as a scoped singleton.</p>
<p>The ID of the schema is always &quot;dbic:schema&quot;.</p>
<p>References to DBIx::Class::Schema objects which are not a part of the underlying DBIx::Class layout are currently not supported, but may be in the future.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
