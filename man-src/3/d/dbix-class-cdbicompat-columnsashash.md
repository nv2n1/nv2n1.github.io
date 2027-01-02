---
title: "DBIx::Class::CDBICompat::ColumnsAsHash(3)"
name: "dbix-class-cdbicompat-columnsashash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-cdbicompat-columnsashash/"
description: "DBIx::Class::CDBICompat::ColumnsAsHash – Emulates the behavior of Class::DBI where the object can be accessed as a hash of columns."
---

<p>DBIx::Class::CDBICompat::ColumnsAsHash – Emulates the behavior of Class::DBI where the object can be accessed as a hash of columns.</p> <h2>SYNOPSIS</h2>
<pre><code>See DBIx::Class::CDBICompat for usage directions.</code></pre><h2>DESCRIPTION</h2>
<p>Emulates the <i>undocumented</i> behavior of Class::DBI where the object can be accessed as a hash of columns. This is often used as a performance hack.</p>

<pre>    my $column = $result-&gt;{column};
</pre> <h3>Differences from Class::DBI</h3>
<p>If &quot;DBIC_CDBICOMPAT_HASH_WARN&quot; is true it will warn when a column is accessed as a hash key.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
