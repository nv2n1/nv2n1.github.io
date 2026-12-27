---
title: "mysql_thread_init(3)"
name: "mysql_thread_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_thread_init/"
description: "mysql_thread_init – Thread initialization for multi threaded clients."
---

<h3>Name</h3>
<p>mysql_thread_init - initialize thread</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
my_bool mysql_thread_init(void );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Thread initialization for multi threaded clients. Multi threaded clients should call mysql_thread_init() at the beginning of the thread initialization to initialize thread specific client library variables. If mysql_thread_init() was not called explicitly, it will be called automatically by <b>mysql_init(3)</b> or <b>mysql_real_connect(3)</b>.</p> <h3>Notes</h3>
<p>Before a client thread ends the <b>mysql_thread_end(3)</b> function must be called to release memory - otherwise the client library will report an error.</p> <h3>Return value</h3>
<p>Returns zero if successful or 1 if an error occurred.</p> <h3>History</h3>
<p>This function is deprecated since MariaDB Connector/C 3.0.0.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_thread_end(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_thread_safe(3)</b></dd>
</dl>
