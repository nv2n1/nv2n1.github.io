---
title: "fs_getclientaddrs(1)"
name: "fs_getclientaddrs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getclientaddrs/"
description: "fs_getclientaddrs – Displays the client interfaces to register"
---

<p>fs_getclientaddrs – Displays the client interfaces to register</p> <h2>SYNOPSIS</h2>
<p>fs getclientaddrs [-help]</p><p>fs gc [-h]</p><p>fs getcl [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs getclientaddrs</b> command displays the IP addresses of the interfaces that the local Cache Manager registers with a File Server when first establishing a connection to it.</p>
<p>The File Server uses the addresses when it initiates a remote procedure call (RPC) to the Cache Manager (as opposed to responding to an RPC sent by the Cache Manager). There are two common circumstances in which the File Server initiates RPCs: when it breaks callbacks and when it pings the client machine to verify that the Cache Manager is still accessible.</p>
<p>If an RPC to that interface fails, the File Server simultaneously sends RPCs to all of the other interfaces in the list, to learn which of them are still available. Whichever interface replies first is the one to which the File Server then sends pings and RPCs to break callbacks.</p>
<p><b>fs_setclientaddrs</b>(1) explains how the Cache Manager constructs the list automatically in kernel memory as it initializes, and how to use that command to alter the kernel list after initialization.</p> <h2>CAUTIONS</h2>
<p>The File Server uses the list of interfaces displayed by this command only when selecting an alternative interface after a failed attempt to break a callback or ping the Cache Manager. When responding to the Cache Manager's request for file system data, the File Server replies to the interface which the Cache Manager used when sending the request. If the File Server's reply to a data request fails, the file server machine's network routing configuration determines which alternate network routes to the client machine are available for resending the reply.</p>
<p>The displayed list applies to all File Servers to which the Cache Manager connects in the future. It is not practical to register different sets of addresses with different File Servers, because it requires using the <b>fs</b> <b>setclientaddrs</b> command to change the list and then rebooting each relevant File Server immediately.</p>
<p>The displayed list is not necessarily governing the behavior of a given File Server, if an administrator has issued the <b>fs setclientaddrs</b> command since the Cache Manager first contacted that File Server. It determines only which addresses the Cache Manager registers when connecting to File Servers in the future.</p>
<p>The list of interfaces does not influence the Cache Manager's choice of interface when establishing a connection to a File Server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays the IP address of each interface that the Cache Manager is currently registering with File Server processes that it contacts, with one address per line. The File Server initially uses the first address for breaking callbacks and pinging the Cache Manager, but the ordering of the other interfaces is not meaningful.</p> <h2>EXAMPLES</h2>
<p>The following example displays the two interfaces that the Cache Manager is registering with File Servers.</p>

<pre>   % fs getclientaddrs
   192.12.105.68
   192.12.108.84
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fileserver</b>(8), <b>fs_setclientaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
