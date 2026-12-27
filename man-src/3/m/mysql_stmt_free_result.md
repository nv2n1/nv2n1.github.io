---
title: "mysql_stmt_free_result(3)"
name: "mysql_stmt_free_result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_free_result/"
description: "mysql_stmt_free_result – Frees stored result memory of a prepared statement."
---

<h3>Name</h3>
<p>mysql_stmt_free_result - Frees stored result set memory of a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_stmt_free_result(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Frees stored result memory of a prepared statement.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns void</p> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_store_result(3)</b></dd>
</dl>
