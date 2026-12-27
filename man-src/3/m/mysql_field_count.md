---
title: "mysql_field_count(3)"
name: "mysql_field_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_field_count/"
description: "mysql_field_count – Returns the number of columns for the most recent statement on the connection represented by the link parameter as an unsigned integer."
---

<h3>Name</h3>
<p>mysql_field_count - returns the number of columns for the most recent statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_field_count(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of columns for the most recent statement on the connection represented by the link parameter as an unsigned integer. This function can be useful when using the <b>mysql_store_result(3)</b> function to determine if the query should have produced a non-empty result set or not without knowing the nature of the query.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<p>The mysql_field_count() function should be used to determine if there is a result set available.</p> <h3>Return value:</h3>
<p>The number of columns for the most recent statement. The value is zero, if the statement didn’t produce a result set.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd>
</dl>
