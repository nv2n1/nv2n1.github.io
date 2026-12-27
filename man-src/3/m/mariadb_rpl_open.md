---
title: "mariadb_rpl_open(3)"
name: "mariadb_rpl_open"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_rpl_open/"
description: "mariadb_rpl_open – Opens a replication stream"
---

<h3>Name</h3>
<p>mariadb_rpl_open - opens a replication stream</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_rpl.h&gt;</b>
int mariadb_rpl_open(MARIADB_RPL *rpl)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Opens a replication stream</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>rpl - A replication handle which was previously initialized by <b>mariadb_rpl_init(3)</b>.</dd>
</dl> <h3>Return value</h3>
<p>Zero on success, nonzero on error.</p> <h3>History</h3>
<p>mariadb_rpl_open was added in MariaDB Connector/C 3.1.0</p>
