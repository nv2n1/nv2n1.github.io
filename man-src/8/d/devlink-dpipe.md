---
title: "devlink-dpipe(8)"
name: "devlink-dpipe"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-dpipe/"
description: "devlink-dpipe – devlink dataplane pipeline visualization"
---

<p>devlink-dpipe – devlink dataplane pipeline visualization</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] dpipe { table | header } { COMMAND | help }</p><p>OPTIONS := { -V[ersion] }</p><p>devlink dpipe table show DEV [ name TABLE_NAME ]</p><p>devlink dpipe table set DEV name TABLE_NAME</p><p>devlink dpipe table dump DEV name TABLE_NAME</p><p>devlink dpipe header show DEV</p><p>devlink dpipe help</p><h2>DESCRIPTION</h2> <h3>devlink dpipe table show - display devlink dpipe table attributes</h3>
<dl> 
<dt><b>name</b><i> TABLE_NAME</i></dt> 
<dd>Specifies the table to operate on.  </dd>
</dl> <h3>devlink dpipe table set - set devlink dpipe table attributes</h3>
<dl> 
<dt><b>name</b><i> TABLE_NAME</i></dt> 
<dd>Specifies the table to operate on.  </dd>
</dl> <h3>devlink dpipe table dump - dump devlink dpipe table entries</h3>
<dl> 
<dt><b>name</b><i> TABLE_NAME</i></dt> 
<dd>Specifies the table to operate on.  </dd>
</dl> <h3>devlink dpipe header show - display devlink dpipe header attributes</h3>
<dl> 
<dt><b>name</b><i> TABLE_NAME</i></dt> 
<dd>Specifies the table to operate on.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>devlink dpipe table show pci/0000:01:00.0</p>
<p>Shows all dpipe tables on specified devlink device.</p>
<p>devlink dpipe table show pci/0000:01:00.0 name mlxsw_erif</p>
<p>Shows mlxsw_erif dpipe table on specified devlink device.</p>
<p>devlink dpipe table set pci/0000:01:00.0 name mlxsw_erif counters_enabled true</p>
<p>Turns on the counters on mlxsw_erif table.</p>
<p>devlink dpipe table dump pci/0000:01:00.0 name mlxsw_erif</p>
<p>Dumps content of mlxsw_erif table.</p>
<p>devlink dpipe header show pci/0000:01:00.0</p>
<p>Shows all dpipe headers on specified devlink device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-monitor/">devlink-monitor</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>
