---
title: "mysql_stmt_result_metadata(3)"
name: "mysql_stmt_result_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_result_metadata/"
description: "mysql_stmt_result_metadata – If a statement passed to mysql_stmt_prepare(3) is one that produces a result set, mysql_stmt_result_metadata() returns the result set that can be used to process the meta..."
---

<h3>Name</h3>
<p>mysql_stmt_result_metadata - Returns result set metadata from a prepared statement.</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL_RES * mysql_stmt_result_metadata(MYSQL_STMT * stmt);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>If a statement passed to <b>mysql_stmt_prepare(3)</b> is one that produces a result set, mysql_stmt_result_metadata() returns the result set that can be used to process the meta information such as total number of fields and individual field information.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Returns a result set that can be used to process metadata information.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The result set returned by mysql_stmt_result_metadata() contains only metadata. It does not contain any row results. The rows are obtained by <b>mysql_stmt_fetch(3)</b>.</dd> 
<dt>•</dt> 
<dd>This result set pointer can be passed as an argument to any of the field-based functions that process result set metadata, such as: <b>mysql_num_fields(3)</b>, <b>mysql_fetch_field(3)</b>, <b>mysql_fetch_field_direct(3)</b>, <b>mysql_fetch_fields(3)</b>, <b>mysql_field_count(3)</b>, <b>mysql_field_seek(3)</b>, <b>mysql_field_tell(3)</b>, <b>mysql_free_result(3)</b></dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_stmt_fetch_fields(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_free_result(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_prepare(3)</b></dd>
</dl>
