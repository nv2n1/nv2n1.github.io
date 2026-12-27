---
title: "mysql_more_results(3)"
name: "mysql_more_results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_more_results/"
description: "mysql_more_results – Indicates if one or more result sets are available from a previous call to mysql_real_query(3)."
---

<h3>Name</h3>
<p>mysql_more_results - indicates if one or more results are available</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_more_results(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Indicates if one or more result sets are available from a previous call to <b>mysql_real_query(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The function <b>mysql_set_server_option(3)</b> enables or disables multi statement support.</dd> 
<dt>•</dt> 
<dd>Multiple result sets can be obtained either by calling a stored procedure or by executing concatenated statements, e.g. SELECT a FROM t1;SELECT b, c FROM t2.</dd>
</dl> <h3>Return value</h3>
<p>Returns 1 if more result sets are available, otherwise zero.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_query(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_next_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_set_server_option(3)</b></dd>
</dl>
