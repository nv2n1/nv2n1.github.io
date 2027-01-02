---
title: "KiokuDB::TypeMap::Entry::DBIC::Row(3)"
name: "kiokudb-typemap-entry-dbic-row"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-dbic-row/"
description: "KiokuDB::TypeMap::Entry::DBIC::Row – KiokuDB::TypeMap::Entry for DBIx::Class::Row objects."
---

<p>KiokuDB::TypeMap::Entry::DBIC::Row – KiokuDB::TypeMap::Entry for DBIx::Class::Row objects.</p> <h2>VERSION</h2>
<p>version 1.23</p> <h2>DESCRIPTION</h2>
<p>DBIx::Class::Row objects are resolved symbolically using the special ID format:</p>

<pre>    dbic:row:$json
</pre>
<p>The $json string is a serialization of:</p>

<pre>    [ $result_source_name, @primary_key_values ]
</pre>
<p>The row objects are not actually written to the KiokuDB storage, as they are already present in the other tables.</p>
<p>Looking up an object with such an ID is a dynamic lookup that delegates to the DBIx::Class::Schema and resultsets.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
