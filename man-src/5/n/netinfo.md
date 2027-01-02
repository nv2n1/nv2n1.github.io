---
title: "NetInfo(5)"
name: "netinfo"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netinfo/"
description: "NetInfo – Defines machine interfaces to register with AFS servers"
---

<p>NetInfo – Defines machine interfaces to register with AFS servers</p> <h2>DESCRIPTION</h2>
<p>There are two <i>NetInfo</i> files, one for an AFS client and one for an AFS File Server or database server. The AFS client <i>NetInfo</i> file specifies the IP addresses that the client should register with the File Servers it connects to. The server <i>NetInfo</i> file specifies what interfaces should be registered with AFS Database Servers or used to talk to other database servers.</p> <h3>Client NetInfo</h3>
<p>The client <i>NetInfo</i> file lists the IP addresses of one or more of the local machine's network interfaces. If it exists in the <i>/etc/openafs</i> directory when the Cache Manager initializes, the Cache Manager uses its contents as the basis for a list of local interfaces. Otherwise, the Cache Manager uses the list of interfaces configured with the operating system. It then removes from the list any addresses that appear in the <i>/etc/openafs/NetRestrict</i> file, if it exists. The Cache Manager records the resulting list in kernel memory. The first time it establishes a connection to a File Server, it registers the list with the File Server.</p>
<p>The File Server uses the addresses when it initiates a remote procedure call (RPC) to the Cache Manager (as opposed to responding to an RPC sent by the Cache Manager). There are two common circumstances in which the File Server initiates RPCs: when it breaks callbacks and when it pings the client machine to verify that the Cache Manager is still accessible.</p>
<p>The <i>NetInfo</i> file is in ASCII format. One of the machine's IP addresses appears on each line, in dotted decimal format. To match a network instead of an individual address, use a slash (&quot;/&quot;) followed a subnet length. The File Server initially uses the address that matches first in the list. The order of the remaining addresses is not significant: if an RPC to the first interface fails, the File Server simultaneously sends RPCs to all of the other interfaces in the list. Whichever interface replies first is the one to which the File Server then sends pings and RPCs to break callbacks.</p>
<p>To prohibit the Cache Manager absolutely from using one or more addresses, list them in the <i>NetRestrict</i> file. To display the addresses the Cache Manager is currently registering with File Servers, use the <b>fs</b> <b>getclientaddrs</b> command. To replace the current list of interfaces with a new one between reboots of the client machine, use the <b>fs</b> <b>setclientaddrs</b> command.</p> <h3>Server NetInfo</h3>
<p>The server <i>NetInfo</i> file, if present in the <i>/var/lib/openafs/local</i> directory, defines the following:</p>
<ul> <li>On a file server machine, the local interfaces that the File Server (<b>fileserver</b> process) can register in the Volume Location Database (VLDB) at initialization time.</li> <li>On a database server machine, the local interfaces that the Ubik database synchronization library uses when communicating with the database server processes running on other database server machines.</li>
</ul>
<p>If the <i>NetInfo</i> file exists when the File Server initializes, the File Server uses its contents as the basis for a list of interfaces to register in the VLDB. Otherwise, it uses the list of network interfaces configured with the operating system. It then removes from the list any addresses that appear in the <i>/var/lib/openafs/local/NetRestrict</i> file, if it exists. The File Server records the resulting list in the <i>/var/lib/openafs/local/sysid</i> file and registers the interfaces in the VLDB. The database server processes use a similar procedure when initializing, to determine which interfaces to use for communication with the peer processes on other database machines in the cell.</p>
<p>The <i>NetInfo</i> file is in ASCII format. One of the machine's IP addresses appears on each line, in dotted decimal format. To match a network instead of an individual address, use a slash (&quot;/&quot;) followed a subnet length. The order of the addresses is not significant.</p>
<p>Optionally, the File Server can be forced to use an IP address that does not belong to one of the server interfaces. To do this, add a line to the <i>NetInfo</i> file with the IP address prefixed with &quot;f&quot; and a space. This is useful when the File Server is on the internal side of a NAT firewall.</p>
<p>To display the File Server interface addresses registered in the VLDB, use the <b>vos listaddrs</b> command.</p> <h2>EXAMPLES</h2>
<p>If the File Server is on the internal side of a NAT firewall, where it serves internal clients using the IP address 192.168.1.123 and external clients using the IP address 10.1.1.321, then the <i>NetInfo</i> file should contain the following:</p>

<pre>   192.168.1.123
   f 10.1.1.321
</pre> <h2>SEE ALSO</h2>
<p><b>NetRestrict</b>(5), <b>sysid</b>(5), <b>vldb.DB0</b>(5), <b>fileserver</b>(8), <b>fs_getclientaddrs</b>(1), <b>fs_setclientaddrs</b>(1), <b>vos_listaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
