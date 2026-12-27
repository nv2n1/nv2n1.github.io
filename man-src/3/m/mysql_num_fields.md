---
title: "mysql_num_fields(3)"
name: "mysql_num_fields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_num_fields/"
description: "mysql_num_fields – Returns number of fields in a specified result set."
---

<h3>Name</h3>
<p>mysql_num_fields - Returns number of fields in a result set</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_num_fields(MYSQL_RES * );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns number of fields in a specified result set.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>MYSQL RES * - A result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns number of fields.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_fetch_field(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_field_count(3)</b></dd>
</dl>
