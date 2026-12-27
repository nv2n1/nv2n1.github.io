---
title: "mysql_stmt_close(3)"
name: "mysql_stmt_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_close/"
description: "mysql_stmt_close – Closes a prepared statement and deallocates the statement handle."
---

<h3>Name</h3>
<p>mysql_stmt_close - Closes a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_close(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Closes a prepared statement and deallocates the statement handle. If the current statement has pending or unread results, this function cancels them so that the next query can be executed.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero on error (when communicating with the server). The statement is deallocated, regardless of the error.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If you want to reuse the statement handle with a different SQL command, use <b>mysql_stmt_reset(3)</b>.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_init(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_reset(3)</b></dd>
</dl>
