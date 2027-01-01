---
title: "pcp_promote_node(1)"
name: "pcp_promote_node"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_promote_node/"
description: "pcp_promote_node – promotes the given node as new main to Pgpool-II"
---

<p>pcp_promote_node – promotes the given node as new main to Pgpool-II</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_promote_node [options...] [node_id] [gracefully] [switchover]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_promote_node</b> promotes the given node as new primary to Pgpool-II. In streaming replication mode only. Please note that this command does not actually promote standby PostgreSQL backend unless switchover option is specified: it just changes the internal status of Pgpool-II and trigger failover and users have to promote standby PostgreSQL outside Pgpool-II.</p>
<p>If switchover is specified, Pgpool-II detaches current primary (changes the internal status to down) and execute the failover_command, with the new main node argument to be set to the specified node id. Because most failover scripts promote the new main node, the specified node will be the new primary node. The follow_primary_command is necessary to be set properly to turn the former primary into standby.</p>
<p><b>pcp_promote_node</b> executes followings if switchover is not specified. Please be warned that if follow_primary_command is set, the command will be executed. It is a standard advice that you disable follow_primary_command before executing this command.</p>

<p>1.Change the status of standby PostgreSQL from standby to primary. It just changes the internal status of Pgpool-II and it does not actually promote PostgreSQL standby server.</p>

<p>2.Change the status of PostgreSQL node which is not specified by this command's argument to down. It just changes the internal status of Pgpool-II and it does not actually make PostgreSQL standby server down.</p>

<p>3.If follow_primary_command is set, execute follow_primary_command against PostgreSQL.</p>
<p><b>pcp_promote_node</b> executes followings if switchover is specified. If follow_primary_command is set, the command will be executed. You need to set follow_primary_command before executing this command because failover script will create the new primary and other nodes need to be turned into standbys</p>

<p>1.Change the status of primary PostgreSQL from up to down. This triggers failover_command execution, with the new main node argument to be set to the specified node id. Because most failover scripts promote the new main node, the specified node will become the new primary node.</p>

<p>2.Change the status of standby PostgreSQL node which is not specified by this command's argument to down. It just changes the internal status of Pgpool-II and it does not actually make PostgreSQL standby server down.</p>

<p>3.If follow_primary_command is set, execute follow_primary_command against PostgreSQL.</p>
 <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>node_id</i> <br/> <b>--node-id=</b><b></b><i>node_id</i></p>
<p>The index of backend node to promote as new main. The specified node must be in &quot;up&quot; or &quot;waiting&quot; status.</p>
<p><b>-g </b> <br/> <b>--gracefully</b></p>
<p>Wait until all clients are disconnected (unless client_idle_limit_in_recovery is -1 or recovery_timeout is expired).</p>
<p><b>-s </b> <br/> <b>--switchover</b></p>
<p>Let the specified node to be actually promoted by triggering the failover_command. Also change the current primary node status to down.</p>
<p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
