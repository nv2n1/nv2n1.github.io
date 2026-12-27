---
title: "mariadb_rpl_close(3)"
name: "mariadb_rpl_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_rpl_close/"
description: "mariadb_rpl_close – Closes a replication stream."
---

<h3>Name</h3>
<p>mariadb_rpl_close - Closes replication stream</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_rpl.h&gt;</b>
void mariadb_rpl_close(MARIADB_RPL *rpl)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Closes a replication stream.</p> <h3>Parameter</h3>
<p>rpl - A replication handle which was initialized by <b>mariadb_rpl_init(3)</b> and connected by <b>mariadb_rpl_open(3)</b>.</p> <h3>Notes</h3>
<p>To close the connection to the server, the api function <b>mariadb_close(3)</b> must be called.</p> <h3>History</h3>
<p>mariadb_rpl_close was added in MariaDB Connector/C 3.1</p>
