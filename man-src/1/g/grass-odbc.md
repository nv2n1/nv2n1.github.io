---
title: "grass-odbc(1)"
name: "grass-odbc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass-odbc/"
description: "grass-odbc"
---

<h2>ODBC DATABASE DRIVER</h2>
<p>Communication between GRASS and ODBC database for attribute management:</p>
<table> <tr> <td>GRASS module &lt;-&gt; </td> <td> </td> <td>&lt;--&gt;</td> <td> </td> <td>ODBC Interface</td> <td> </td> <td>&lt;--&gt;</td> <td> </td> <td>RDBMS</td> </tr> <tr> <td><i></i><b>GRASS</b></td> <td> </td> <td><i></i><b>DBMI driver</b></td> <td> </td> <td><i></i><b>unixODBC</b></td> <td> </td> <td><i></i><b>ODBC driver</b></td> <td> </td> <td><i></i><b>PostgreSQL</b></td> </tr> <tr> <td><i></i><b>Oracle</b></td> </tr> <tr> <td><i></i><b>...</b></td> </tr>
</table> <h2>Supported SQL commands</h2>
<p>All SQL commands supported by ODBC.</p> <h2>Operators available in conditions</h2>
<p>All SQL operators supported by ODBC.</p> <h2>EXAMPLE</h2>
<p>In this example we copy the dbf file of a SHAPE map into ODBC, then connect GRASS to the ODBC DBMS. Usually the table will be already present in the DBMS.</p> <h3>Defining the ODBC connection</h3> <h3>MS-Windows</h3>
<p>On MS-Windows, in order to be able to connect, the ODBC connection needs to be configured using dedicated tools (tool called &quot;ODBC Data Source Administrator&quot;) and give a name to that connection. This name is then used as database name when accessing from a client via ODBC.</p> <h3>Linux</h3>
<p>Configure ODBC driver for selected database (manually or with ’ODBCConfig’). ODBC drivers are defined in /etc/odbcinst.ini. Here an example:</p>

<pre> [PostgreSQL]
 Description     = ODBC for PostgreSQL
 Driver          = /usr/lib/libodbcpsql.so
 Setup           = /usr/lib/libodbcpsqlS.so
 FileUsage       = 1
</pre>
<p>Create DSN (data source name). The DSN is used as database name in db.* modules. Then DSN must be defined in $HOME/.odbc.ini (for this user only) or in /etc/odbc.ini for (for all users) [watch out for the database name which appears twice and also for the PostgreSQL protocol version]. Omit blanks at the beginning of lines:</p>

<pre> [grass6test]
 Description             = PostgreSQL
 Driver                  = PostgreSQL
 Trace                   = No
 TraceFile               =
 Database                = grass6test
 Servername              = localhost
 UserName                = neteler
 Password                =
 Port                    = 5432
 Protocol                = 8.0
 ReadOnly                = No
 RowVersioning           = No
 ShowSystemTables        = No
 ShowOidColumn           = No
 FakeOidIndex            = No
 ConnSettings            =
</pre><p>Configuration of an DSN without GUI is described on https://www.unixodbc.org/odbcinst.html, but odbc.ini and .odbc.ini may be created by the ’ODBCConfig’ tool. You can easily view your DSN structure by ’DataManager’. Configuration with GUI is described on https://www.unixodbc.org/doc/UserManual/</p><p>To find out about your PostgreSQL protocol, run: <br/>
</p>
<pre>psql -V
</pre> <h3>Using the ODBC driver</h3>
<p>Now create a new database if not yet existing:</p>

<pre>db.createdb driver=odbc database=grass6test
</pre>
<p>To store a table ’mytable.dbf’ (here: in current directory) into PostgreSQL through ODBC, run:</p>

<pre>db.connect driver=odbc database=grass6test
db.copy from_driver=dbf from_database=./ from_table=mytable \
        to_driver=odbc to_database=grass6test to_table=mytable
</pre>
<p>Next link the map to the attribute table (now the ODBC table is used, not the dbf file):</p>

<pre>v.db.connect map=mytable.shp table=mytable key=ID \
             database=grass6test driver=odbc
v.db.connect -p
</pre>
<p>Finally a test: Here we should see the table columns (if the ODBC connection works): <br/>
</p>
<pre>db.tables -p
db.columns table=mytable
</pre>
<p>Now the table name ’mytable’ should appear. <br/> Doesn’t work? Check with ’isql &lt;databasename&gt;’ if the ODBC-PostgreSQL connection is really established.</p>
<p>Note that you can also connect mySQL, Oracle etc. through ODBC to GRASS.</p>
<p>You can also check the vector map itself concerning a current link to a table:</p>

<pre>v.db.connect -p mytable.shp
</pre>
<p>which should print the database connection through ODBC to the defined RDBMS.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.connect,</i> <i>v.db.connect,</i> <i>unixODBC web site,</i> <i>SQL support in GRASS</i> <i></i></p> <h2>SOURCE CODE</h2>
<p>Available at: ODBC DATABASE DRIVER source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:02 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
