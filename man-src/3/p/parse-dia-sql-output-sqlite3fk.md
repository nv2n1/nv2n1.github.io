---
title: "Parse::Dia::SQL::Output::SQLite3fk(3)"
name: "parse-dia-sql-output-sqlite3fk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-sqlite3fk/"
description: "Parse::Dia::SQL::Output::SQLite3fk – Create SQL for SQLite version 3, with foreign key support"
---

<p>Parse::Dia::SQL::Output::SQLite3fk – Create SQL for SQLite version 3, with foreign key support</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(file =&gt; 'foo.dia', db =&gt; 'sqlite3fk');
    print $dia-&gt;get_sql();</code></pre><h2>DESCRIPTION</h2>
<p>This sub-class creates SQL for the SQLite database version 3.</p> <h3>new</h3>
<p>The constructor.</p>
<p>Object names in SQLite have no inherent limit. 60 has been arbitrarily chosen.</p> <h3>_get_create_table_sql</h3>
<p>Generate create table statement for a single table using SQLite syntax:</p>
<p>Includes class comments before the table definition.</p>
<p>Includes autoupdate triggers based on the class comment.</p>
<p>Includes foreign key support of the form</p>

<pre>  foreign key(thisColumn)  references thatTable(thatColumn) {action}
</pre>
<p>Where {action} is the optional contraint condition, such as 'on delete cascade' exactly as entered in the diagram.</p>
<p><i>autoupdate triggers</i></p>
<p>If the class comment includes a line like:</p>
<p>&lt;autoupdate:<i>foo</i>/&gt;</p>
<p>Then an 'after update' trigger is generated for this table which executes the statement <i>foo</i> for the updated row.</p>
<p>Examples of use include tracking record modification dates (&quot;&lt;autoupdate:dtModified=datetime('now')/&quot;&gt;) or deriving a value from another field (&quot;&lt;autoupdate:sSoundex=soundex(sName)/&quot;&gt;)</p> <h3>_create_pk_string</h3>
<p>Override default function to include foreign key clauses</p> <h3>get_schema_drop</h3>
<p>Generate drop table statements for all tables using SQLite syntax:</p>

<pre>  drop table {foo} if exists
</pre> <h3>get_view_drop</h3>
<p>Generate drop view statements for all tables using SQLite syntax:</p>

<pre>  drop view {foo} if exists
</pre> <h3>_get_fk_drop</h3>
<p>Foreign key enforcement is embedded in the table definitions for SQLite, so no output is required here.</p> <h3>_get_drop_index_sql</h3>
<p>drop index statement using SQLite syntax:</p>

<pre>  drop index {foo} if exists
</pre> <h3>get_permissions_create</h3>
<p>SQLite doesn't support permissions, so suppress this output.</p> <h3>get_permissions_drop</h3>
<p>SQLite doesn't support permissions, so suppress this output.</p> <h3>_get_create_association_sql</h3>
<p>Foreign key enforcement is embedded in the table definitions for SQLite, so no output is required here.</p> <h2>TODO</h2>
<p>Things that might get added in future versions:</p>
<p><i>Views</i></p>
<p>Views haven't been tested. They might already work, but who knows...</p>
<p><i>Other stuff</i></p>
<p>Bugs etc</p>
