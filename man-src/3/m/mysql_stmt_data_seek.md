---
title: "mysql_stmt_data_seek(3)"
name: "mysql_stmt_data_seek"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_data_seek/"
description: "mysql_stmt_data_seek – Seeks to an arbitrary row in statement result set obtained by a previous call to mysql_stmt_store_result(3)."
---

<h3>Name</h3>
<p>mysql_stmt_data_seek - Seeks to an arbitrary row in statement result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_stmt_data_seek(MYSQL_STMT * stmt,
                          my_ulonglong offset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Seeks to an arbitrary row in statement result set obtained by a previous call to <b>mysql_stmt_store_result(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>offset - row offset. This value must between 0 and number of rows - 1.</dd>
</dl> <h3>Return value</h3>
<p>Returns void</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The number of rows can be obtained with the function <b>mysql_stmt_num_rows(3)</b>.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_row_tell(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_num_rows(3)</b></dd>
</dl>
