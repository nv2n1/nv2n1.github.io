---
title: "DBIx::Class::Storage::DBI::Firebird::Common(3)"
name: "dbix-class-storage-dbi-firebird-common"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-firebird-common/"
description: "DBIx::Class::Storage::DBI::Firebird::Common – Driver Base Class for the Firebird RDBMS"
---

<p>DBIx::Class::Storage::DBI::Firebird::Common – Driver Base Class for the Firebird RDBMS</p> <h2>DESCRIPTION</h2>
<p>This class implements autoincrements for Firebird using &quot;RETURNING&quot; as well as auto_nextval, savepoints and server version detection.</p> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;last_insert_id&quot; support by default only works for Firebird versions 2 or greater, auto_nextval however should work with earlier versions.</dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
