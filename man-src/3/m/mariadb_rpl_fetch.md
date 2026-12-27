---
title: "mariadb_rpl_fetch(3)"
name: "mariadb_rpl_fetch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mariadb_rpl_fetch/"
description: "mariadb_rpl_fetch – Fetches one event from the replication stream"
---

<h3>Name</h3>
<p>mariadb_rpl_fetch - fetches next event from replication stream</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mariadb_rpl.h&gt;</b>
MARIADB_RPL_EVENT *mariadb_rpl_fetch(MARIADB_RPL *rpl, MARIADB_RPL_EVENT *event)
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Fetches one event from the replication stream</p> <h3>Parameter</h3>
<dl> 
<dt>•</dt> 
<dd>rpl - A replication handle which was initialized by <b>mariadb_rpl_init(3)</b> and connected by <b>mariadb_rpl_open(3)</b>.</dd> 
<dt>•</dt> 
<dd>event - An event which was returned by a previous call to mariadb_rpl_fetch. If this value is NULL the function will allocate new memory for the event, otherwise the passed event value will be overwritten.</dd>
</dl> <h3>Return value</h3>
<p>An event handle or NULL if EOF packet was received.</p> <h3>Notes</h3>
<p>Event memory needs to be freed by calling <b>mariadb_rpl_free_event(3)</b>.</p> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mariadb_rpl_free_event(3)</b></dd>
</dl> <h3>History</h3>
<p>mariadb_rpl_fetch was added in MariaDB Connector/C 3.1.0</p>
