---
title: "DBIx::Class::Storage::DBI::Sybase::MSSQL(3)"
name: "dbix-class-storage-dbi-sybase-mssql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-mssql/"
description: "DBIx::Class::Storage::DBI::Sybase::MSSQL – (DEPRECATED) Legacy storage class for MSSQL via DBD::Sybase"
---

<p>DBIx::Class::Storage::DBI::Sybase::MSSQL – (DEPRECATED) Legacy storage class for MSSQL via DBD::Sybase</p> <h2>NOTE</h2>
<p>Connections through DBD::Sybase are now correctly recognized and reblessed into the appropriate subclass (DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server in the case of MSSQL). Please remove the explicit storage_type setting from your schema.</p> <h2>SYNOPSIS</h2>
<p>This subclass supports MSSQL connected via DBD::Sybase.</p><pre><code>  $schema-&gt;storage_type('::DBI::Sybase::MSSQL');
  $schema-&gt;connect_info('dbi:Sybase:....', ...);</code></pre><h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
