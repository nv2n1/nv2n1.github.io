---
title: "DBIx::Class::Storage::DBI::ADO::MS_Jet(3)"
name: "dbix-class-storage-dbi-ado-ms_jet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-ado-ms_jet/"
description: "DBIx::Class::Storage::DBI::ADO::MS_Jet – Support for MS Access over ADO"
---

<p>DBIx::Class::Storage::DBI::ADO::MS_Jet – Support for MS Access over ADO</p> <h2>DESCRIPTION</h2>
<p>This driver is a subclass of DBIx::Class::Storage::DBI::ADO and DBIx::Class::Storage::DBI::ACCESS for connecting to MS Access via DBD::ADO.</p>
<p>See the documentation for DBIx::Class::Storage::DBI::ACCESS for information on the MS Access driver for DBIx::Class.</p>
<p>This driver implements workarounds for &quot;TEXT/IMAGE/MEMO&quot; columns, sets the cursor_class to DBIx::Class::Storage::DBI::ADO::MS_Jet::Cursor to normalize returned &quot;GUID&quot; values and provides DBIx::Class::InflateColumn::DateTime support for &quot;DATETIME&quot; columns.</p> <h2>EXAMPLE DSNs</h2>
<pre>  # older Access versions:
  dbi:ADO:Microsoft.Jet.OLEDB.4.0;Data Source=C:\Users\rkitover\Documents\access_sample.accdb
  # newer Access versions:
  dbi:ADO:Provider=Microsoft.ACE.OLEDB.12.0;Data Source=C:\Users\rkitover\Documents\access_sample.accdb;Persist Security Info=False'
</pre> <h2>TEXT/IMAGE/MEMO COLUMNS</h2>
<p>The ADO driver does not suffer from the problems the ODBC driver has with these types of columns. You can use them safely.</p>
<p>When you execute a &quot;CREATE TABLE&quot; statement over this driver with a &quot;TEXT&quot; column, it will be converted to &quot;MEMO&quot;, while in the ODBC driver it is converted to VARCHAR(255).</p>
<p>However, the caveat about LongReadLen having to be twice the max size of your largest &quot;MEMO/TEXT&quot; column +1 still applies. DBD::ADO sets LongReadLen to a large value by default, so it should be safe to just leave it unset. If you do pass a LongReadLen in your connect_info, it will be multiplied by two and 1 added, just as for the ODBC driver.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
