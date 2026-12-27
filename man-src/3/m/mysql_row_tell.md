---
title: "mysql_row_tell(3)"
name: "mysql_row_tell"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_row_tell/"
description: "mysql_row_tell – Returns the row offset of a result cursor."
---

<h3>Name</h3>
<p>mysql_row_tell - Returns row offset of a result cursor</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_ROW_OFFSET mysql_row_tell(MYSQL_RES * res);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the row offset of a result cursor. The returned offset value can be used to reposition the result cursor by calling <b>mysql_row_seek(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>res - a result set identifier returned by <b>mysql_store_result(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>This function will not work if the result set was obtained by <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_row_seek(3)</b></dd>
</dl>
