---
title: "DBIx::Class::Storage::DBI::ODBC::SQL_Anywhere(3)"
name: "dbix-class-storage-dbi-odbc-sql_anywhere"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-odbc-sql_anywhere/"
description: "DBIx::Class::Storage::DBI::ODBC::SQL_Anywhere – Driver for using Sybase SQL Anywhere through ODBC"
---

<p>DBIx::Class::Storage::DBI::ODBC::SQL_Anywhere – Driver for using Sybase SQL Anywhere through ODBC</p> <h2>SYNOPSIS</h2>
<pre><code>All functionality is provided by DBIx::Class::Storage::DBI::SQLAnywhere, see that module for details.</code></pre><h2>CAVEATS</h2> <h3>uniqueidentifierstr data type</h3>
<p>If you use the &quot;uniqueidentifierstr&quot; type with this driver, your queries may fail with:</p>

<pre>  Data truncated (SQL-01004)
</pre>
<p><b>WORKAROUND:</b> use the &quot;uniqueidentifier&quot; type instead, it is more efficient anyway.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
