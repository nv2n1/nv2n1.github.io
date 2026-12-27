---
title: "mysql_send_query(3)"
name: "mysql_send_query"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_send_query/"
description: "mysql_send_query – Sends a statement to the server, without waiting for the Server OK packet and/or resultset."
---

<h3>Name</h3>
<p>mysql_send_query - sends a SQL statement without waiting for server response</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_send_query(MYSQL * mysql,
                     const char *query,
                     unsigned long length);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Sends a statement to the server, without waiting for the Server OK packet and/or resultset.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>query - SQL statement</dd> 
<dt>•</dt> 
<dd>length - length of the SQL statement</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The OK and result set package need to be retrieved by <b>mysql_read_query_result(3)</b> function</dd> 
<dt>•</dt> 
<dd>mysql_send_query() can be used for semi asynchronous operation. While the function itself is blocking, an event driven application can do other tasks until result set is available.</dd>
</dl> <h3>Example</h3>
<p>For an example how to use ’mysql_send_query()` in an event driven model, please check Jan Kneschke’s article <a href="https://jan.kneschke.de/projects/mysql/async-mysql-queries-with-c-api/">“Async MySQL Queries with C-API”</a>.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_real_query</dd> 
<dt>•</dt> 
<dd>mysql_read_query_result</dd>
</dl>
