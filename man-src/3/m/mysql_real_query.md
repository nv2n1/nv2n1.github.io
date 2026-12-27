---
title: "mysql_real_query(3)"
name: "mysql_real_query"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_real_query/"
description: "mysql_real_query() is the binary safe function for performing a statement on the database server."
---

<h3>Name</h3>
<p>mysql_real_query - execute a statement (binary safe)</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_real_query(MYSQL * mysql,
                     const char * query,
                     unsigned long length);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>mysql_real_query() is the binary safe function for performing a statement on the database server.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>query - a string containing the statement to be performed.</dd> 
<dt>•</dt> 
<dd>length - length of the string.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Contrary to the <b>mysql_query(3)</b> function, mysql_real_query is binary safe.</dd> 
<dt>•</dt> 
<dd>To determine if mysql_real_query returns a result set use the <b>mysql_num_fields(3)</b> function.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, otherwise non zero.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_query(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_num_fields(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd>
</dl>
