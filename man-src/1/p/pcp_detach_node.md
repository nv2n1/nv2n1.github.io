---
title: "pcp_detach_node(1)"
name: "pcp_detach_node"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_detach_node/"
description: "pcp_detach_node – detaches the given node from Pgpool-II. Existing connections to Pgpool-II are forced to be disconnected."
---

<p>pcp_detach_node – detaches the given node from Pgpool-II. Existing connections to Pgpool-II are forced to be disconnected.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_detach_node [options...] [node_id] [gracefully]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_detach_node</b> detaches the given node from Pgpool-II. If failover_command and/or follow_primary_command are specified, they are executed too. Existing connections to Pgpool-II are forced to be disconnected.</p>
<p><b>pcp_detach_node</b> just detaches the node, and does not touch running backend behind the node. This command is useful when admin needs to maintain the PostgreSQL node. He/she can shutdown or stop the backend as many times as he/she wants.</p>
<p>The safest way to re-attach the detached node is, stopping the backend and apply <b>pcp_recovery_node</b>(1). However if you are sure that there's no replication delay (or the delay will be recovered later on) and the role of the node (primary/standby) will not be changed, you can use <b>pcp_attach_node</b>(1).</p> <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>node_id</i> <br/> <b>--node_id=</b><b></b><i>node_id</i></p>
<p>The index of backend node to detach.</p>
<p><b>-g</b> <br/> <b>--gracefully</b></p>
<p>wait until all clients are disconnected (unless client_idle_limit_in_recovery is -1 or recovery_timeout is expired).</p>
<p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
