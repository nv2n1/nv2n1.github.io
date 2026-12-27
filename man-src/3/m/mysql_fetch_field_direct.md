---
title: "mysql_fetch_field_direct(3)"
name: "mysql_fetch_field_direct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_fetch_field_direct/"
description: "mysql_fetch_field_direct – Returns a pointer to a MYSQL_FIELD structure which contains field information from the specified result set."
---

<h3>Name</h3>
<p>mysql_fetch_field_direct - Returns a pointer to a MYSQL_FIELD structure</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD * mysql_fetch_field_direct(MYSQL_RES * res,
                                       unsigned int fieldnr);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a pointer to a MYSQL_FIELD structure which contains field information from the specified result set. ### Parameter * res - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>. * fieldnr - the field number. This value must be within the range from 0 to number of fields - 1 ### Notes * The total number of fields can be obtained by mysql_field_count()</p> <h3>Return value</h3>
<p>Pointer to a MYSQL_FIELD structure or NULL if an invalid field number was specified</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_fetch_field(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_field_count(3)</b></dd>
</dl>
