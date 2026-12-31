---
title: "corosync-qnetd-tool(8)"
name: "corosync-qnetd-tool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qnetd-tool/"
description: "corosync-qnetd-tool – corosync-qnetd control interface."
---

<p>corosync-qnetd-tool – corosync-qnetd control interface.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qnetd-tool [-Hhlsv] [-c cluster_name] [-p qnetd_ipc_socket_path]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qnetd-tool</b> is a frontend to the internal corosync-qnetd IPC. Its main purpose is to show important information about the current internal state of <b>corosync-qnetd.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b></dt> 
<dd>Properly shutdown the <b>corosync-qnetd</b> process</dd> 
<dt><b>-h</b></dt> 
<dd>Display a short usage text</dd> 
<dt><b>-l</b></dt> 
<dd>List all clients connected to the <b>corosync-qnetd</b> process. The output is described in its own section below.</dd> 
<dt><b>-s</b></dt> 
<dd>Display status of the <b>corosync-qnetd</b> process.</dd> 
<dt><b>-v</b></dt> 
<dd>Display more verbose output for options <b>-l</b> and <b>-s</b></dd> 
<dt><b>-c</b></dt> 
<dd>Used only with the <b>-l</b> option. By default, information about all clients from all clusters is displayed, with this option it's possible to filter information from a single cluster given the <i>cluster_name.</i></dd> 
<dt><b>-p</b></dt> 
<dd>Path to the <b>corosync-qnetd</b> communication socket.  </dd>
</dl> <h2>LIST COMMAND OUTPUT</h2>
<pre>Cluster &quot;Cluster&quot;:
    Algorithm:          Fifty-Fifty split (KAP Tie-breaker)
    Tie-breaker:        Node with lowest node ID
    Node ID 1:
        Client address:         ::ffff:127.0.0.1:52000
        HB interval:            8000ms
        Configured node list:   1, 2
        Ring ID:                1.a00000000021b40
        Membership node list:   1, 2
        TLS active:             Yes (client certificate verified)
        Vote:                   No change (ACK)
 ...</pre>
<p>The output contains a list of clusters. Each cluster has the cluster common options <i>Algorithm</i> (optionally with Keep Active Partition Tie Breaker information) and <i>Tie-breaker</i> as configured in the corosync.conf file. Information about nodes follows. <i>Client address</i> is the IP address and port of the client. <i>HB interval</i> is the heartbeat interval between <b>corosync-qnetd</b> and <b>corosync-qdevice</b> client. This interval depends on the <b>timeout</b> option that can be set in the corosync.conf file. <i>Configured node list</i> is the list of nodes configured in corosync.conf. <i>Ring ID</i> and <i>Membership node list</i> are self-explanatory. <i>TLS active</i> describes if an encrypted transport is used between server and client. <i>Vote</i> is last vote sent to <b>corosync-qdevice</b> client. The last ACK/NACK vote (if it exists) is in parentheses.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>
