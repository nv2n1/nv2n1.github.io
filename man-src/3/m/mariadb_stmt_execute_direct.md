---
title: "mariadb_stmt_execute_direct(3)"
name: "mariadb_stmt_execute_direct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_stmt_execute_direct/"
description: "mariadb_stmt_execute_direct – Prepares and executes a statement which was previously allocated by mysql_stmt_init(3), using the current values of the parameter variables if any parameters exist in the..."
---

<h3>Name</h3>
<p>mariadb_stmt_execute_direct - prepares and executes a prepared statement</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include &lt;mysql.h&gt;
int mariadb_stmt_execute_direct(MYSQL_STMT * stmt,
                                const char *query,
                                size_t length);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Prepares and executes a statement which was previously allocated by <b>mysql_stmt_init(3)</b>, using the current values of the parameter variables if any parameters exist in the statement.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - A statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>query SQL statement</dd> 
<dt>•</dt> 
<dd>length Length of SQL statement</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non-zero on failure.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Since the number of parameter of the statement is unknown before execution it is mandatory to set the number of parameters via the <b>mysql_stmt_attr_set(3)</b> function.</dd> 
<dt>•</dt> 
<dd>If the SQL statement is a zero-terminated string, you can also pass -1 as length.</dd> 
<dt>•</dt> 
<dd>The statement handle is intended for one-time execution. Reusing the statement handle might lead to unexpected behavior.</dd>
</dl> <h3>History</h3>
<p>This function was added in Connector/C 3.0 and requires MariaDB 10.2 or later versions.</p> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_attr_set(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_bind_param(3)</b></dd>
</dl> <h3>Example</h3>
<p>```C static int execute_direct_example(MYSQL <i>mysql) {</i> <i>MYSQL_STMT </i>stmt= mysql_stmt_init(mysql); MYSQL_BIND bind[2]; int intval= 1; int param_count= 2; char *strval= “execute_direct_example”;</p>
<p>/* Direct execution without parameters */ if (mariadb_stmt_execute_direct(stmt, “CREATE TABLE execute_direct (a int, b varchar(30))”, -1)) goto error;</p>
<p>memset(&amp;bind, 0, sizeof(MYSQL_BIND) * 2); bind[0].buffer_type= MYSQL_TYPE_SHORT; bind[0].buffer= &amp;intval; bind[1].buffer_type= MYSQL_TYPE_STRING; bind[1].buffer= strval; bind[1].buffer_length= strlen(strval);</p>
<p>/* set number of parameters */ if (mysql_stmt_attr_set(stmt, STMT_ATTR_PREBIND_PARAMS, &amp;param_count)) goto error;</p>
<p>/* bind parameters */ if (mysql_stmt_bind_param(stmt, bind)) goto error;</p>
<p>if (mariadb_stmt_execute_direct(stmt, “INSERT INTO execute_direct VALUES (?,?)”, -1)) goto error;</p>
<p>mysql_stmt_close(stmt); return 0; error: printf(“Error: %s”, mysql_stmt_error(stmt)); mysql_stmt_close(stmt); return 1; }</p>
