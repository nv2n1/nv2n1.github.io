---
title: "dbs_dumptabdata(1)"
name: "dbs_dumptabdata"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbs_dumptabdata/"
description: "dbs_dumptabdata – Creates file set with SQL table data"
---

<p>dbs_dumptabdata – Creates file set with SQL table data</p> <h2>DESCRIPTION</h2>
<p>dbs_dumptabdata is an utility to create a file set with SQL table data. For each table in the database dbs_dumptabdata calls the appropriate dumper utility with the output directed to a file named <i>table</i>.sql in the current directory. dbs_dumptabdata asks for a password if necessary.</p> <h2>COMMAND LINE PARAMETERS</h2>
<p>Required command line parameters are the DBI driver (&quot;Pg&quot; for Postgres or &quot;mysql&quot; for MySQL) and the database name. The third parameter is optionally and specifies the database user and/or the host where the database resides (&quot;racke&quot;, &quot;racke@linuxia.de&quot; or &quot;@linuxia.de&quot;).</p> <h2>COMMAND LINE OPTIONS</h2> <h3><b>-t</b> TABLE[,TABLE,...], <b>--tables</b>=TABLE[,TABLE,...]</h3>
<p>Comma-separated list of tables to dump.</p> <h3><b>--exclude-matching-tables</b>=REGEXP</h3>
<p>Excludes any table matching the regular expression REGEXP from dumping.</p> <h3><b>--use-printtab</b></h3>
<p>Uses generic dump (similar to &quot;dbs_printtab&quot;) instead of the dumper utility provided by the DBMS.</p> <h2>BUGS</h2>
<p>msql is not supported.</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DBIx::Easy</b>(3)</p>
