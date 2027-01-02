---
title: "SQL::Translator::Parser::DBI::SQLite(3)"
name: "sql-translator-parser-dbi-sqlite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-dbi-sqlite/"
description: "SQL::Translator::Parser::DBI::SQLite – parser for DBD::SQLite"
---

<p>SQL::Translator::Parser::DBI::SQLite – parser for DBD::SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>See SQL::Translator::Parser::DBI.</code></pre><h2>DESCRIPTION</h2>
<p>Queries the &quot;sqlite_master&quot; table for schema definition. The schema is held in this table simply as CREATE statements for the database objects, so it really just builds up a string of all these and passes the result to the regular SQLite parser. Therefore there is no gain (at least in performance) to using this module over simply dumping the schema to a text file and parsing that.</p> <h2>AUTHOR</h2>
<p>Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator::Parser::SQLite.</p>
