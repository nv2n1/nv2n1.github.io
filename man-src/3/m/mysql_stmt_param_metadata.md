---
title: "mysql_stmt_param_metadata(3)"
name: "mysql_stmt_param_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_param_metadata/"
description: "mysql_stmt_param_metadata – This function does nothing, it’s not implemented now and reserved for future use."
---

<h3>Name</h3>
<p>mysql_stmt_param_metadata - This function does nothing!</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_RES * mysql_stmt_param_metadata(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function does nothing, it’s not implemented now and reserved for future use.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Always returns NULL.</p>
