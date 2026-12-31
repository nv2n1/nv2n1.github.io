---
title: "edb-sqlite(7)"
name: "edb-sqlite"
section: "7"
letter: "e"
url: "/docs/linux/man/7-edb-sqlite/"
description: "edb-sqlite – eurephia SQLite3 database driver"
---

<p><b>edb-sqlite</b> - eurephia SQLite3 database driver</p> <h2>DESCRIPTION</h2>
<p>The <b>edb-sqlite</b> database driver is used to enable SQLite3 database in <b>eurephia</b>. The SQLite3 database is file based and requires no server setup at all.</p>
<p>The database driver takes only one argument, which is a full path to the database file.b</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>eurephia-auth</b> - This is configured via the OpenVPN configuration file.</dt> 

<dd>plugin eurephia-auth.so &quot;-i edb-sqlite.so -- &lt;full path to database file&gt;&quot;</dd> 
 
<dd>Plese notice the double dashes. They are separating the arguments between the eurephia-auth module and the database driver.</dd></dl>
<dl> 
<dt><b>eurephia_init</b> - This is set via the command line</dt> 

<dd>user@server:~ $ eurephia_init --database-driver edb-sqlite.so \ --database-args &quot;&lt;full path to DB file&gt;&quot;</dd></dl>
<dl> 
<dt><b>eurephiadm</b> - This is configured in the <b>~/.eurephia/eurephiadm.cfg</b> file</dt> 

<dd>database_driver = edb-sqlite.so <br/> database_params = &lt;full path to DB file&gt;</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephia-auth/">eurephia-auth</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7), <b><a href="/docs/linux/man/7-eurephia_init/">eurephia_init</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
