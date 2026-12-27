---
title: "mysql_thread_end(3)"
name: "mysql_thread_end"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_thread_end/"
description: "mysql_thread_end – The mysql_thread_end() function needs to be called before a client thread ends."
---

<h3>Name</h3>
<p>mysql_thread_end - Releases thread specific memory</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
void mysql_thread_end(void );
    </pre> </dd>
</dl> <h3>Description</h3>
<p>The mysql_thread_end() function needs to be called before a client thread ends. It will release thread specific memory, which was allocated by a previous <b>mysql_thread_init(3)</b> call. Returns void.</p> <h3>Notes</h3>
<p>Unlike <b>mysql_thread_init(3)</b> mysql_thread_end() will not be invoked automatically if the thread ends. To avoid memory leaks mysql_thread_end() must be called explicitly.</p> <h3>History</h3>
<p>This function is deprecated since MariaDB Connector/C 3.0.0.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_thread_init(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_thread_safe(3)</b></dd>
</dl>
