---
title: "DBIx::Class::Storage::DBI::IdentityInsert(3)"
name: "dbix-class-storage-dbi-identityinsert"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-identityinsert/"
description: "DBIx::Class::Storage::DBI::IdentityInsert – Storage Component for Sybase ASE and MSSQL for Identity Inserts / Updates"
---

<p>DBIx::Class::Storage::DBI::IdentityInsert – Storage Component for Sybase ASE and MSSQL for Identity Inserts / Updates</p> <h2>DESCRIPTION</h2>
<p>This is a storage component for Sybase ASE (DBIx::Class::Storage::DBI::Sybase::ASE) and Microsoft SQL Server (DBIx::Class::Storage::DBI::MSSQL) to support identity inserts, that is inserts of explicit values into &quot;IDENTITY&quot; columns.</p>
<p>This is done by wrapping &quot;INSERT&quot; operations in a pair of table identity toggles like:</p>

<pre>  SET IDENTITY_INSERT $table ON
  $sql
  SET IDENTITY_INSERT $table OFF
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
