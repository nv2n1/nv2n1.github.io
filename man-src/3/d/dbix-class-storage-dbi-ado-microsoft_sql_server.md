---
title: "DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server(3)"
name: "dbix-class-storage-dbi-ado-microsoft_sql_server"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-ado-microsoft_sql_server/"
description: "DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server – Support for Microsoft SQL Server via DBD::ADO"
---

<p>DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server – Support for Microsoft SQL Server via DBD::ADO</p> <h2>SYNOPSIS</h2>
<pre><code>This subclass supports MSSQL server connections via DBD::ADO.</code></pre><h2>DESCRIPTION</h2>
<p>The MSSQL specific functionality is provided by DBIx::Class::Storage::DBI::MSSQL.</p> <h2>EXAMPLE DSN</h2>
<pre>  dbi:ADO:provider=sqlncli10;server=EEEBOX\SQLEXPRESS
</pre> <h2>CAVEATS</h2> <h3>identities</h3>
<p>&quot;_identity_method&quot; is set to @@identity, as SCOPE_IDENTITY() doesn't work with DBD::ADO. See &quot;IMPLEMENTATION NOTES&quot; in DBIx::Class::Storage::DBI::MSSQL for caveats regarding this.</p> <h3>truncation bug</h3>
<p>There is a bug with MSSQL ADO providers where data gets truncated based on the size of the bind sizes in the first prepare call:</p>
<p>&lt;https://rt.cpan.org/Ticket/Display.html?id=52048&gt;</p>
<p>The &quot;ado_size&quot; workaround is used (see &quot;ADO providers&quot; in DBD::ADO) with the approximate maximum size of the data_type of the bound column, or 8000 (maximum VARCHAR size) if the data_type is not available.</p>
<p>Please report problems with this driver and send patches.</p> <h3>LongReadLen</h3>
<p>&quot;LongReadLen&quot; is set to &quot;LongReadLen * 2 + 1&quot; on connection as it is necessary for some LOB types. Be aware of this if you localize this value on the $dbh directly.</p> <h3>binary data</h3>
<p>Due perhaps to the ado_size workaround we use, and/or other reasons, binary data such as &quot;varbinary&quot; column data comes back padded with trailing &quot;NULL&quot; chars. The Cursor class for this driver (DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server::Cursor) removes them, of course if your binary data is actually &quot;NULL&quot; padded that may be an issue to keep in mind when using this driver.</p> <h3>uniqueidentifier columns</h3>
<p>uniqueidentifier columns come back from ADO wrapped in braces and must be submitted to the MSSQL ADO driver wrapped in braces. We take care of this transparently in this driver and the associated Cursor class (DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server::Cursor) so that you don't have to use braces in most cases (except in literal SQL, in those cases you will have to add the braces yourself.)</p> <h3>fractional seconds</h3>
<p>Fractional seconds with DBIx::Class::InflateColumn::DateTime are not currently supported, datetimes are truncated at the second.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
