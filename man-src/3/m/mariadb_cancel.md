---
title: "mariadb_cancel(3)"
name: "mariadb_cancel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_cancel/"
description: "mariadb_cancel – Immediately aborts a connection by making all subsequent read/write operations fail."
---

<h3>Name</h3>
<p>mariadb_cancel - Immediately aborts a connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mariadb_cancel(MYSQL * mysql);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Immediately aborts a connection by making all subsequent read/write operations fail. mariadb_cancel() does not invalidate memory used for mysql structure, nor close any communication channels. To free the memory, <b>mysql_close(3)</b> must be called. mariadb_cancel() is useful to break long queries in situations where sending KILL is not possible.</p> <h3>Parameter</h3>
<p>mysql - mysql handle, which was previously allocated by <b>mysql_init(3)</b> and connected by <b>mysql_real_connect(3)</b>.</p> <h3>Return value</h3>
<p>Returns zero on success or a non-zero value on error.</p> <h3>History</h3>
<p>mariadb_cancel() was added in Connector/C 3.0</p>
