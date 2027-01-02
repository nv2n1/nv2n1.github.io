---
title: "NetRestrict(5)"
name: "netrestrict"
section: "5"
letter: "n"
url: "/docs/linux/man/5-netrestrict/"
description: "NetRestrict – Defines interfaces not to register with AFS servers"
---

<p>NetRestrict – Defines interfaces not to register with AFS servers</p> <h2>DESCRIPTION</h2>
<p>There are two <i>NetRestrict</i> files, one for an AFS client and one for an AFS File Server or database server. The AFS client <i>NetRestrict</i> file specifies the IP addresses that the client should not register with the File Servers it connects to. The server <i>NetRestrict</i> file specifies what interfaces should not be registered with AFS Database Servers or used to talk to other database servers.</p> <h3>FORMAT</h3>
<p>The <i>NetRestrict</i> file is in ASCII format. One IP address appears on each line, in dotted decimal format. To specify a network instead, use a slash (&quot;/&quot;) followed by a subnet length. The order of the addresses is not significant.</p> <h3>Client NetRestrict</h3>
<p>The <i>NetRestrict</i> file, if present in a client machine's <i>/etc/openafs</i> directory, defines the IP addresses of the interfaces that the local Cache Manager does not register with a File Server when first establishing a connection to it. For an explanation of how the File Server uses the registered interfaces, see <b>NetInfo</b>(5).</p>
<p>As it initializes, the Cache Manager constructs a list of interfaces to register, from the <i>/etc/openafs/NetInfo</i> file if it exists, or from the list of interfaces configured with the operating system otherwise. The Cache Manager then removes from the list any addresses that appear in the <i>NetRestrict</i> file, if it exists. The Cache Manager records the resulting list in kernel memory.</p>
<p>To display the addresses the Cache Manager is currently registering with File Servers, use the <b>fs getclientaddrs</b> command.</p> <h3>Server NetRestrict</h3>
<p>The <i>NetRestrict</i> file, if present in the <i>/var/lib/openafs/local</i> directory, defines the following:</p>
<ul> <li>On a file server machine, the local interfaces that the File Server (<b>fileserver</b> process) does not register in the Volume Location Database (VLDB) at initialization time.</li> <li>On a database server machine, the local interfaces that the Ubik synchronization library does not use when communicating with the database server processes running on other database server machines.</li>
</ul>
<p>As it initializes, the File Server constructs a list of interfaces to register, from the <i>/var/lib/openafs/local/NetInfo</i> file if it exists, or from the list of interfaces configured with the operating system otherwise. The File Server then removes from the list any addresses that appear in the <i>NetRestrict</i> file, if it exists. The File Server records the resulting list in the <i>/var/lib/openafs/local/sysid</i> file and registers the interfaces in the VLDB. The database server processes use a similar procedure when initializing, to determine which interfaces to use for communication with the peer processes on other database machines in the cell.</p>
<p>To display the File Server interface addresses registered in the VLDB, use the <b>vos listaddrs</b> command.</p> <h2>EXAMPLES</h2>
<p>If the File Server should not use the IP address 192.168.1.1 on one of its private interfaces, then the <i>NetRestrict</i> file should contain the following:</p>

<pre>   196.168.1.1
</pre>
<p>In order to prevent the usage of any 192.168/16 addresses on its local interfaces, the <i>NetRestrict</i> file should contain:</p>

<pre>   196.168.0.0/16
</pre> <h2>SEE ALSO</h2>
<p><b>NetInfo</b>(5), <b>sysid</b>(5), <b>vldb.DB0</b>(5), <b>fileserver</b>(8), <b>fs_getclientaddrs</b>(1) <b>vos_listaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
