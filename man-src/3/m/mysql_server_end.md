---
title: "mysql_server_end(3)"
name: "mysql_server_end"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_server_end/"
description: "mysql_server_end – Call when finished using the library, such as after disconnecting from the server."
---

<h3>Name</h3>
<p>mysql_server_end - Called when finished using MariaDB Connector/C</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_server_end(void)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Call when finished using the library, such as after disconnecting from the server. For a client program, only cleans up by performing memory management tasks.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_library_end() is an alias for mysql_server_end().</dd> 
<dt>•</dt> 
<dd>In MySQL Connector/C versions 3.0.1 to 3.0.4 it was not possible to call multiple times <b>mysql_server_init(3)</b> and mysql_server_end().</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_server_init(3)</b></dd>
</dl>
