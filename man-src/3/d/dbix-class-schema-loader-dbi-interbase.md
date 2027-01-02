---
title: "DBIx::Class::Schema::Loader::DBI::InterBase(3)"
name: "dbix-class-schema-loader-dbi-interbase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi-interbase/"
description: "DBIx::Class::Schema::Loader::DBI::InterBase – DBIx::Class::Schema::Loader::DBI Firebird Implementation."
---

<p>DBIx::Class::Schema::Loader::DBI::InterBase – DBIx::Class::Schema::Loader::DBI Firebird Implementation.</p> <h2>DESCRIPTION</h2>
<p>See DBIx::Class::Schema::Loader and DBIx::Class::Schema::Loader::Base.</p> <h2>COLUMN NAME CASE ISSUES</h2>
<p>By default column names from unquoted DDL will be generated in lowercase, for consistency with other backends.</p>
<p>Set the preserve_case option to true if you would like to have column names in the internal case, which is uppercase for DDL that uses unquoted identifiers.</p>
<p>Do not use quoting (the quote_char option in connect_info when in the default &quot;preserve_case =&gt; 0&quot; mode.</p>
<p>Be careful to also not use any SQL reserved words in your DDL.</p>
<p>This will generate lowercase column names (as opposed to the actual uppercase names) in your Result classes that will only work with quoting off.</p>
<p>Mixed-case table and column names will be ignored when this option is on and will not work with quoting turned off.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base, DBIx::Class::Schema::Loader::DBI</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
