---
title: "DBIx::Class::Storage::DBI::ODBC::ACCESS(3)"
name: "dbix-class-storage-dbi-odbc-access"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-odbc-access/"
description: "DBIx::Class::Storage::DBI::ODBC::ACCESS – Support specific to MS Access over ODBC"
---

<p>DBIx::Class::Storage::DBI::ODBC::ACCESS – Support specific to MS Access over ODBC</p> <h2>DESCRIPTION</h2>
<p>This class implements support specific to Microsoft Access over ODBC.</p>
<p>It is a subclass of DBIx::Class::Storage::DBI::ODBC and DBIx::Class::Storage::DBI::ACCESS, see those classes for more information.</p>
<p>It is loaded automatically by DBIx::Class::Storage::DBI::ODBC when it detects a MS Access back-end.</p>
<p>This driver implements workarounds for &quot;IMAGE&quot; and &quot;MEMO&quot; columns, and DBIx::Class::InflateColumn::DateTime support for &quot;DATETIME&quot; columns.</p> <h2>EXAMPLE DSN</h2>
<pre>  dbi:ODBC:driver={Microsoft Access Driver (*.mdb, *.accdb)};dbq=C:\Users\rkitover\Documents\access_sample.accdb
</pre> <h2>TEXT/IMAGE/MEMO COLUMNS</h2>
<p>Avoid using &quot;TEXT&quot; columns as they will be truncated to 255 bytes. Some other drivers (like ADO) will automatically convert &quot;TEXT&quot; columns to &quot;MEMO&quot;, but the ODBC driver does not.</p>
<p>&quot;IMAGE&quot; columns work correctly, but the statements for inserting or updating an &quot;IMAGE&quot; column will not be cached, due to a bug in the Access ODBC driver.</p>
<p>&quot;MEMO&quot; columns work correctly as well, but you must take care to set LongReadLen to &quot;$max_memo_size * 2 + 1&quot;. This is done for you automatically if you pass LongReadLen in your connect_info; but if you set this attribute directly on the $dbh, keep this limitation in mind.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
