---
title: "DBIx::Class::Schema::Loader::DBI::Component::QuotedDefault(3)"
name: "dbix-class-schema-loader-dbi-component-quoteddefault"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi-component-quoteddefault/"
description: "DBIx::Class::Schema::Loader::DBI::Component::QuotedDefault – Loader::DBI Component to parse quoted default constants and functions"
---

<p>DBIx::Class::Schema::Loader::DBI::Component::QuotedDefault -- Loader::DBI Component to parse quoted default constants and functions</p> <h2>DESCRIPTION</h2>
<p>If &quot;COLUMN_DEF&quot; from &quot;column_info&quot; in DBI returns character constants quoted, then we need to remove the quotes. This also allows distinguishing between default functions without information schema introspection.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base, DBIx::Class::Schema::Loader::DBI</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
