---
title: "mysql_get_socket(3)"
name: "mysql_get_socket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_socket/"
description: "mysql_get_socket – Returns the descriptor of the socket used for the current connection."
---

<h3>Name</h3>
<p>mysql_get_socket - Returns the descriptor of the socket used for the current connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_socket mysql_get_socket(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the descriptor of the socket used for the current connection.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>A socket handle or INVALID_SOCKET (-1) if the socket descriptor could not be determined, e.g. if the connection doesn’t use a socket connection.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b></dd>
</dl>
