---
title: "radsqlrelay(8)"
name: "radsqlrelay"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radsqlrelay/"
description: "radsqlrelay – relay SQL queries to a central database server"
---

<p>radsqlrelay – relay SQL queries to a central database server</p>
 <h2>SYNOPSIS</h2>
<pre><code>radsqlrelay [-?] [-d sql_driver] [-b database] [-f file] [-h host] [-u user] [-P port] [-p password] [-1] [-x] file_path</code></pre><h2>DESCRIPTION</h2>
<p><b>radsqlrelay</b> tails a SQL <i>logfile</i> and forwards the queries to a database server. Used to replicate accounting records to one (central) database, even if the database has extended downtime.</p>
<p>The SQL logfile is created by the <b>rlm_sql</b> module with the rlm_sql_null driver logging to disk.. The module must be configured in the <b>radiusd</b> server before you can use <b>radsqlrelay</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-?</dt> 
<dd>Print usage help information.</dd> 
<dt>-d <i>sql_driver</i></dt> 
<dd>Driver to use: mysql, pg, oracle.</dd> 
<dt>-b <i>database</i></dt> 
<dd>Name of the database to use.</dd> 
<dt>-f <i>file</i></dt> 
<dd>Read password from file, instead of command line.</dd> 
<dt>-h <i>host</i></dt> 
<dd>Connect to host.</dd> 
<dt>-u <i>user</i></dt> 
<dd>User for login.</dd> 
<dt>-P <i>port</i></dt> 
<dd>Port number to use for connection.</dd> 
<dt>-p <i>password</i></dt> 
<dd>Password to use when connecting to server.</dd> 
<dt>-1</dt> 
<dd>One-shot mode: push the file to database and exit.</dd> 
<dt>-x</dt> 
<dd>Turn on debugging.</dd> 
<dt>file_path</dt> 
<dd>The pathname of the SQL logfile to use.  </dd>
</dl> <h2>NOTES</h2> <h3>Oracle driver</h3>
<p>The command &quot;radsqlrelay -d oracle -b db.domain.tld sql-relay&quot; reads the database description stored in $TNS_ADMIN/tnsnames.ora:</p>
 <pre>db.domain.tld =
  (DESCRIPTION =
    (ADDRESS_LIST =
      (ADDRESS = (PROTOCOL = TCP)(HOST = db.domain.tld)(PORT = 1521))
    )
    (CONNECT_DATA =
      (SERVICE_NAME = &lt;DB SID&gt;)
    )
  )</pre> 
 <h2>AUTHOR</h2>
<p>Nicolas Baradakis &lt;nicolas.baradakis@cegetel.net&gt;</p>
