---
title: "mysql_data_seek(3)"
name: "mysql_data_seek"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_data_seek/"
description: "mysql_data_seek – The mysql_data_seek() function seeks to an arbitrary function result pointer specified by the offset in the result set."
---

<h3>Name</h3>
<p>mysql_data_seek - seeks to an offset</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_data_seek(MYSQL_RES * result,
                     my_ulonglong offset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mysql_data_seek() function seeks to an arbitrary function result pointer specified by the offset in the result set. Returns zero on success, nonzero if an error occurred.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>result - a result set identifier returned by mysql_store_result().</dd> 
<dt>•</dt> 
<dd>offset - the field offset. Must be between zero and the total number of rows minus one (0..mysql_num_rows - 1).</dd>
</dl> <h3>Notes</h3>
<p>This function can only be used with buffered result sets obtained from the use of the <b>mysql_store_result(3)</b> function.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_num_rows(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_store_result(3)</b></dd>
</dl>
