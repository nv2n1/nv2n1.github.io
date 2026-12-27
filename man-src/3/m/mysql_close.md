---
title: "mysql_close(3)"
name: "mysql_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_close/"
description: "mysql_close – Closes a previously opened connection and deallocates all memory."
---

<h3>Name</h3>
<p>mysql_close - Closes a previously opened connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_close(MYSQL *mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Closes a previously opened connection and deallocates all memory.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To reuse a connection handle after mysql_close() the handle must be initialized again by <b>mysql_init(3)</b>.</dd>
</dl> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_init(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_real_connect(3)</b></dd>
</dl>
