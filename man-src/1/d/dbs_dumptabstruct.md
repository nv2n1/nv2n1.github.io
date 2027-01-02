---
title: "dbs_dumptabstruct(1)"
name: "dbs_dumptabstruct"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbs_dumptabstruct/"
description: "dbs_dumptabstruct – Creates file set with SQL table schemas"
---

<p>dbs_dumptabstruct – Creates file set with SQL table schemas</p> <h2>DESCRIPTION</h2>
<p>dbs_dumptabstruct is an utility to create a file set with SQL table schemas. For each table in the database dbs_dumptabstruct calls the appropriate dumper utility with the output directed to a file named <i>table</i>.sql in the current directory. dbs_dumptabstruct asks for a password if necessary.</p> <h2>COMMAND LINE PARAMETERS</h2>
<p>Required command line parameters are the DBI driver (&quot;Pg&quot; for Postgres or &quot;mysql&quot; for MySQL) and the database name. The third parameter is optionally and specifies the database user and/or the host where the database resides (&quot;racke&quot;, &quot;racke@linuxia.de&quot; or &quot;@linuxia.de&quot;).</p> <h2>COMMAND LINE OPTIONS</h2> <h3><b>-d</b>=OPTIONS, <b>-o</b>=OPTIONS, <b>--dump-options</b>=OPTIONS</h3>
<p>Pass options to the dumper utility, e.g. &quot;--compatible=mysql40&quot;.</p> <h3><b>-p</b>, <b>--pipe</b></h3>
<p>Prints the table dumps to standard output.</p> <h3><b>-t</b> TABLE[,TABLE,...], <b>--tables</b>=TABLE[,TABLE,...]</h3>
<p>Comma-separated list of tables to dump.</p> <h3><b>--exclude-matching-tables</b>=REGEXP</h3>
<p>Excludes any table matching the regular expression REGEXP from dumping.</p> <h2>BUGS</h2>
<p>Only mysql and Pg drivers are supported.</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de</p> <h2>VERSION</h2>
<p>0.17</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DBIx::Easy</b>(3)</p>
