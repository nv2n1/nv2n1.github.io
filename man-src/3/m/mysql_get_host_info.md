---
title: "mysql_get_host_info(3)"
name: "mysql_get_host_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_host_info/"
description: "mysql_get_host_info – Describes the type of connection in use for the connection, including the server host name."
---

<h3>Name</h3>
<p>mysql_get_host_info - Returns host information</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_get_host_info(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Describes the type of connection in use for the connection, including the server host name. Returns a string, or NULL if the connection is not valid.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns a string, describing host information or NULL if the connection is not valid.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_server_version(3)</b></dd>
</dl>
