---
title: "Parse::Dia::SQL::Output::DB2(3)"
name: "parse-dia-sql-output-db2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-db2/"
description: "Parse::Dia::SQL::Output::DB2 – Create SQL for DB2."
---

<p>Parse::Dia::SQL::Output::DB2 – Create SQL for DB2.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(...);
    print $dia-&gt;get_sql();</code></pre><h2>DESCRIPTION</h2>
<p>This class creates SQL for the IBM DB2 database.</p> <h3>new</h3>
<p>The constructor. Arguments:</p> <h3></h3>
<p>Create primary key clause, e.g.</p>
<p>constraint pk_&lt;tablename&gt; primary key (&lt;column1&gt;,..,&lt;columnN&gt;)</p>
<p>For DB2 the PK must be 18 characters or less</p>
<p>Returns undefined if list of primary key is empty (i.e. if there are no primary keys on given table).</p> <h3></h3>
<p>For DB2 a constraint name must be 18 characters or less.</p>
<p>Returns shortened tablename.</p> <h3>_get_drop_schema_sql</h3>
<p>DB2 do not support keyword 'if exists' in 'drop table' statement</p>
<p>Subclass for outputting SQL for the DB2 database</p>
