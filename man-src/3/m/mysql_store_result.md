---
title: "mysql_store_result(3)"
name: "mysql_store_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_store_result/"
description: "mysql_store_result – Returns a buffered resultset from the last executed query."
---

<h3>Name</h3>
<p>mysql_store_result - returns a buffered result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_RES * mysql_store_result(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a buffered resultset from the last executed query. ### Notes</p>
<dl> 
<dt>•</dt> 
<dd>mysql_field_count() indicates if there will be a result set available.</dd> 
<dt>•</dt> 
<dd>The memory allocated by mysql_store_result() needs to be released by calling the function <b>mysql_free_result(3)</b>.</dd>
</dl> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns a buffered result set or NULL in case an error occurred or if the query didn’t return data (e.g. when executing an INSERT, UPDATE, DELETE or REPLACE statement). ## See also * <b>mysql_free_result(3)</b> * <b>mysql_use_result(3)</b> * <b>mysql_real_query(3)</b> * <b>mysql_field_count(3)</b></p>
