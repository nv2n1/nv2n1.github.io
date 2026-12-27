---
title: "mysql_read_query_result(3)"
name: "mysql_read_query_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_read_query_result/"
description: "mysql_read_query_result – Waits for a server result set or response package from a previously executed mysql_send_query(3)."
---

<h3>Name</h3>
<p>mysql_read_query_result - waits for a server result or response package</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_read_query_result(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Waits for a server result set or response package from a previously executed <b>mysql_send_query(3)</b>.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Zero on success, non zero on error.</p> <h3>Example</h3>
<p>For an example how to use ’mysql_send_query()` in an event driven model, please check Jan Kneschke’s Blog entry <a href="https://jan.kneschke.de/projects/mysql/async-mysql-queries-with-c-api/">“Async MySQL Queries with C-API”</a>.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_query(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_send_query(3)</b></dd>
</dl>
