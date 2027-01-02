---
title: "DBIx::Class::PK(3)"
name: "dbix-class-pk"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-pk/"
description: "DBIx::Class::PK – Primary Key class"
---

<p>DBIx::Class::PK – Primary Key class</p>  <h2>DESCRIPTION</h2>
<p>This class contains methods for handling primary keys and methods depending on them.</p> <h2>METHODS</h2> <h3>id</h3>
<p>Returns the primary key(s) for a row. Can't be called as a class method.</p> <h3>ID</h3>
<p>Returns a unique id string identifying a result object by primary key. Used by DBIx::Class::CDBICompat::LiveObjectIndex and DBIx::Class::ObjectCache.</p>
<dl> 
<dt>WARNING</dt> 
<dd>The default &quot;_create_ID&quot; method used by this function orders the returned values by the alphabetical order of the primary column names, <b>unlike</b> the &quot;id&quot; method, which follows the same order in which columns were fed to &quot;set_primary_key&quot; in DBIx::Class::ResultSource.</dd>
</dl> <h3>ident_condition</h3>
<pre>  my $cond = $result_source-&gt;ident_condition();
  my $cond = $result_source-&gt;ident_condition('alias');
</pre>
<p>Produces a condition hash to locate a row based on the primary key(s).</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
