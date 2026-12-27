---
title: "mariadb_rpl_get_optionsv(3)"
name: "mariadb_rpl_get_optionsv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_rpl_get_optionsv/"
description: "mariadb_rpl_get_optionsv – Returns zero on success, non zero on error."
---

<h3>Name</h3>
<p>mariadb_rpl_get_optionsv - get replication option value</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_rpl.h&gt;</b>
int mariadb_rpl_get_optionsv(MARIADB_RPL *rpl, <b>enum</b> mariadb_rpl_option option, ...)
    </pre> </dd>
</dl> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>rpl - a replication handle which was previously allocated by mariadb_rpl_init</dd> 
<dt>•</dt> 
<dd>option - The option to be set, followed by one or more values</dd>
</dl>

<table> <tr style="border-bottom-style: solid;"> <td>Option</td> <td>Type</td> <td>Description</td> </tr> <tr> <td>MARIADB_RPL_FILENAME</td> <td>char **, size_t *</td> <td>The name and name length of binglog file</td> </tr> <tr> <td>MARIADB_RPL_START</td> <td>unsigned long *</td> <td>Start position</td> </tr> <tr> <td>MARIADB_RPL_SERVER_ID</td> <td>uint32_t *</td> <td>Server id</td> </tr> <tr> <td>MARIADB_RPL_FLAGS</td> <td>uint32_t *</td> <td>Flags</td> </tr> <tr> <td>MARIADB_RPL_SEMI_SYNC</td> <td>uint32_t *</td> <td>Semi sync replication, 1= ON, 0= OFF. (This option was added in version 3.3.6).</td> </tr>
</table> <h3>Return value</h3>
<p>Returns zero on success, non zero on error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_rpl_optionsv(3)</b></dd>
</dl> <h3>History</h3>
<p>mariadb_rpl_get_optionsv was added in MariaDB Connector/C 3.1.0</p>
