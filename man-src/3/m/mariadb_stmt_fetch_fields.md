---
title: "mariadb_stmt_fetch_fields(3)"
name: "mariadb_stmt_fetch_fields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_stmt_fetch_fields/"
description: "mariadb_stmt_fetch_fields – Returns an array of fields."
---

<h3>Name</h3>
<p>mariadb_stmt_fetch_fields - Returns an array of fields containing the column definitions ## Synopsis</p>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD *mariadb_stmt_fetch_fields(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns an array of fields. Each field contains the definition for a column of the result set. If the statement doesn’t have a result set a NULL pointer will be returned.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - A statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>The number of fields can be obtained by <b>mysql_stmt_field_count(3)</b></p> <h3>History</h3>
<p>This function was added in MariaDB Connector/C 3.1.0</p> <h3>See Also</h3>
<p>*<b>mysql_stmt_field_count(3)</b></p>
