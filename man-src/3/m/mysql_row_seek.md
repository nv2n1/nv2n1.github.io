---
title: "mysql_row_seek(3)"
name: "mysql_row_seek"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_row_seek/"
description: "mysql_row_seek – Positions the row cursor to an arbitrary row in a result set which was obtained by mysql_store_result(3)."
---

<h3>Name</h3>
<p>mysql_row_seek - Positions the row cursor to an arbitrary row</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_ROW_OFFSET mysql_row_seek(MYSQL_RES * result,
                                MYSQL_ROW_OFFSET offset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Positions the row cursor to an arbitrary row in a result set which was obtained by <b>mysql_store_result(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b>.</dd> 
<dt>•</dt> 
<dd>offset - row offset. This value can be obtained either by mysql_row_seek() or <b>mysql_row_tell(3)</b></dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>This function will not work if the result set was obtained by <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns the previous row offset.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_row_tell(3)</b></dd>
</dl>
