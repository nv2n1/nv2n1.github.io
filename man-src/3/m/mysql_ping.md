---
title: "mysql_ping(3)"
name: "mysql_ping"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_ping/"
description: "mysql_ping – Checks whether the connection to the server is working."
---

<h3>Name</h3>
<p>mysql_ping - checks if the connection between client and server is working</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_ping(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Checks whether the connection to the server is working. If it has gone down, and global option reconnect is enabled an automatic reconnection is attempted.</p>
<p>This function can be used by clients that remain idle for a long while, to check whether the server has closed the connection and reconnect if necessary.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>. ### Notes</dd> 
<dt>•</dt> 
<dd>If a reconnect occurred the thread_id will change. Also resources bundled to the connection (prepared statements, locks, temporary tables, ...) will be released.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero if an error occurred.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_optionsv(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_kill(3)</b></dd>
</dl>
