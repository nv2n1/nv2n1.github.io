---
title: "mysql_kill(3)"
name: "mysql_kill"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_kill/"
description: "mysql_kill – This function is used to ask the server to kill a MariaDB thread specified by the processid parameter."
---

<h3>Name</h3>
<p>mysql_kill - Kills a connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_kill(MYSQL * mysql,
               unsigned long);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function is used to ask the server to kill a MariaDB thread specified by the processid parameter. This value must be retrieved by [show-processlist()](SHOW PROCESSLIST]]. If trying to kill the own connection <b>mysql_thread_id(3)</b> should be used.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>. Returns 0 on success, otherwise nonzero.</dd> 
<dt>•</dt> 
<dd>long - process id</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To stop a running command without killing the connection use KILL QUERY.</dd> 
<dt>•</dt> 
<dd>The mysql_kill() function only kills a connection, it doesn’t free any memory - this must be done explicitly by calling <b>mysql_close(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non zero on error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_thread_id(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_close(3)</b></dd> 
<dt>•</dt> 
<dd><b>mariadb_cancel(3)</b></dd>
</dl>
