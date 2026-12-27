---
title: "mariadb_connection(3)"
name: "mariadb_connection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_connection/"
description: "mariadb_connection – Checks if the client is connected to a MariaDB or MySQL database server."
---

<h3>Name</h3>
<p>mariadb_connection - checks if the client is connected to a MariaDB database server</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mariadb_connection(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Checks if the client is connected to a MariaDB or MySQL database server.</p> <h3>Parameter</h3>
<p>mysql - mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</p> <h3>Return value</h3>
<p>Returns a non zero value if connected to a MariaDB database server, otherwise zero.</p>
