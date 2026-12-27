---
title: "mysql_warning_count(3)"
name: "mysql_warning_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_warning_count/"
description: "mysql_warning_count – Returns the number of warnings from the last executed query, or zero if there are no warnings."
---

<h3>Name</h3>
<p>mysql_warning_count - Returns the number of warnings</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned int mysql_warning_count(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns the number of warnings from the last executed query, or zero if there are no warnings.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>For retrieving warning messages you should use the SQL command SHOW WARNINGS.</dd> 
<dt>•</dt> 
<dd>If SQL_MODE TRADITIONAL is enabled an error instead of warning will be returned. For detailed information check the server documentation.</dd>
</dl> <h3>Return value</h3>
<p>Returns the number of warnings</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_error(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_errno(3)</b></dd>
</dl>
