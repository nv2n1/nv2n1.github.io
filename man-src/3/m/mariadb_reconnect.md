---
title: "mariadb_reconnect(3)"
name: "mariadb_reconnect"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_reconnect/"
description: "mariadb_reconnect() tries to reconnect to a server in case the connection died due to timeout or other errors."
---

<h3>Name</h3>
<p>mariadb_reconnect - reconnects to a server</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool  mariadb_reconnect(MYSQL * mysql)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>mariadb_reconnect() tries to reconnect to a server in case the connection died due to timeout or other errors. It uses the same credentials which were specified in <b>mysql_real_connect(3)</b>.</p> <h3>Return value</h3>
<p>The function will return 0 on success, a non zero value on error</p>
<p><b>Note</b>: The function will return an error, if the option MYSQL_OPT_RECONNECT wasn’t set before.</p> <h3>History</h3>
<p>mariadb_reconnect() was added in MariaDB Connector/C 3.0</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_optionsv(3)</b></dd>
</dl>
