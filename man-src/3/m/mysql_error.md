---
title: "mysql_error(3)"
name: "mysql_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_error/"
description: "mysql_error – Returns the last error message for the most recent function call that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_error - returns the last error message for the most recent function call</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_error(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the last error message for the most recent function call that can succeed or fail. An empty string means no error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Client error codes are listed in errmsg.h header file, server error codes are listed in mysqld_error.h header file of the server source distribution.</dd> 
<dt>•</dt> 
<dd>Client error messages can be obtained by calling <b>mariadb_get_infov(3)</b> and passing the parameter MARIADB_CLIENT_ERRORS</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_errno(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_sqlstate(3)</b></dd>
</dl>
