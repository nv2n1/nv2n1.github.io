---
title: "mysql_query(3)"
name: "mysql_query"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_query/"
description: "mysql_query – Performs a statement pointed to by the null terminate string query against the database."
---

<h3>Name</h3>
<p>mysql_query - executes a null terminated statement string</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_query(MYSQL * mysql,
                const char * query);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Performs a statement pointed to by the null terminate string query against the database. Contrary to <b>mysql_real_query(3)</b>, mysql_query() is not binary safe.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>query -a null terminated string containing the statement to be performed.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>For executing multi statements the statements within the null terminated string statements must be separated by a semicolon.</dd> 
<dt>•</dt> 
<dd>If your statement contains binary data you should use <b>mysql_real_query(3)</b> or escape your data with <b>mysql_hex_string(3)</b>.</dd> 
<dt>•</dt> 
<dd>To determine if a statement returned a result set use the function <b>mysql_field_count(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non zero on failure.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_query(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_field_count(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_hex_string(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd>
</dl>
