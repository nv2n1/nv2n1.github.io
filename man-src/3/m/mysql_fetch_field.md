---
title: "mysql_fetch_field(3)"
name: "mysql_fetch_field"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_fetch_field/"
description: "mysql_fetch_field – Returns the definition of one column of a result set as a pointer to a MYSQL_FIELD structure."
---

<h3>Name</h3>
<p>mysql_fetch_field - Returns the definition of one column of a result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_FIELD * mysql_fetch_field(MYSQL_RES * result);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the definition of one column of a result set as a pointer to a MYSQL_FIELD structure. Call this function repeatedly to retrieve information about all columns in the result set.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The field order will be reset if you execute a new SELECT query.</dd> 
<dt>•</dt> 
<dd>In case only information for a specific field is required the field can be selected by using the <b>mysql_field_seek(3)</b> function or obtained by <b>mysql_fetch_field_direct(3)</b> function.</dd>
</dl> <h3>Return value</h3>
<p>a pointer of a MYSQL_FIELD structure, or NULL if there are no more fields.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_field_seek(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_field_tell(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_fetch_field_direct(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd>
</dl>
