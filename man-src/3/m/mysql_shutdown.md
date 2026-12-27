---
title: "mysql_shutdown(3)"
name: "mysql_shutdown"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_shutdown/"
description: "mysql_shutdown – This function is deprecated."
---

<h3>Name</h3>
<p>mysql_shutdown - Sends shutdown message to server</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_shutdown(MYSQL * mysql,
                   <b>enum</b> mysql_enum_shutdown_level);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function is deprecated. Instead please use SQL SHUTDOWN command.</p>
<p>Sends a shutdown message to the server.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>mysql_enum_shutdown_level - currently only one shutdown level, SHUTDOWN_DEFAULT is supported.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To shutdown the database server, the user for the current connection must have SHUTDOWN privileges.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non-zero on failure.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_kill(3)</b></dd>
</dl>
