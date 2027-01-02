---
title: "myloader(1)"
name: "myloader"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myloader/"
description: "myloader – multi-threaded MySQL loader"
---

<p>myloader – multi-threaded MySQL loader</p> <h2>SYNOPSIS</h2>
<pre><code>myloader --directory = /path/to/mydumper/backup [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>myloader</b> is a tool used for multi-threaded restoration of mydumper backups.</p> <h2>OPTIONS</h2>
<p>The <b>myloader</b> tool has several available options:</p> <dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show help text</dd>
</dl><dl> 
<dt><b>--defaults-file</b></dt> 
<dd>Use the given option file. If the file does not exist or is otherwise inaccessible, no failure occurs</dd>
</dl><dl> 
<dt><b>--host, -h</b></dt> 
<dd>Hostname of MySQL server to connect to (default localhost)</dd>
</dl><dl> 
<dt><b>--user, -u</b></dt> 
<dd>MySQL username with the correct privileges to execute the restoration</dd>
</dl><dl> 
<dt><b>--password, -p</b></dt> 
<dd>The corresponding password for the MySQL user</dd>
</dl><dl> 
<dt><b>--port, -P</b></dt> 
<dd>The port for the MySQL connection. <p><b>NOTE:</b></p> </dd>
</dl> <p>For localhost TCP connections use 127.0.0.1 for <i>--host</i>.</p><dl> 
<dt><b>--socket, -S</b></dt> 
<dd>The UNIX domain socket file to use for the connection</dd>
</dl><dl> 
<dt><b>--threads, -t</b></dt> 
<dd>The number of threads to use for restoring data, default is 4</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Show the program version and exit</dd>
</dl><dl> 
<dt><b>--compress-protocol, -C</b></dt> 
<dd>Use client protocol compression for connections to the MySQL server</dd>
</dl><dl> 
<dt><b>--directory, -d</b></dt> 
<dd>The directory of the mydumper backup to restore</dd>
</dl><dl> 
<dt><b>--database, -B</b></dt> 
<dd>An alternative database to load the dump into <p><b>NOTE:</b></p> </dd>
</dl> <p>For use with single database dumps. When using with multi-database dumps that have duplicate table names in more than one database it may cause errors. Alternatively this scenario may give unpredictable results with <i>--overwrite-tables</i>.</p><dl> 
<dt><b>--source-db, -s</b></dt> 
<dd>Database to restore, useful in combination with –database</dd>
</dl><dl> 
<dt><b>--queries-per-transaction, -q</b></dt> 
<dd>Number of INSERT queries to execute per transaction during restore, default is 1000.</dd>
</dl><dl> 
<dt><b>--overwrite-tables, -o</b></dt> 
<dd>Drop any existing tables when restoring schemas</dd>
</dl><dl> 
<dt><b>--enable-binlog, -e</b></dt> 
<dd>Log the data loading in the MySQL binary log if enabled (off by default)</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>The verbosity of messages. 0 = silent, 1 = errors, 2 = warnings, 3 = info. Default is 2.</dd>
</dl><h2>AUTHOR</h2>
<p>Andrew Hutchings</p> <h2>COPYRIGHT</h2>
<p>2011, Andrew Hutchings</p>
