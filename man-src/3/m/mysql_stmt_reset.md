---
title: "mysql_stmt_reset(3)"
name: "mysql_stmt_reset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_reset/"
description: "mysql_stmt_reset – Resets a prepared statement on client and server to state after prepare."
---

<h3>Name</h3>
<p>mysql_stmt_reset - Resets a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_reset(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Resets a prepared statement on client and server to state after prepare.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>. Returns zero on success, nonzero if an error occurred.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, 1 if an error occurred.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_stmt_reset() resets the statement on the server, unbuffered result sets and errors. Bindings and stored result sets will not be cleared. The latter one will be cleared when re-executing or closing the prepared statement.</dd> 
<dt>•</dt> 
<dd>To reprepare a prepared statement with another SQL statement use <b>mysql_stmt_prepare(3)</b>.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_close(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b></dd>
</dl>
