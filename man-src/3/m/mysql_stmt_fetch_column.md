---
title: "mysql_stmt_fetch_column(3)"
name: "mysql_stmt_fetch_column"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_stmt_fetch_column/"
description: "mysql_stmt_fetch_column – This function can be used to fetch large data of a single column in pieces."
---

<h3>Name</h3>
<p>mysql_stmt_fetch_column - Fetches a single column into bind buffer</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_stmt_fetch_column(MYSQL_STMT * stmt,
                            MYSQL_BIND * bind_arg,
                            unsigned int column,
                            unsigned long offset);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function can be used to fetch large data of a single column in pieces.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>stmt - a statement handle, which was previously allocated by <b>mysql_stmt_init(3)</b>.</dd> 
<dt>•</dt> 
<dd>bind_arg - a pointer to a MYSQL_BIND structure.</dd> 
<dt>•</dt> 
<dd>column - number of column, first column is numbered zero.</dd> 
<dt>•</dt> 
<dd>offset - offset at which to begin retrieving data.</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, non-zero on failure.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The size of the buffer is specified within MYSQL_BIND structure.</dd>
</dl> <h3>See Also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_stmt_fetch(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_stmt_send_long_data(3)</b></dd>
</dl>
