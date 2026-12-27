---
title: "mysql_init(3)"
name: "mysql_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_init/"
description: "mysql_init – Prepares and initializes a MYSQL structure to be used with mysql_real_connect(3)."
---

<h3>Name</h3>
<p>mysql_init - Prepares and initializes a MYSQL structure</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
MYSQL *mysql_init(MYSQL *mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Prepares and initializes a MYSQL structure to be used with <b>mysql_real_connect(3)</b>. If an address of a MYSQL structure was passed as parameter, the structure will be initialized, if NULL was passed, a new structure will be allocated and initialized.</p>
<p><b>Notes:</b> * If parameter mysql is not NULL <b>mysql_close(3)</b> API function will not release the memory * Any subsequent calls to any function (except <b>mysql_optionsv(3)</b> will fail until <b>mysql_real_connect(3)</b> was called. * Memory allocated by mysql_init() must be freed with <b>mysql_close(3)</b>.</p> <h3>Return value</h3>
<p>The mysql_init() function returns an address of a MYSQL structure, or NULL in case of memory allcation error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_close(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_optionsv(3)</b></dd>
</dl>
