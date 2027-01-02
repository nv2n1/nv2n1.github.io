---
title: "SQL::Translator::Producer::Dumper(3)"
name: "sql-translator-producer-dumper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-dumper/"
description: "SQL::Translator::Producer::Dumper – SQL Dumper producer for SQL::Translator"
---

<p>SQL::Translator::Producer::Dumper – SQL Dumper producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Producer::Dumper;
  Options:
    db_user         Database username
    db_password     Database password
    dsn             DSN for DBI
    mysql_loadfile  Create MySQL's LOAD FILE syntax instead of INSERTs
    skip=t1[,t2]    Skip tables in comma-separated list
    skiplike=regex  Skip tables in comma-separated list</code></pre><h2>DESCRIPTION</h2>
<p>This producer creates a Perl script that can connect to a database and dump the data as INSERT statements (a la mysqldump) or as a file suitable for MySQL's LOAD DATA command. If you enable &quot;add-truncate&quot; or specify tables to &quot;skip&quot; (also using the &quot;skiplike&quot; regular expression) then the generated dumper script will leave out those tables. However, these will also be options in the generated dumper, so you can wait to specify these options when you dump your database. The database username, password, and DSN can be hardcoded into the generated script, or part of the DSN can be intuited from the &quot;database&quot; argument.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
