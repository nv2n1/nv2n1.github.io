---
title: "mysql_stmt_attr_set(3)"
name: "mysql_stmt_attr_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_attr_set/"
description: "mysql_stmt_attr_set – Used to modify the behavior of a prepared statement."
---

<h3>Name</h3>
<p>mysql_stmt_attr_set - Sets attribute of a statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_attr_set(MYSQL_STMT * stmt,
                            <b>enum</b> enum_stmt_attr_type,
                            const void * attr);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Used to modify the behavior of a prepared statement. This function may be called multiple times to set several attributes. Returns zero on success, non-zero on failure.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>enum_stmt_attr_type - the attribute that you want to set. See below.</dd> 
<dt>•</dt> 
<dd>attr - the value to assign to the attribute</dd>
</dl> <h3>Attribute types</h3>
<p>The enum_stmt_attr_type attribute can have one of the following values:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Type</td> <td>Description</td> </tr> <tr> <td>STMT_ATTR_UPDATE_MAX_LENGTH</td> <td>my_bool *</td> <td>If set to 1, <b>mysql_stmt_store_result(3)</b> will update the max_length value of MYSQL_FIELD structures.</td> </tr> <tr> <td>STMT_ATTR_CURSOR_TYPE</td> <td>unsigned long *</td> <td>cursor type when <b>mysql_stmt_execute(3)</b> is invoked. Possible values are CURSOR_TYPE_READ_ONLY or default value CURSOR_TYPE_NO_CURSOR.</td> </tr> <tr> <td>STMT_ATTR_PREFETCH_ROWS</td> <td>unsigned long *</td> <td>number of rows which will be prefetched. The default value is 1.</td> </tr> <tr> <td>STMT_ATTR_PREBIND_PARAMS</td> <td>unsigned int *</td> <td>number of parameter markers when using <b>mariadb_stmt_execute_direct(3)</b>. If the statement handle is reused it will be reset automatically to the state after mysql_stmt_init(). This option was added in Connector/C 3.0</td> </tr> <tr> <td>STMT_ATTR_ARRAY_SIZE</td> <td>unsigned int *</td> <td>number of array elements. This option was added in Connector/C 3.0 and requires MariaDB 10.2 or later</td> </tr> <tr> <td>STMT_ATTR_ROW_SIZE</td> <td>size_t *</td> <td>specifies size of a structure for row wise binding. This length must include space for all of the bound parameters and any padding of the structure or buffer to ensure that when the address of a bound parameter is incremented with the specified length, the result will point to the beginning of the same parameter in the next set of parameters. When using the sizeof operator in ANSI C, this behavior is guaranteed. If the value is zero column-wise binding will be used (default). This option was added in Connector/C 3.0 and requires MariaDB 10.2 or later</td> </tr>
</table> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>If you use the MYSQL_STMT_ATTR_CURSOR_TYPE option with MYSQL_CURSOR_TYPE_READ_ONLY, a cursor is opened for the statement when you invoke <b>mysql_stmt_execute(3)</b>. If there is already an open cursor from a previous <b>mysql_stmt_execute(3)</b> call, it closes the cursor before opening a new one. <b>mysql_stmt_reset(3)</b> also closes any open cursor before preparing the statement for re-execution.</dd> 
<dt>•</dt> 
<dd>If you open a cursor for a prepared statement it is unnecessary to call <b>mysql_stmt_store_result(3)</b>.</dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_free_result(3)</b> closes any open cursor.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_stmt_execute_direct(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_attr_get(3)</b></dd>
</dl>
