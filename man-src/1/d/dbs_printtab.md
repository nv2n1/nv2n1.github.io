---
title: "dbs_printtab(1)"
name: "dbs_printtab"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbs_printtab/"
description: "dbs_printtab – Prints SQL table data on standard output"
---

<p>dbs_printtab – Prints SQL table data on standard output</p> <h2>DESCRIPTION</h2>
<p>dbs_printtab is an utility to print SQL table data on standard output. dbs_printtab asks for a password if necessary.</p> <h2>COMMAND LINE PARAMETERS</h2>
<p>Required command line parameters are the DBI driver (&quot;Pg&quot; for Postgres or &quot;mysql&quot; for MySQL), the database name and the table name. The fourth parameter is optionally and specifies the database user and/or the host where the database resides (&quot;racke&quot;, &quot;racke@linuxia.de&quot; or &quot;@linuxia.de&quot;).</p> <h2>COMMAND LINE OPTIONS</h2> <h3><b>-c</b>=COLUMN[,COLUMN], <b>--columns</b>=COLUMN[,COLUMN]</h3>
<p>The output is restricted to the given COLUMN arguments.</p> <h3><b>--sort</b>=KEY[,KEY]</h3>
<p>The output is sorted by the KEY arguments.</p> <h2>BUGS</h2>
<p>msql is not fully supported.</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke), racke@linuxia.de</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DBIx::Easy</b>(3)</p>
