---
title: "sqlt-dumper(1)"
name: "sqlt-dumper"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqlt-dumper/"
description: "sqlt-dumper – create a dumper script from a schema"
---

<p>sqlt-dumper – create a dumper script from a schema</p> <h2>SYNOPSIS</h2>
<pre><code>  sqlt-dumper -d Oracle [options] schema.sql &gt; dumper.pl
  ./dumper.pl &gt; data.sql
  Options:
    -h|--help         Show help and exit
    --skip=t1[,t2]    Skip tables in comma-separated list
    --skiplike=regex  Skip tables matching the regular expression
    -u|--user         Database username
    -p|--password     Database password
    --dsn             DSN for DBI</code></pre><h2>DESCRIPTION</h2>
<p>This script uses SQL::Translator to parse the SQL schema and create a Perl script that can connect to the database and dump the data as INSERT statements (a la mysqldump) or MySQL's LOAD FILE syntax. You may specify tables to &quot;skip&quot; (also using a &quot;skiplike&quot; regular expression) and the generated dumper script will not have those tables. However, these will also be options in the generated dumper, so you can wait to specify these options when you dump your database. The database username, password, and DSN can be hardcoded into the generated script, or part of the DSN can be intuited from the &quot;database&quot; argument.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>perl, SQL::Translator, SQL::Translator::Producer::Dumper.</p>
