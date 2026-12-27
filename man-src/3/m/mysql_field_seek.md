---
title: "mysql_field_seek(3)"
name: "mysql_field_seek"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_field_seek/"
description: "mysql_field_seek – Sets the field cursor to the given offset."
---

<h3>Name</h3>
<p>mysql_field_seek - sets the field cursor to given offset</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD_OFFSET mysql_field_seek(MYSQL_RES * result,
                                    MYSQL_FIELD_OFFSET offset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Sets the field cursor to the given offset. The next call to <b>mysql_fetch_field(3)</b> will retrieve the field definition of the column associated with that offset.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd> 
<dt>•</dt> 
<dd>offset - the field number. This number must be in the range from 0..number of fields - 1.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The number of fields can be obtained from <b>mysql_field_count(3)</b> .</dd> 
<dt>•</dt> 
<dd>To move the field cursor to the first field offset parameter should be zero.</dd>
</dl> <h3>Return value</h3>
<p>Returns the previous value of the field cursor</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_field_tell(3)</b></dd>
</dl>
