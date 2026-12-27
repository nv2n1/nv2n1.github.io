---
title: "mariadb_rpl_optionsv(3)"
name: "mariadb_rpl_optionsv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_rpl_optionsv/"
description: "mariadb_rpl_optionsv – Returns zero on success, non zero on error."
---

<h3>Name</h3>
<p>mariadb_rpl_optionsv - sets replication options</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_rpl.h&gt;</b>
int mariadb_rpl_optionsv(MARIADB_RPL *rpl, <b>enum</b> mariadb_rpl_option option, ...)
    </pre> </dd>
</dl> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>rpl - a replication handle which was previously allocated by mariadb_rpl_init</dd> 
<dt>•</dt> 
<dd>option - The option to be set, followed by one or more values</dd>
</dl>

<table> <tr style="border-bottom-style: solid;"> <td>Option</td> <td>Type</td> <td>Description</td> </tr> <tr> <td>MARIADB_RPL_FILENAME</td> <td>char *</td> <td>The name of binglog file</td> </tr> <tr> <td>MARIADB_RPL_START</td> <td>unsigned long</td> <td>Start position</td> </tr> <tr> <td>MARIADB_RPL_SERVER_ID</td> <td>uint32_t</td> <td>Server id</td> </tr> <tr> <td>MARIADB_RPL_FLAGS</td> <td>uint32_t</td> <td>Flags</td> </tr> <tr> <td>MARIADB_RPL_VERIFY_CHECKSUM</td> <td>uint32_t</td> <td>Verify CRC32 checksum (option added in version 3.3.5)</td> </tr> <tr> <td>MARIADB_RPL_PORT</td> <td>uint32_t</td> <td>Port of replication client (option added in version 3.3.5)</td> </tr> <tr> <td>MARIADB_RPL_HOST</td> <td>char *</td> <td>Name of replication client (option added in version 3.3.5)</td> </tr> <tr> <td>MARIADB_RPL_SEMI_SYNC</td> <td>uint_32_t</td> <td>Enable or disable semi sync replication (option added in version 3.3.6).</td> </tr>
</table> <h3>Return value</h3>
<p>Returns zero on success, non zero on error.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_rpl_get_optionsv(3)</b></dd> 
<dt>•</dt> 
<dd><b>mariadb_rpl_open(3)</b></dd>
</dl> <h3>History</h3>
<p>mariadb_rpl_optionsv was added in MariaDB Connector/C 3.1.0</p>
