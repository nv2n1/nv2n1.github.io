---
title: "DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server::Cursor(3)"
name: "dbix-class-storage-dbi-ado-microsoft_sql_server-cursor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-ado-microsoft_sql_server-cursor/"
description: "DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server::Cursor – Remove trailing NULLs in binary data and normalize GUIDs for MSSQL over ADO"
---

<p>DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server::Cursor – Remove trailing NULLs in binary data and normalize GUIDs for MSSQL over ADO</p> <h2>DESCRIPTION</h2>
<p>This class is for removing trailing &quot;NULL&quot;s from binary data and removing braces from GUIDs retrieved from Microsoft SQL Server over ADO.</p>
<p>You probably don't want to be here, see DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server for information on the Microsoft SQL Server driver for ADO and DBIx::Class::Storage::DBI::MSSQL for the Microsoft SQL Server driver base class.</p>
<p>Unfortunately when using DBD::ADO, binary data comes back padded with trailing &quot;NULL&quot;s and GUIDs come back wrapped in braces, the purpose of this class is to remove the &quot;NULL&quot;s and braces. DBIx::Class::Storage::DBI::ADO::Microsoft_SQL_Server sets cursor_class to this class by default. It is overridable via your connect_info.</p>
<p>You can use DBIx::Class::Cursor::Cached safely with this class and not lose the binary data normalizing functionality, ::Cursor::Cached uses the underlying class data for the inner cursor class.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
