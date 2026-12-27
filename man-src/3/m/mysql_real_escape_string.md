---
title: "mysql_real_escape_string(3)"
name: "mysql_real_escape_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_real_escape_string/"
description: "mysql_real_escape_string – This function is used to create a legal SQL string that you can use in an SQL statement."
---

<h3>Name</h3>
<p>mysql_real_escape_string - escape string by taking into account character set of connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long mysql_real_escape_string(MYSQL * mysql,
                                       char * to,
                                       const char * from,
                                       unsigned long);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function is used to create a legal SQL string that you can use in an SQL statement. The given string is encoded to an escaped SQL string, taking into account the current character set of the connection.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>to - buffer for the encoded string. The size of this buffer must be length * 2 + 1 bytes: in worst case every character of the from string needs to be escaped. Additionally a trailing 0 character will be appended.</dd> 
<dt>•</dt> 
<dd>from - a string which will be encoded by mysql_real_escape_string().</dd> 
<dt>•</dt> 
<dd>long - the length of the from string.</dd>
</dl> <h3>Return value</h3>
<p>Returns the length of the encoded (to) string.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_escape_string(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_hex_string(3)</b></dd>
</dl>
