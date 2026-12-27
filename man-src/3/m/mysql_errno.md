---
title: "mysql_errno(3)"
name: "mysql_errno"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_errno/"
description: "mysql_errno – Returns the last error code for the most recent function call that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_errno - returns the last error code for the most recent function call</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_errno(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the last error code for the most recent function call that can succeed or fail. Zero means no error occurred.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql is a connection identifier, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Client error codes are listed in errmsg.h header file, server error codes are listed in mysqld_error.h header file of the server source distribution.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_error(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_sqlstate(3)</b></dd>
</dl>
