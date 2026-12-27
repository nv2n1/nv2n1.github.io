---
title: "mysql_num_rows(3)"
name: "mysql_num_rows"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_num_rows/"
description: "mysql_num_rows – Returns number of rows in a result set."
---

<h3>Name</h3>
<p>mysql_num_rows - Returns number of rows in a result set.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_ulonglong mysql_num_rows(MYSQL_RES * );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns number of rows in a result set.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>MYSQL_RES - a result set identifier returned by <b>mysql_store_result(3)</b> or <b>mysql_use_result(3)</b>. ### Notes The behaviour of mysql_num_rows() depends on whether buffered or unbuffered result sets are being used. For unbuffered result sets, mysql_num_rows() will not return the correct number of rows until all the rows in the result have been retrieved.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_affected_rows(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_use_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd>
</dl>
