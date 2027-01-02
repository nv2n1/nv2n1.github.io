---
title: "DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server(3)"
name: "dbix-class-storage-dbi-sybase-microsoft_sql_server"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-microsoft_sql_server/"
description: "DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server – Support for Microsoft SQL Server via DBD::Sybase"
---

<p>DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server – Support for Microsoft SQL Server via DBD::Sybase</p> <h2>SYNOPSIS</h2>
<pre><code>This subclass supports MSSQL server connections via DBD::Sybase.</code></pre><h2>DESCRIPTION</h2>
<p>This driver tries to determine whether your version of DBD::Sybase and supporting libraries (usually FreeTDS) support using placeholders, if not the storage will be reblessed to DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server::NoBindVars.</p>
<p>The MSSQL specific functionality is provided by DBIx::Class::Storage::DBI::MSSQL.</p> <h2>METHODS</h2> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set:</p>

<pre>  $dbh-&gt;syb_date_fmt('ISO_strict'); # output fmt: 2004-08-21T14:36:48.080Z
</pre>
<p>On connection for use with DBIx::Class::InflateColumn::DateTime</p>
<p>This works for both &quot;DATETIME&quot; and &quot;SMALLDATETIME&quot; columns, although &quot;SMALLDATETIME&quot; columns only have minute precision.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
