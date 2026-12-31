---
title: "corosync-qdevice-tool(8)"
name: "corosync-qdevice-tool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qdevice-tool/"
description: "corosync-qdevice-tool – corosync-qdevice control interface."
---

<p>corosync-qdevice-tool – corosync-qdevice control interface.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qdevice-tool [-Hhsv] [-p qdevice_ipc_socket_path]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qdevice-tool</b> is a frontend to the internal corosync-qdevice IPC. Its main purpose is to show important information about the current internal state of <b>corosync-qdevice.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b></dt> 
<dd>Properly shutdown the <b>corosync-qdevice</b> process</dd> 
<dt><b>-h</b></dt> 
<dd>Display a short usage text</dd> 
<dt><b>-s</b></dt> 
<dd>Display the status of the <b>corosync-qdevice</b> process. The output is described in its own section below.</dd> 
<dt><b>-v</b></dt> 
<dd>Display more verbose output for the <b>-s</b> option.</dd> 
<dt><b>-p</b></dt> 
<dd>Path to the <b>corosync-qdevice</b> communication socket.  </dd>
</dl> <h2>STATUS COMMAND OUTPUT</h2>
<pre>Qdevice information
-------------------
Model:                  Net
Node ID:                1
HB interval:            10000ms
Sync HB interval:       30000ms
Configured node list:
    0   Node ID = 1
Heuristics:             Enabled
Ring ID:                1.a00000000021b48
Membership node list:   1
Quorate:                Yes
Quorum node list:
    0   Node ID = 1, State = member
Expected votes:         2
Last poll call:         2016-06-24T17:05:20 (cast vote)
Qdevice-net information
----------------------
Cluster name:           Cluster
QNetd host:             localhost:5403
Connect timeout:        8000ms
HB interval:            8000ms
VQ vote timer interval: 5000ms
TLS:                    Supported
Algorithm:              Fifty-Fifty split
Tie-breaker:            Node with lowest node ID
KAP Tie-breaker:        Enabled
Poll timer running:     Yes (cast vote)
State:                  Connected
Heuristics result:      Pass (regular: Pass, membership: Fail, connect: Fail)
TLS active:             Yes (client certificate sent)
Connected since:        2016-06-24T17:02:35
Echo reply received:    2016-06-24T17:05:15</pre>
<p>The output is split into a generic qdevice section and a model specific section. Most of the items are just taken from corosync.conf file. It's helpful to note that the <i>Membership node list</i> is the membership list of the current node and should match the quorum node list. <i>Last poll call</i> is the timestamp (in iso format) of the last call to the votequorum_qdevice_poll function.</p>
<p>For model net, it's good to check the <i>Poll timer running</i> state. Internally, model net supports 3 states. Not voting (when <i>Poll timer running</i> is No, which means <b>corosync-qdevice</b> is waiting for <b>corosync-qnetd</b> to reply), voting (without cast vote, it means that the <b>corosync-qnetd</b> algorithm decides that the current node shouldn't get a vote) and voting (with cast vote).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>
