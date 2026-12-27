---
title: "mysql_thread_id(3)"
name: "mysql_thread_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_thread_id/"
description: "mysql_thread_id – The mysql_thread_id() function returns the thread id for the current connection."
---

<h3>Name</h3>
<p>mysql_thread_id - Returns id of the current connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
unsigned long mysql_thread_id(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mysql_thread_id() function returns the thread id for the current connection.</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>. ### Notes</dd> 
<dt>•</dt> 
<dd>The current connection can be killed with <b>mysql_kill(3)</b>.</dd> 
<dt>•</dt> 
<dd>If reconnect option is enabled the thread id might change if the client reconnects to the server.</dd>
</dl> <h3>Return value</h3>
<p>Returns the thread id of the current connection.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_kill(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_options(3)</b></dd>
</dl>
