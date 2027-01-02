---
title: "dbs_empty(1)"
name: "dbs_empty"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbs_empty/"
description: "dbs_empty – Empty SQL Databases"
---

<p>dbs_empty – Empty SQL Databases</p> <h2>DESCRIPTION</h2>
<p>dbs_empty is an utility that <b>completely erases</b> any data from a given SQL database.</p> <h2>COMMAND LINE PARAMETERS</h2>
<p>Required command line parameters are the DBI driver (&quot;Pg&quot; for Postgres or &quot;mysql&quot; for MySQL) and the database name. The third parameter is optionally and specifies the database user and/or the host where the database resides (&quot;racke&quot;, &quot;racke@linuxia.de&quot; or &quot;@linuxia.de&quot;).</p> <h2>COMMAND LINE OPTIONS</h2> <h3><b>--exclude-matching-tables</b>=REGEXP</h3>
<p>Excludes any table matching the regular expression REGEXP from dumping.</p> <h3><b>-t, --tables</b></h3>
<p>Remove tables from database too.</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DBIx::Easy</b>(3)</p>
