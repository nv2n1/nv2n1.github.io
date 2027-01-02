---
title: "SQL::Translator::Producer::DB2(3)"
name: "sql-translator-producer-db2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-db2/"
description: "SQL::Translator::Producer::DB2 – DB2 SQL producer"
---

<p>SQL::Translator::Producer::DB2 – DB2 SQL producer</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'DB2' );
  print $translator-&gt;translate( $file );</code></pre><h2>DESCRIPTION</h2>
<p>Creates an SQL DDL suitable for DB2.</p>
