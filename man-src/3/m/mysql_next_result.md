---
title: "mysql_next_result(3)"
name: "mysql_next_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_next_result/"
description: "mysql_next_result – Prepares next result set from a previous call to mysql_real_query(3) which can be retrieved by mysql_store_result(3) or [mysql_use_result()](()](mysql_use_result)."
---

<h3>Name</h3>
<p>mysql_next_result - prepares next result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_next_result(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Prepares next result set from a previous call to <b>mysql_real_query(3)</b> which can be retrieved by <b>mysql_store_result(3)</b> or [mysql_use_result()](()](mysql_use_result). Returns zero on success, nonzero if an error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If a multi query contains errors the return value of <b>mysql_errno(3)</b> and <b>mysql_error(3)</b> might change and there will be no result set available.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non zero value on error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_query(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_more_results(3)</b></dd>
</dl>
