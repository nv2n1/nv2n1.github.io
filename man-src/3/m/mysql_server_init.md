---
title: "mysql_server_init(3)"
name: "mysql_server_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_server_init/"
description: "mysql_server_init – Call to initialize the library before calling other functions."
---

<h3>Name</h3>
<p>mysql_server_init - Initializes library</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_library_init(int argc __attribute__((unused)),
                       char **argv __attribute__((unused)),
                       char **groups __attribute__((unused)))
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Call to initialize the library before calling other functions.</p> <h3>Parameters</h3>
<p>All parameters are unused, they only exist for compatibility reasons.</p> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>Call <b>mysql_server_end(3)</b> to clean up after completion.</dd> 
<dt>•</dt> 
<dd>If the library was not explicitly initialized by mysql_server_init() any call to <b>mysql_init(3)</b> will automatically initialize the library.</dd> 
<dt>•</dt> 
<dd>mysql_library_init() is an alias for mysql_server_init()</dd>
</dl> <h3>Return value</h3>
<p>Returns zero for success, or nonzero if an error occurred. ## See also * <b>mysql_server_end(3)</b></p>
