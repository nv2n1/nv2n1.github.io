---
title: "mysql_stat(3)"
name: "mysql_stat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stat/"
description: "mysql_stat() returns a string with the current server status for uptime, threads, queries, open tables, flush tables and queries per second."
---

<h3>Name</h3>
<p>mysql_stat - Returns current server status</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_stat(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>mysql_stat() returns a string with the current server status for uptime, threads, queries, open tables, flush tables and queries per second.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected byy <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>For a complete list of other status variables, you have to use the [show-status()](SHOW STATUS]] SQL command.</p> <h3>Return value</h3>
<p>Returns a string representing current server status.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_get_server_info()</dd>
</dl>
