---
title: "rpcctl(8)"
name: "rpcctl"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpcctl/"
description: "rpcctl – Displays SunRPC connection information"
---

<p>rpcctl – Displays SunRPC connection information</p> <h2>SYNOPSIS</h2>
<pre><code>rpcctl [ -h | --help ] { client | switch | xprt }
rpcctl client [ -h | --help ] { show }
rpcctl client show [ -h  --help ] [ XPRT ]
rpcctl switch [ -h | --help ] { set | show }
rpcctl switch add-xprt [ -h | --help ] [ SWITCH ]
rpcctl switch set [ -h | --help ] SWITCH dstaddr NEWADDR
rpcctl switch show [ -h | --help ] [ SWITCH ]
rpcctl xprt [ -h | --help ] { remove | set | show }
rpcctl xprt remove [ -h | --help ] XPRT
rpcctl xprt set [ -h | --help ] XPRT { dstaddr NEWADDR | offline | online }
rpcctl xprt show [ -h | --help ] [ XPRT ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rpcctl</b> command displays information collected in the SunRPC sysfs files about the system's SunRPC objects.</p> <h3>rpcctl client - <b>Commands</b> <b>operating</b> <b>on</b> <b>RPC</b> <b>clients</b></h3>
<dl> 
<dt><b>show </b>[ <i>CLIENT </i>] <b>(default)</b></dt> 
<dd>Show detailed information about the RPC clients on this system. If <i>CLIENT </i>was provided, then only show information about a single RPC client.</dd>
</dl> <h3>rpcctl switch - <b>Commands</b> <b>operating</b> <b>on</b> <b>groups</b> <b>of</b> <b>transports</b></h3>
<dl> 
<dt><b>add-xprt </b><i>SWITCH</i></dt> 
<dd>Add an additional transport to the <i>SWITCH</i>. Note that the new transport will take its values from the &quot;main&quot; transport.</dd> 
<dt><b>set </b><i>SWITCH </i><b>dstaddr </b><i>NEWADDR</i></dt> 
<dd>Change the destination address of all transports in the <i>SWITCH </i>to <i>NEWADDR</i>. <i>NEWADDR </i>can be an IP address, DNS name, or anything else resolvable by <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</dd> 
<dt><b>show </b>[ <i>SWITCH </i>] <b>(default)</b></dt> 
<dd>Show detailed information about groups of transports on this system. If <i>SWITCH </i>was provided, then only show information about a single transport group.</dd>
</dl> <h3>rpcctl xprt - <b>Commands</b> <b>operating</b> <b>on</b> <b>individual</b> <b>transports</b></h3>
<dl> 
<dt><b>remove </b><i>XPRT</i></dt> 
<dd>Removes the specified <i>XPRT </i>from the system. Note that &quot;main&quot; transports cannot be removed.</dd> 
<dt><b>set </b><i>XPRT </i><b>dstaddr </b><i>NEWADDR</i></dt> 
<dd>Change the destination address of the specified <i>XPRT </i> to <i>NEWADDR</i>. <i>NEWADDR </i>can be an IP address, DNS name, or anything else resolvable by <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</dd> 
<dt><b>set </b><i>XPRT </i><b>offline</b></dt> 
<dd>Sets the specified <i>XPRT</i>'s state to offline.</dd> 
<dt><b>set </b><i>XPRT </i><b>online</b></dt> 
<dd>Sets the specified <i>XPRT</i>'s state to online.</dd> 
<dt><b>show </b>[ <i>XPRT </i>] <b>(default)</b></dt> 
<dd>Show detailed information about this system's transports. If <i>XPRT </i>was provided, then only show information about a single transport.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>rpcctl switch show switch-2</b></dt> 
<dd>Show details about the RPC switch named &quot;switch-2&quot;.</dd> 
<dt><b>rpcctl xprt remove xprt-4</b></dt> 
<dd>Remove the xprt named &quot;xprt-4&quot; from the system.</dd> 
<dt><b>rpcctl xprt set xprt-3 dstaddr https://linux-nfs.org</b></dt> 
<dd>Change the dstaddr of the xprt named &quot;xprt-3&quot; to point to linux-nfs.org</dd>
</dl> <h2>DIRECTORY</h2>
<dl> 
<dt><b>/sys/kernel/sunrpc/</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>Anna Schumaker &lt;Anna.Schumaker@Netapp.com&gt;</p>
