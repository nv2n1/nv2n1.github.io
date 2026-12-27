---
title: "mysql_refresh(3)"
name: "mysql_refresh"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_refresh/"
description: "mysql_refresh – Flushes different types of information stored on the server."
---

<h3>Name</h3>
<p>mysql_refresh - flushes information on the server</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_refresh(MYSQL * mysql, unsigned int options);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Flushes different types of information stored on the server. The bit-masked parameter options specify which kind of information will be flushed.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>options - a bit masked composed integer. See below.</dd>
</dl>
<p>options can be any combination of the following flags:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Option</td> <td>Description</td> </tr> <tr> <td>REFRESH_GRANT</td> <td>Refresh grant tables.</td> </tr> <tr> <td>REFRESH_LOG</td> <td>Flush logs.</td> </tr> <tr> <td>REFRESH_TABLES</td> <td>Flush table cache.</td> </tr> <tr> <td>REFRESH_HOSTS</td> <td>Flush host cache.</td> </tr> <tr> <td>REFRESH_STATUS</td> <td>Reset status variables.</td> </tr> <tr> <td>REFRESH_THREADS</td> <td>Flush thread cache.</td> </tr> <tr> <td>REFRESH_SLAVE</td> <td>Reset master server information and restart slaves.</td> </tr> <tr> <td>REFRESH_MASTER</td> <td>Remove binary log files.</td> </tr>
</table> <h3>Notes</h3>
<dl> 
<dt>•</dt> 
<dd>To combine different values in the options parameter use the OR operator `|'.</dd> 
<dt>•</dt> 
<dd>mysql_reload() is an alias for mysql_refresh().</dd>
</dl> <h3>Return value</h3>
<p>Returns zero on success, otherwise non zero.</p>
