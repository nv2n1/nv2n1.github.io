---
title: "DBIx::Class::Storage::DBI::SQLite(3)"
name: "dbix-class-storage-dbi-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sqlite/"
description: "DBIx::Class::Storage::DBI::SQLite – Automatic primary key class for SQLite"
---

<p>DBIx::Class::Storage::DBI::SQLite – Automatic primary key class for SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your table classes
  use base 'DBIx::Class::Core';
  __PACKAGE__-&gt;set_primary_key('id');</code></pre><h2>DESCRIPTION</h2>
<p>This class implements autoincrements for SQLite.</p> <h3>Known Issues</h3>
<dl> 
<dt>RT79576</dt> 
<dd> <pre> NOTE - This section applies to you only if ALL of these are true:
  * You are or were using DBD::SQLite with a version lesser than 1.38_01
  * You are or were using DBIx::Class versions between 0.08191 and 0.08209
    (inclusive) or between 0.08240-TRIAL and 0.08242-TRIAL (also inclusive)
  * You use objects with overloaded stringification and are feeding them
    to DBIC CRUD methods directly
    </pre> <p>An unfortunate chain of events led to DBIx::Class silently hitting the problem described in RT#79576 &lt;https://rt.cpan.org/Public/Bug/Display.html?id=79576&gt;.</p> <p>In order to trigger the bug condition one needs to supply <b>more than one</b> bind value that is an object with overloaded stringification (numification is not relevant, only stringification is). When this is the case the internal DBIx::Class call to &quot;$sth-&gt;bind_param&quot; would be executed in a way that triggers the above-mentioned DBD::SQLite bug. As a result all the logs and tracers will contain the expected values, however SQLite will receive <b>all</b> these bind positions being set to the value of the <b>last</b> supplied stringifiable object.</p> <p>Even if you upgrade DBIx::Class (which works around the bug starting from version 0.08210) you may still have corrupted/incorrect data in your database. DBIx::Class warned about this condition for several years, hoping to give anyone affected sufficient notice of the potential issues. The warning was removed in 2015/v0.082820.</p> </dd>
</dl> <h2>METHODS</h2> <h3>connect_call_use_foreign_keys</h3>
<p>Used as:</p>

<pre>    on_connect_call =&gt; 'use_foreign_keys'
</pre>
<p>In connect_info to turn on foreign key (including cascading) support for recent versions of SQLite and DBD::SQLite.</p>
<p>Executes:</p>

<pre>  PRAGMA foreign_keys = ON
</pre>
<p>See &lt;http://www.sqlite.org/foreignkeys.html&gt; for more information.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
