---
title: "DBIx::Class::Storage::DBI::mysql(3)"
name: "dbix-class-storage-dbi-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-mysql/"
description: "DBIx::Class::Storage::DBI::mysql – Storage::DBI class implementing MySQL specifics"
---

<p>DBIx::Class::Storage::DBI::mysql – Storage::DBI class implementing MySQL specifics</p> <h2>SYNOPSIS</h2>
<p>Storage::DBI autodetects the underlying MySQL database, and re-blesses the $storage object into this class.</p><pre><code>  my $schema = MyApp::Schema-&gt;connect( $dsn, $user, $pass, { on_connect_call =&gt; 'set_strict_mode' } );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements MySQL specific bits of DBIx::Class::Storage::DBI, like AutoIncrement column support and savepoints. Also it augments the SQL maker to support the MySQL-specific &quot;STRAIGHT_JOIN&quot; join type, which you can use by specifying &quot;join_type =&gt; 'straight'&quot; in the relationship attributes</p>
<p>It also provides a one-stop on-connect macro &quot;set_strict_mode&quot; which sets session variables such that MySQL behaves more predictably as far as the SQL standard is concerned.</p> <h2>STORAGE OPTIONS</h2> <h3>set_strict_mode</h3>
<p>Enables session-wide strict options upon connecting. Equivalent to:</p>

<pre>  -&gt;connect ( ... , {
    on_connect_do =&gt; [
      q|SET SQL_MODE = CONCAT('ANSI,TRADITIONAL,ONLY_FULL_GROUP_BY,', @@sql_mode)|,
      q|SET SQL_AUTO_IS_NULL = 0|,
    ]
  });
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
