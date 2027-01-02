---
title: "DBIx::Class::Storage::DBI::UniqueIdentifier(3)"
name: "dbix-class-storage-dbi-uniqueidentifier"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-uniqueidentifier/"
description: "DBIx::Class::Storage::DBI::UniqueIdentifier – Storage component for RDBMSes supporting GUID types"
---

<p>DBIx::Class::Storage::DBI::UniqueIdentifier – Storage component for RDBMSes supporting GUID types</p> <h2>DESCRIPTION</h2>
<p>This is a storage component for databases that support GUID types such as &quot;uniqueidentifier&quot;, &quot;uniqueidentifierstr&quot; or &quot;guid&quot;.</p>
<p>GUIDs are generated automatically for PK columns with a supported data_type, as well as non-PK with auto_nextval set.</p> <h2>METHODS</h2> <h3>new_guid</h3>
<p>The composing class must set &quot;new_guid&quot; to the method used to generate a new GUID. It can also set it to &quot;undef&quot;, in which case the user is required to set it, or a runtime error will be thrown. It can be:</p>
<dl> 
<dt>string</dt> 
<dd>In which case it is used as the name of database function to create a new GUID,</dd> 
<dt>coderef</dt> 
<dd>In which case the coderef should return a string GUID, using Data::GUID, or whatever GUID generation method you prefer. It is passed the $self DBIx::Class::Storage reference as a parameter.</dd>
</dl>
<p>For example:</p>

<pre>  $schema-&gt;storage-&gt;new_guid(sub { Data::GUID-&gt;new-&gt;as_string });
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
