---
title: "mysql_field_tell(3)"
name: "mysql_field_tell"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_field_tell/"
description: "mysql_field_tell – Return the offset of the field cursor used for the last mysql_fetch_field(3) call."
---

<h3>Name</h3>
<p>mysql_field_tell - Returns offset of the field cursor</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD_OFFSET mysql_field_tell(MYSQL_RES * result);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Return the offset of the field cursor used for the last <b>mysql_fetch_field(3)</b> call. This value can be used as a parameter for the function <b>mysql_field_seek(3)</b>.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns the current offset of the field cursor</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_field_seek(3)</b></dd>
</dl>
