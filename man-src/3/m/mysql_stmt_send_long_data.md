---
title: "mysql_stmt_send_long_data(3)"
name: "mysql_stmt_send_long_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_send_long_data/"
description: "mysql_stmt_send_long_data – Allows sending parameter data to the server in pieces (or chunks), e.g. if the size of a blob exceeds the size of max_allowed_packet size."
---

<h3>Name</h3>
<p>mysql_stmt_send_long_data - Sends data in chunks</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_stmt_send_long_data(MYSQL_STMT * stmt,
                                  unsigned int,
                                  const char * data,
                                  unsigned long);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Allows sending parameter data to the server in pieces (or chunks), e.g. if the size of a blob exceeds the size of max_allowed_packet size. This function can be called multiple times to send the parts of a character or binary data value for a column, which must be one of the TEXT or BLOB datatypes.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>param_no - indicates which parameter to associate the data with. Parameters are numbered beginning with 0.</dd> 
<dt>•</dt> 
<dd>data - a buffer containing the data to send.</dd> 
<dt>•</dt> 
<dd>long - size of the data buffer.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, nonzero if an error occurred.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>mysql_stmt_send_long_data() must be called before <b>mysql_stmt_execute(3)</b>.</dd> 
<dt>•</dt> 
<dd>bound variables for this column will be ignored when calling <b>mysql_stmt_execute(3)</b>.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_execute(3)</b>.</dd>
</dl>
