---
title: "DBIx::Class::Schema::Loader::DBI::MSSQL(3)"
name: "dbix-class-schema-loader-dbi-mssql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi-mssql/"
description: "DBIx::Class::Schema::Loader::DBI::MSSQL – DBIx::Class::Schema::Loader::DBI MSSQL Implementation."
---

<p>DBIx::Class::Schema::Loader::DBI::MSSQL – DBIx::Class::Schema::Loader::DBI MSSQL Implementation.</p> <h2>DESCRIPTION</h2>
<p>Base driver for Microsoft SQL Server, used by DBIx::Class::Schema::Loader::DBI::Sybase::Microsoft_SQL_Server for support via DBD::Sybase and DBIx::Class::Schema::Loader::DBI::ODBC::Microsoft_SQL_Server for support via DBD::ODBC.</p>
<p>See DBIx::Class::Schema::Loader and DBIx::Class::Schema::Loader::Base for usage information.</p> <h2>CASE SENSITIVITY</h2>
<p>Most MSSQL databases use &quot;CI&quot; (case-insensitive) collation, for this reason generated column names are lower-cased as this makes them easier to work with in DBIx::Class.</p>
<p>We attempt to detect the database collation at startup for any database included in db_schema, and set the column lowercasing behavior accordingly, as lower-cased column names do not work on case-sensitive databases.</p>
<p>To manually control case-sensitive mode, put:</p>

<pre>    preserve_case =&gt; 1|0
</pre>
<p>in your Loader options.</p>
<p>See preserve_case.</p>
<p><b>NOTE:</b> this option used to be called &quot;case_sensitive_collation&quot;, but has been renamed to a more generic option.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader::DBI::Sybase::Microsoft_SQL_Server, DBIx::Class::Schema::Loader::DBI::ODBC::Microsoft_SQL_Server, DBIx::Class::Schema::Loader, DBIx::Class::Schema::Loader::Base, DBIx::Class::Schema::Loader::DBI</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
