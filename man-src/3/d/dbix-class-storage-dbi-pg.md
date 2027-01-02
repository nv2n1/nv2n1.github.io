---
title: "DBIx::Class::Storage::DBI::Pg(3)"
name: "dbix-class-storage-dbi-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-pg/"
description: "DBIx::Class::Storage::DBI::Pg – Automatic primary key class for PostgreSQL"
---

<p>DBIx::Class::Storage::DBI::Pg – Automatic primary key class for PostgreSQL</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your result (table) classes
  use base 'DBIx::Class::Core';
  __PACKAGE__-&gt;set_primary_key('id');</code></pre><h2>DESCRIPTION</h2>
<p>This class implements autoincrements for PostgreSQL.</p> <h2>POSTGRESQL SCHEMA SUPPORT</h2>
<p>This driver supports multiple PostgreSQL schemas, with one caveat: for performance reasons, data about the search path, sequence names, and so forth is queried as needed and CACHED for subsequent uses.</p>
<p>For this reason, once your schema is instantiated, you should not change the PostgreSQL schema search path for that schema's database connection. If you do, Bad Things may happen.</p>
<p>You should do any necessary manipulation of the search path BEFORE instantiating your schema object, or as part of the on_connect_do option to <b>connect()</b>, for example:</p>

<pre>   my $schema = My::Schema-&gt;connect
                  ( $dsn,$user,$pass,
                    { on_connect_do =&gt;
                        [ 'SET search_path TO myschema, foo, public' ],
                    },
                  );
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
