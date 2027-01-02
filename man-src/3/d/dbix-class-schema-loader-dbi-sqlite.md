---
title: "DBIx::Class::Schema::Loader::DBI::SQLite(3)"
name: "dbix-class-schema-loader-dbi-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi-sqlite/"
description: "DBIx::Class::Schema::Loader::DBI::SQLite – DBIx::Class::Schema::Loader::DBI SQLite Implementation."
---

<p>DBIx::Class::Schema::Loader::DBI::SQLite – DBIx::Class::Schema::Loader::DBI SQLite Implementation.</p> <h2>DESCRIPTION</h2>
<p>See DBIx::Class::Schema::Loader and DBIx::Class::Schema::Loader::Base.</p> <h2>METHODS</h2> <h3>rescan</h3>
<p>SQLite will fail all further commands on a connection if the underlying schema has been modified. Therefore, any runtime changes requiring &quot;rescan&quot; also require us to re-connect to the database. The &quot;rescan&quot; method here handles that reconnection for you, but beware that this must occur for any other open sqlite connections as well.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base, DBIx::Class::Schema::Loader::DBI</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
