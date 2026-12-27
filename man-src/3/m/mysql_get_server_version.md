---
title: "mysql_get_server_version(3)"
name: "mysql_get_server_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_server_version/"
description: "mysql_get_server_version – Returns an integer representing the version of connected server."
---

<h3>Name</h3>
<p>mysql_get_server_version - returns numeric server version</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long mysql_get_server_version(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns an integer representing the version of connected server.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>The form of the version number is VERSION_MAJOR * 10000 + VERSION_MINOR * 100 + VERSION_PATCH.</p> <h3>Return value</h3>
<p>The version number of the connected server</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_server_info(3)</b></dd>
</dl>
