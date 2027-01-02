---
title: "DBIx::Class::Storage::DBI::SQLAnywhere::Cursor(3)"
name: "dbix-class-storage-dbi-sqlanywhere-cursor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sqlanywhere-cursor/"
description: "DBIx::Class::Storage::DBI::SQLAnywhere::Cursor – GUID Support for SQL Anywhere over DBD::SQLAnywhere"
---

<p>DBIx::Class::Storage::DBI::SQLAnywhere::Cursor – GUID Support for SQL Anywhere over DBD::SQLAnywhere</p> <h2>DESCRIPTION</h2>
<p>This class is for normalizing GUIDs retrieved from SQL Anywhere via DBD::SQLAnywhere.</p>
<p>You probably don't want to be here, see DBIx::Class::Storage::DBI::SQLAnywhere for information on the SQL Anywhere driver.</p>
<p>Unfortunately when using DBD::SQLAnywhere, GUIDs come back in binary, the purpose of this class is to transform them to text. DBIx::Class::Storage::DBI::SQLAnywhere sets cursor_class to this class by default. It is overridable via your connect_info.</p>
<p>You can use DBIx::Class::Cursor::Cached safely with this class and not lose the GUID normalizing functionality, ::Cursor::Cached uses the underlying class data for the inner cursor class.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
