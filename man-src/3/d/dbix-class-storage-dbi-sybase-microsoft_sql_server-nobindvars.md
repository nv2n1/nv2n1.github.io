---
title: "DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server::NoBindVars(3)"
name: "dbix-class-storage-dbi-sybase-microsoft_sql_server-nobindvars"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-microsoft_sql_server-nobindvars/"
description: "DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server::NoBindVars – Support for Microsoft SQL Server via DBD::Sybase without placeholders"
---

<p>DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server::NoBindVars – Support for Microsoft SQL Server via DBD::Sybase without placeholders</p> <h2>SYNOPSIS</h2>
<pre><code>This subclass supports MSSQL server connections via DBD::Sybase when ? style placeholders are not available.</code></pre><h2>DESCRIPTION</h2>
<p>If you are using this driver then your combination of DBD::Sybase and libraries (most likely FreeTDS) does not support ? style placeholders.</p>
<p>This storage driver uses DBIx::Class::Storage::DBI::NoBindVars as a base. This means that bind variables will be interpolated (properly quoted of course) into the SQL query itself, without using bind placeholders.</p>
<p>More importantly this means that caching of prepared statements is explicitly disabled, as the interpolation renders it useless.</p>
<p>In all other respects, it is a subclass of DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
