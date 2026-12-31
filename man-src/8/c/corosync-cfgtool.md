---
title: "corosync-cfgtool(8)"
name: "corosync-cfgtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-cfgtool/"
description: "corosync-cfgtool – An administrative tool for corosync."
---

<p>corosync-cfgtool – An administrative tool for corosync.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-cfgtool [[-i IP_address] [-b] [-s] [-n] [-R] [-L] [-k nodeid] [-a nodeid] [-h] [-H] [--force]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-cfgtool</b> A tool for displaying and configuring active parameters within corosync.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Finds only information about the specified interface IP address or link id with -s.</dd> 
<dt><b>-s</b></dt> 
<dd>Displays the status of the current links on this node for UDP/UDPU, with extended status for KNET. After each link, the nodes on that link are displayed in order with their status, for example there are 3 nodes with KNET transport: <p>LINK ID 0 <br/> addr = 192.168.100.80 <br/> status: <br/> nodeid 1: localhost <br/> nodeid 2: connected <br/> nodeid 3: connected</p> <p>Please note that only one link is returned for a single node cluster configuration, no matter how many links are configured.</p> </dd> 
<dt><b>-b</b></dt> 
<dd>Displays the brief status of the current links on this node when used with &quot;-s&quot;. If any interfaces are faulty, 1 is returned by the binary. If all interfaces are active 0 is returned to the shell. After each link, the nodes on that link are displayed in order with their status encoded into a single digit, or characters 'n', 'd' and '?' with special meaning. 1=link enabled, 2=link connected, So a 3 in a node position indicates that the link is both enabled and connected. Status represented by character 'n' is used for localhost link. Character '?' means that Corosync was unable to get status of link from knet (log should contain more information). Character 'd' shouldn't appear and it means that Corosync was unable to configure a link and it is result of some error which should have been logged. <p>The output will be:</p> <p>LINK ID 0 <br/> addr = 192.168.100.80 <br/> status = n33</p> </dd> 
<dt><b>-n</b></dt> 
<dd>Displays the status of the current nodes in the system with their link status(es).</dd>
</dl>

<pre>Local node ID 1, transport knet
nodeid: 2 reachable   onwire (min/max/cur): 0, 1, 1
   LINK: 0 (192.168.1.101-&gt;192.168.1.102)  enabled connected mtu: 1397
   LINK: 1 (192.168.4.1-&gt;192.168.4.2)  enabled mtu: 469
   LINK: 2 (192.168.9.1-&gt;192.168.9.2)  enabled mtu: 469</pre>
<p>Only reachable nodes are displayed so &quot;reachable&quot; should always be there. <br/> ‘onwire’ versions are the knet on-wire versions that are supported/in use (where appropriate). <br/> IP addresses are the local and remote IP addresses (for UDP[U] only the local IP address is shown) <br/> enabled - means the link has been brought up <br/> connected - means that the link is connected to the remote node <br/> dynconnected - is not currently implemented <br/> mtu - shows the size of data packets. Should be the link packet size less a small amount for protocol overheads and encryption</p>
<dl> 
<dt><b>-R</b></dt> 
<dd>Tell all instances of corosync in this cluster to reload corosync.conf. <p>Running corosync-cfgtool -R where nodes are running different versions of corosync (including minor versions) is unsupported and may result in undefined behaviour.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>Tell corosync to reopen all logging files. In contrast to other subcommands, nothing is displayed on terminal if call is successful.</dd> 
<dt><b>-k</b></dt> 
<dd>Kill a node identified by node id.</dd> 
<dt><b>-a</b></dt> 
<dd>Display the IP address(es) of a node.</dd> 
<dt><b>-h</b></dt> 
<dd>Print basic usage.</dd> 
<dt><b>-H</b></dt> 
<dd>Shutdown corosync cleanly on this node. corosync-cfgtool -H will request a shutdown from corosync, which means it will consult any interested daemons before shutting down and the shutdown maybe vetoed if a daemon regards the shutdown as inappropriate. If --force is added to the command line then corosync will shutdown regardless of the daemons' opinions on the matter.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7),</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
