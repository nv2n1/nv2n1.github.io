---
title: "DBIx::Class::Storage::DBI::Oracle(3)"
name: "dbix-class-storage-dbi-oracle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-oracle/"
description: "DBIx::Class::Storage::DBI::Oracle – Base class for Oracle driver"
---

<p>DBIx::Class::Storage::DBI::Oracle – Base class for Oracle driver</p> <h2>DESCRIPTION</h2>
<p>This class simply provides a mechanism for discovering and loading a sub-class for a specific version Oracle backend. It should be transparent to the user.</p>
<p>For Oracle major versions &lt; 9 it loads the ::Oracle::WhereJoins subclass, which unrolls the ANSI join style DBIC normally generates into entries in the WHERE clause for compatibility purposes. To force usage of this version no matter the database version, add</p>

<pre>  __PACKAGE__-&gt;storage_type('::DBI::Oracle::WhereJoins');
</pre>
<p>to your Schema class.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
