---
title: "grass-mysql(1)"
name: "grass-mysql"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-mysql/"
description: "grass-mysql"
---

<h2>MySQL DATABASE DRIVER</h2>
<p>MySQL database driver enables GRASS to store vector attributes in MySQL server.</p>
<p>Because vector attribute tables are created automatically when a new vector is written and the name of the table is the same as the name of the vector it is good practice to create a new database for each GRASS mapset.</p> <h2>Creating a MySQL database</h2>
<p>A new database is created within MySQL: <br/>
</p>
<pre>mysql&gt; CREATE DATABASE mydb;
</pre>
<p>See the MySQL manual for details.</p> <h2>Driver and database name</h2>
<p>GRASS modules require 2 parameters to connect to a database. Those parameters are ’driver’ and ’database’. For MySQL driver the parameter ’driver’ should be set to value ’mysql’. The parameter ’database’ can be given in two formats:</p> <ul> <li>Database name - in case of connection from localhost</li> <li>String of comma separated list of key=value options. Supported options are:</li>
</ul> <ul> <li>dbname - database name</li> <li>host - host name or IP address</li> <li>port - server port number</li>
</ul> <p>Examples of connection parameters: <br/>
</p>
<pre>db.connect driver=mysql database=mytest
db.connect driver=mysql database=’dbname=mytest,host=test.grass.org’
</pre> <h2>Data types</h2>
<p>GRASS supports almost all MySQL data types with following limitations:</p> <ul> <li>Binary columns (BINARY, VARBINARY, TINYBLOB, MEDIUMBLOB, BLOB, LONGBLOB) are not not supported. If a table with binary column(s) is used in GRASS a warning is printed and only the supported columns are returned in query results.</li> <li>Columns of type SET and ENUM are represented as string (VARCHAR).</li> <li>Very large integers in columns of type BIGINT can be lost or corrupted because GRASS does not support 64 bin integeres on most platforms.</li> <li>GRASS does not currently distinguish types TIMESTAMP and DATETIME. Both types are in GRASS interpreted as TIMESTAMP.</li>
</ul> <h2>Indexes</h2>
<p>GRASS modules automatically create index on key column of vector attributes table. The index on key column is important for performance of modules which update the attribute table, for example v.to.db, v.distance and v.what.rast.</p> <h2>Privileges</h2>
<p>Because MySQL does not support groups of users and because only MySQL ’root’ can grant privileges to other users GRASS cannot automatically grant select privileges on created tables to group of users.</p>
<p>If you want to give privilege to read data from your mapset to other users you have to ask your MySQL server administrator to grant select privilege to them on the MySQL database used for that mapset. For example, to allow everybody to read data in from your database ’mydb’: <br/>
</p>
<pre>shell&gt; mysql --user=root mysql
mysql&gt; GRANT SELECT ON mydb.* TO ’’@’%’;
</pre> <h2>Schemas</h2>
<p>Because MySQL does not support database schemas the parameter ’schema’ of module db.connect should never be set to any value. If you set that parameter for MySQL driver GRASS will try to write tables to the specified schema which will result in errors.</p> <h2>Groups</h2>
<p>MySQL does not support user groups. Any settings specified by ’group’ parameter of module db.connect are ignored by GRASS for MySQL driver.</p> <h2>Troubleshooting: SQL syntax error</h2>
<p>Attempting to use a reserved SQL word as column or table name will result in a &quot;SQL syntax&quot; error. The list of reserved words for MySQL can be found in the MySQL manual.</p> <h2>AUTHOR</h2>
<p>Radim Blazek</p>
<p>Credits: Development of the driver was sponsored by Faunalia (Italy) as part of a project for ATAC.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>SQL support in GRASS</i> <i></i></p> <h2>SOURCE CODE</h2>
<p>Available at: MySQL DATABASE DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:02 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
