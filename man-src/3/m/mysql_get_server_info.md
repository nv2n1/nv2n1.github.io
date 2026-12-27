---
title: "mysql_get_server_info(3)"
name: "mysql_get_server_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_server_info/"
description: "mysql_get_server_info – Returns the server version or NULL on failure."
---

<h3>Name</h3>
<p>mysql_get_server_info - Returns server version as string</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_get_server_info(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the server version or NULL on failure.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>To obtain the numeric server version please use <b>mysql_get_server_version(3)</b>.</p> <h3>Return value</h3>
<p>Returns the server version as zero terminated string or NULLon failure.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_server_info(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_get_client_info(3)</b></dd>
</dl>
