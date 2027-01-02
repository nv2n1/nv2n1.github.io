---
title: "mysql-schema-diff(1)"
name: "mysql-schema-diff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysql-schema-diff/"
description: "mysql-schema-diff – compare MySQL database schemas"
---

<p>mysql-schema-diff – compare MySQL database schemas</p> <h2>SYNOPSIS</h2>
<pre><code>    mysql-schema-diff [B&lt;options&gt;] B&lt;database1&gt; B&lt;database2&gt;
    mysql-schema-diff --help</code></pre><h2>DESCRIPTION</h2>
<p><i>mysql-schema-diff</i> is a Perl script front-end to the CPAN &lt;http://www.perl.com/CPAN&gt; module MySQL::Diff &lt;http://search.cpan.org/search?module=MySQL::Diff&gt; which compares the data structures (i.e. schema / table definitions) of two MySQL &lt;http://www.mysql.com/&gt; databases, and returns the differences as a sequence of MySQL commands suitable for piping into <i>mysql</i> which will transform the structure of the first database to be identical to that of the second (<i>c.f.</i> <i>diff</i> and <i>patch</i>).</p>
<p>Database structures can be compared whether they are files containing table definitions or existing databases, local or remote.</p>
<p><b>N.B.</b> The program makes <i>no</i> attempt to compare any of the data which may be stored in the databases. It is purely for comparing the table definitions. I have no plans to implement data comparison; it is a complex problem and I have no need of such functionality anyway. However there is another program coldiff &lt;http://rossbeyer.net/software/mysql_coldiff/&gt; which does this, and is based on an older program called <i>datadiff</i> which seems to have vanished off the 'net.</p>
<p>For PostgreSQL there are similar tools such as pgdiff &lt;http://pgdiff.sourceforge.net/&gt; and apgdiff &lt;http://apgdiff.startnet.biz/&gt;.</p> <h2>EXAMPLES</h2>
<pre>  # compare table definitions in two files
  mysql-schema-diff db1.mysql db2.mysql
  # compare table definitions in a file 'db1.mysql' with a database 'db2'
  mysql-schema-diff db1.mysql db2
  # interactively upgrade schema of database 'db1' to be like the
  # schema described in the file 'db2.mysql'
  mysql-schema-diff -A db1 db2.mysql
  # compare table definitions in two databases on a remote machine
  mysql-schema-diff --host=remote.host.com --user=myaccount db1 db2
  # compare table definitions in a local database 'foo' with a
  # database 'bar' on a remote machine, when a file foo already
  # exists in the current directory
  mysql-schema-diff --host2=remote.host.com --password=secret db:foo bar
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-?, --help&quot;</dt> 
<dd>show usage</dd> 
<dt>&quot;-A, --apply&quot;</dt> 
<dd>interactively patch database1 to match database2</dd> 
<dt>&quot;-B, --batch-apply&quot;</dt> 
<dd>non-interactively patch database1 to match database2</dd> 
<dt>&quot;-d, --debug[=N]&quot;</dt> 
<dd>enable debugging [level N, default 1]</dd> 
<dt>&quot;-l, --list-tables&quot;</dt> 
<dd>output the list off all used tables</dd> 
<dt>&quot;-o, --only-both&quot;</dt> 
<dd>only output changes for tables in both databases</dd> 
<dt>&quot;-k, --keep-old-tables&quot;</dt> 
<dd>don't output DROP TABLE commands</dd> 
<dt>&quot;-c, --keep-old-columns&quot;</dt> 
<dd>don't output DROP COLUMN commands</dd> 
<dt>&quot;-n, --no-old-defs&quot;</dt> 
<dd>suppress comments describing old definitions</dd> 
<dt>&quot;-t, --table-re=REGEXP&quot;</dt> 
<dd>restrict comparisons to tables matching REGEXP</dd> 
<dt>&quot;-i, --tolerant&quot;</dt> 
<dd>ignore DEFAULT, AUTO_INCREMENT, COLLATE, and formatting changes</dd> 
<dt>&quot;-S, --single-transaction&quot;</dt> 
<dd>perform DB dump in transaction For more info see: http://dev.mysql.com/doc/refman/en/mysqldump.html#option_mysqldump_single-transaction</dd> 
<dt>&quot;-h, --host=[hostname]&quot;</dt> 
<dd>connect to host</dd> 
<dt>&quot;-P, --port=[port]&quot;</dt> 
<dd>use this port for connection</dd> 
<dt>&quot;-u, --user=[user]&quot;</dt> 
<dd>user for login if not current user</dd> 
<dt>&quot;-p, --password[=password]&quot;</dt> 
<dd>password to use when connecting to server</dd> 
<dt>&quot;-s, --socket=...&quot;</dt> 
<dd>socket to use when connecting to server</dd>
</dl> <h3>For &lt;databaseN&gt; only, where N == 1 or 2</h3>
<dl> 
<dt>&quot;--hostN=[hostN]&quot;</dt> 
<dd>connect to host</dd> 
<dt>&quot;--portN=[portN]&quot;</dt> 
<dd>use this port for connection</dd> 
<dt>&quot;--userN=[userN]&quot;</dt> 
<dd>user for login if not current user</dd> 
<dt>&quot;--passwordN[=passwordN]&quot;</dt> 
<dd>password to use when connecting to server</dd> 
<dt>&quot;--socketN=[socketN]&quot;</dt> 
<dd>socket to use when connecting to server</dd>
</dl> <h2>INTERNALS</h2>
<p>For both of the database structures being compared, the following happens:</p>
<ul> <li>If the argument is a valid filename, the file is used to create a temporary database which &quot;mysqldump -d&quot; is run on to obtain the table definitions in canonicalised form. The temporary database is then dropped. (The temporary database is named &quot;test_mysqldiff_temp_something&quot; because default MySQL permissions allow anyone to create databases beginning with the prefix &quot;test_&quot;.)</li> <li>If the argument is a database, &quot;mysqldump -d&quot; is run directly on it.</li> <li>Where authentication is required, the hostname, username, and password given by the corresponding options are used (type &quot;mysql-schema-diff --help&quot; for more information).</li> <li>Each set of table definitions is now parsed into tables, and fields and index keys within those tables; these are compared, and the differences outputted in the form of MySQL statements.</li>
</ul> <h2>BUGS, DEVELOPMENT, CONTRIBUTING</h2>
<p>See &lt;http://adamspiers.org/computing/mysqldiff/&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2000-2016 Adam Spiers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MySQL::Diff, MySQL::Diff::Database, MySQL::Diff::Table, MySQL::Diff::Utils, mysql, mysqldump, mysqlshow</p> <h2>AUTHOR</h2>
<p>Adam Spiers &lt;mysqldiff@adamspiers.org&gt;</p>
