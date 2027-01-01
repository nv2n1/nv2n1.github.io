---
title: "afpstats(1)"
name: "afpstats"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afpstats/"
description: "afpstats – List Netatalk AFP server statistics"
---

<p>afpstats – List Netatalk AFP server statistics</p> <h2>Synopsis</h2>
<p>afpstats [-h client-address] [-s socket]</p><p>afpstats [-v | --version]</p><h2>Description</h2>
<p><b>afpstats</b> lists information about users connected to a Netatalk AFP server running on the local machine, their mounted volumes, time of login, and other details. Sessions connected over both TCP/IP (DSI) and AppleTalk (ASP) are reported.</p>
<p>To enable AFP statistics in Netatalk at runtime, <b>afpstats = yes</b> must be set in <i>afp.conf</i>. By default, only root and users permitted by the socket’s group ownership can query the session list. To allow other users to query the socket, set “<b>afpstats group = </b><i>group</i><b></b><i>” and add those users</i> <i>to the configured group.</i></p> <h2>Options</h2>
<p><b>-h</b>, <b>--hostname</b> <i>client-address</i></p> <p>Filter the output by the given client hostname or address. TCP/IP sessions use the resolved client hostname, falling back to the IP address. AppleTalk sessions use the client DDP address in <i>net.node</i> form.</p> <p><b>-s</b>, <b>--socket</b> <i>path</i></p> <p>Connect to the afpstats Unix socket at <i>path</i>. Defaults to <i>/var/lib/netatalk/afpstats.sock</i> (path varies with the configured <i>localstatedir</i>).</p> <p><b>-v</b>, <b>--version</b></p> <p>Show version and exit.</p> <h2>Note</h2>
<p>The socket is created by <b>afpd</b> on startup with mode 0660. By default, only root and users permitted by the socket’s group ownership can query the session list. Use the <b>afpstats group</b> option in <i>afp.conf</i> to set the group owner explicitly, for example to a dedicated <i>netatalk</i> group. The socket path also depends on search permissions for the parent directory.</p> <h2>Examples</h2>
<p>List connected users:</p>
<dl> 
 
<dd> <pre>$ afpstats
Connected user  PID     Login time       State     Protocol   Client address     Mounted volumes
alice           452547  Apr 28 21:58:50  sleeping  TCP/IP     workstation.local  Data Vault, alice's Home
bob             451969  Apr 28 21:21:32  active    AppleTalk  65280.12           My AFP Volume
</pre> </dd>
</dl> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-afpd/">afpd</a>(8), afp.conf(5)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
