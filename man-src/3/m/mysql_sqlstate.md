---
title: "mysql_sqlstate(3)"
name: "mysql_sqlstate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_sqlstate/"
description: "mysql_sqlstate – Returns a string containing the SQLSTATE error code for the most recently invoked function that can succeed or fail."
---

<h3>Name</h3>
<p>mysql_sqlstate - returns SQLSTATE error code</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
const char * mysql_sqlstate(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Returns a string containing the SQLSTATE error code for the most recently invoked function that can succeed or fail. The error code consists of five characters. `00000' means no error. The values are specified by ANSI SQL and ODBC</p> <h3>Parameter</h3> <h3>Notes</h3>
<p>Please note that not all client library error codes are mapped to SQLSTATE errors. Errors which can’t be mapped will returned as value HY000.</p> <h3>Return value</h3>
<p>A string containing SQLSTATE error code.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_error(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_errno(3)</b></dd>
</dl>
