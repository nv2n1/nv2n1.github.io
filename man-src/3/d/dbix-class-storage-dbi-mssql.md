---
title: "DBIx::Class::Storage::DBI::MSSQL(3)"
name: "dbix-class-storage-dbi-mssql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-mssql/"
description: "DBIx::Class::Storage::DBI::MSSQL – Base Class for Microsoft SQL Server support in DBIx::Class"
---

<p>DBIx::Class::Storage::DBI::MSSQL – Base Class for Microsoft SQL Server support in DBIx::Class</p> <h2>SYNOPSIS</h2>
<p>This is the base class for Microsoft SQL Server support, used by DBIx::Class::Storage::DBI::ODBC::Microsoft_SQL_Server and DBIx::Class::Storage::DBI::Sybase::Microsoft_SQL_Server.</p><h2>IMPLEMENTATION NOTES</h2> <h3>IDENTITY information</h3>
<p>Microsoft SQL Server supports three methods of retrieving the IDENTITY value for inserted row: IDENT_CURRENT, @@IDENTITY, and <b>SCOPE_IDENTITY()</b>. SCOPE_IDENTITY is used here because it is the safest. However, it must be called is the same execute statement, not just the same connection.</p>
<p>So, this implementation appends a SELECT <b>SCOPE_IDENTITY()</b> statement onto each INSERT to accommodate that requirement.</p>
<p>&quot;SELECT @@IDENTITY&quot; can also be used by issuing:</p>

<pre>  $self-&gt;_identity_method('@@identity');
</pre>
<p>it will only be used if <b>SCOPE_IDENTITY()</b> fails.</p>
<p>This is more dangerous, as inserting into a table with an on insert trigger that inserts into another table with an identity will give erroneous results on recent versions of SQL Server.</p> <h3>identity insert</h3>
<p>Be aware that we have tried to make things as simple as possible for our users. For MSSQL that means that when a user tries to create a row, while supplying an explicit value for an autoincrementing column, we will try to issue the appropriate database call to make this possible, namely &quot;SET IDENTITY_INSERT $table_name ON&quot;. Unfortunately this operation in MSSQL requires the &quot;db_ddladmin&quot; privilege, which is normally not included in the standard write-permissions.</p> <h3>Ordered Subselects</h3>
<p>If you attempted the following query (among many others) in Microsoft SQL Server</p>

<pre> $rs-&gt;search ({}, {
  prefetch =&gt; 'relation',
  rows =&gt; 2,
  offset =&gt; 3,
 });
</pre>
<p>You may be surprised to receive an exception. The reason for this is a quirk in the MSSQL engine itself, and sadly doesn't have a sensible workaround due to the way DBIC is built. DBIC can do truly wonderful things with the aid of subselects, and does so automatically when necessary. The list of situations when a subselect is necessary is long and still changes often, so it can not be exhaustively enumerated here. The general rule of thumb is a joined has_many relationship with limit/group applied to the left part of the join.</p>
<p>In its &quot;pursuit of standards&quot; Microsft SQL Server goes to great lengths to forbid the use of ordered subselects. This breaks a very useful group of searches like &quot;Give me things number 4 to 6 (ordered by name), and prefetch all their relations, no matter how many&quot;. While there is a hack which fools the syntax checker, the optimizer may <b>still elect to break the subselect</b>. Testing has determined that while such breakage does occur (the test suite contains an explicit test which demonstrates the problem), it is relative rare. The benefits of ordered subselects are on the other hand too great to be outright disabled for MSSQL.</p>
<p>Thus compromise between usability and perfection is the MSSQL-specific resultset attribute &quot;unsafe_subselect_ok&quot;. It is deliberately not possible to set this on the Storage level, as the user should inspect (and preferably regression-test) the return of every such ResultSet individually. The example above would work if written like:</p>

<pre> $rs-&gt;search ({}, {
  unsafe_subselect_ok =&gt; 1,
  prefetch =&gt; 'relation',
  rows =&gt; 2,
  offset =&gt; 3,
 });
</pre>
<p>If it is possible to rewrite the <b>search()</b> in a way that will avoid the need for this flag - you are urged to do so. If DBIC internals insist that an ordered subselect is necessary for an operation, and you believe there is a different/better way to get the same result - please file a bugreport.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
