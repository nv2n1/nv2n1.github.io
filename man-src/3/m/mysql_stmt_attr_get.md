---
title: "mysql_stmt_attr_get(3)"
name: "mysql_stmt_attr_get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_attr_get/"
description: "mysql_stmt_attr_get – Gets the current value of a statement attribute."
---

<h3>Name</h3>
<p>mysql_stmt_attr_get - Gets the current value of a statement attribute</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_attr_get(MYSQL_STMT * stmt,
                            <b>enum</b> enum_stmt_attr_type,
                            void * attr);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Gets the current value of a statement attribute. Returns zero on success, non zero on failure.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>enum_stmt_attr_type - attribute. See below.</dd> 
<dt>•</dt> 
<dd>attr - pointer to a variable, which will contain the attribute value.</dd>
</dl> <h3>Attribute types</h3>
<p>The enum_stmt_attr_type parameter has the following possible values:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Value</td> <td>Type</td> <td>Description</td> </tr> <tr> <td>STMT_ATTR_UPDATE_MAX_LENGTH</td> <td>my_bool *</td> <td>Indicates if <b>mysql_stmt_store_result(3)</b> will update the max_length value of MYSQL_FIELD structures.</td> </tr> <tr> <td>STMT_ATTR_CURSOR_TYPE</td> <td>unsigned long *</td> <td>Possible values are CURSOR_TYPE_READ_ONLY or default value CURSOR_TYPE_NO_CURSOR.</td> </tr> <tr> <td>STMT_ATTR_PREFETCH_ROWS</td> <td>unsigned long *</td> <td>Number of rows which will be prefetched. The default value is 1.</td> </tr> <tr> <td>STMT_ATTR_PREBIND_PARAMS</td> <td>unsigned int *</td> <td>Number of parameters used for <b>mariadb_stmt_execute_direct(3)</b></td> </tr> <tr> <td>STMT_ATTR_STATE</td> <td>enum mysql_stmt_state *</td> <td>Status of prepared statement. Possible values are defined in enum mysql_stmt_state. This option was added in MariaDB Connector/C 3.1.0</td> </tr>
</table> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Setting the number of prefetched rows will work only for read only cursors.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_attr_set(3)</b></dd>
</dl>
