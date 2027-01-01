---
title: "ocf_pacemaker_remote(7)"
name: "ocf_pacemaker_remote"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_remote/"
description: "ocf_pacemaker_remote – Pacemaker Remote connection"
---

<p>ocf_pacemaker_remote – Pacemaker Remote connection</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_server=string] [OCF_RESKEY_port=integer] [OCF_RESKEY_reconnect_interval=string]</p><p>remote [start | stop | monitor | migrate_to | migrate_from | reload | reload-agent | meta-data]</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_server</b> = string</p>
<p>Remote hostname</p><p>Server location to connect to (IP address or resolvable host name)</p> <p><b>OCF_RESKEY_port</b> = integer [3121]</p>
<p>Remote port</p><p>TCP port at which to contact Pacemaker Remote executor</p> <p><b>OCF_RESKEY_reconnect_interval</b> = string [0]</p>
<p>reconnect interval</p><p>If this is a positive time interval, the cluster will attempt to reconnect to a remote node after an active connection has been lost at this interval. Otherwise, the cluster will attempt to reconnect immediately (after any fencing needed).</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
