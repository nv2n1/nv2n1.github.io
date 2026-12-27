---
title: "mysql_get_client_version(3)"
name: "mysql_get_client_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_get_client_version/"
description: "mysql_get_client_version – Returns a number representing the client library version."
---

<h3>Name</h3>
<p>mysql_get_client_version - returns client version number</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>unsigned long mysql_get_client_version(void);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a number representing the client library version. The value has the format XXYYZZ: major version * 10000 + minor version * 100 + patch version. ### Notes * To obtain a string containing the client library version use the <b>mysql_get_client_info(3)</b> function. * Note: Since MariaDB Server 10.2.6 and MariaDB Connector/C 3.0.1 the client library is bundled with server package and returns the server package version. To obtain the client version of the connector, please use the constant MARIADB_PACKAGE_VERSION_ID</p> <h3>Return value</h3>
<p>A long integer representing the client version</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_client_info(3)</b></dd>
</dl>
