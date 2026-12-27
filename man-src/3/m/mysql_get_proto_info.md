---
title: "mysql_get_proto_info(3)"
name: "mysql_get_proto_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_proto_info/"
description: "mysql_get_proto_info – Returns the protocol version number for the specified connection"
---

<h3>Name</h3>
<p>mysql_get_proto_info - Returns protocol version number</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_get_proto_info(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the protocol version number for the specified connection</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>MariaDB Connector/C doesn’t support protocol version 9 and prior.</p> <h3>Return value</h3>
<p>The protocol version number in use</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_host_info(3)</b></dd>
</dl>
