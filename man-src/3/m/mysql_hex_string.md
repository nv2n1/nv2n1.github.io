---
title: "mysql_hex_string(3)"
name: "mysql_hex_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_hex_string/"
description: "mysql_hex_string – This function is used to create a hexadecimal string which can be used in SQL statements."
---

<h3>Name</h3>
<p>mysql_hex_string - create a hexadecimal string</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long mysql_hex_string(char * to,
                               const char * from,
                               unsigned long len);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>This function is used to create a hexadecimal string which can be used in SQL statements. e.g. INSERT INTO my_blob VALUES(X'A0E1CD').</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>to - result buffer</dd> 
<dt>•</dt> 
<dd>from - the string which will be encoded</dd> 
<dt>•</dt> 
<dd>len - length of the string (from)</dd>
</dl> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>The size of the buffer for the encoded string must be 2 * length + 1.</dd> 
<dt>•</dt> 
<dd>The encoded string does not contain a leading X’.</dd>
</dl> <h3>Return value</h3>
<p>Returns the length of the encoded string without the trailing null character.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_real_escape_string(3)</b></dd>
</dl>
