---
title: "mysql_use_result(3)"
name: "mysql_use_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_use_result/"
description: "mysql_use_result – Used to initiate the retrieval of a result set from the last query executed using the mysql_real_query() function on the database connection."
---

<h3>Name</h3>
<p>mysql_use_result - returns an unbuffered result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_RES * mysql_use_result(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Used to initiate the retrieval of a result set from the last query executed using the mysql_real_query() function on the database connection. Either this or the <b>mysql_store_result(3)</b> function must be called before the results of a query can be retrieved, and one or the other must be called to prevent the next query on that database connection from failing.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>The mysql_use_result() function does not transfer the entire result set. Hence several functions like <b>mysql_num_rows(3)</b> or <b>mysql_data_seek(3)</b> cannot be used. mysql_use_result() will block the current connection until all result sets are retrieved or result set was released by <b>mysql_free_result(3)</b>.</p> <h3>Return value</h3>
<p>Returns an unbuffered result set or NULL if an error occurred.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_free_result(3)</b></dd>
</dl>
