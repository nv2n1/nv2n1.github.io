---
title: "mysql_stmt_row_tell(3)"
name: "mysql_stmt_row_tell"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_row_tell/"
description: "mysql_stmt_row_tell – Returns the row offset of a result cursor."
---

<h3>Name</h3>
<p>mysql_stmt_row_tell - Returns position of row cursor</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_ROW_OFFSET mysql_stmt_row_tell(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the row offset of a result cursor. The returned offset value can be used to reposition the result cursor by calling <b>mysql_stmt_row_seek(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns the current position of the row cursor.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>This function can be used for buffered result sets only, which can be obtained by executing the <b>mysql_stmt_store_result(3)</b> function.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_row_seek(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_store_result(3)</b></dd>
</dl>
