---
title: "fs_setclientaddrs(1)"
name: "fs_setclientaddrs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setclientaddrs/"
description: "fs_setclientaddrs – Sets the client interfaces to register with the File Server"
---

<p>fs_setclientaddrs – Sets the client interfaces to register with the File Server</p> <h2>SYNOPSIS</h2>
<p>fs setclientaddrs [-address &lt;client network interfaces&gt;+] [-help]</p><p>fs setcl [-a &lt;client network interfaces&gt;+] [-h]</p><p>fs sc [-a &lt;client network interfaces&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs setclientaddrs</b> command defines the IP addresses of the interfaces that the local Cache Manager registers with a File Server when first establishing a connection to it.</p>
<p>The File Server uses the addresses when it initiates a remote procedure call (RPC) to the Cache Manager (as opposed to responding to an RPC sent by the Cache Manager). There are two common circumstances in which the File Server initiates RPCs: when it breaks callbacks and when it pings the client machine to verify that the Cache Manager is still accessible.</p>
<p>The list of interfaces specified with this command replaces the list that the Cache Manager constructs and records in kernel memory as it initializes. At that time, if the file <i>/etc/openafs/NetInfo</i> exists on the client machine's local disk, the Cache Manager uses its contents as the basis for the list of interfaces addresses. If the file does not exist, the Cache Manager instead uses the network interfaces configured with the operating system. It then removes from the list any address included in the local <i>/etc/openafs/NetRestrict</i> file. It records the final list in kernel memory. (An administrator must create the <i>NetInfo</i> and <i>NetRestrict</i> files; there are no default versions of them.)</p>
<p>If an RPC to that interface fails, the File Server simultaneously sends RPCs to all of the other interfaces in the list, to learn which of them are still available. Whichever interface replies first is the one to which the File Server then sends pings and RPCs to break callbacks.</p>
<p>To list the interfaces that the Cache Manager is currently registering with File Servers, use the <b>fs getclientaddrs</b> command.</p> <h2>CAUTIONS</h2>
<p>The list specified with this command persists in kernel memory only until the client machine reboots. To preserve it across reboots, either list the interfaces in the local <i>/etc/openafs/NetInfo</i> file, or place the appropriate <b>fs setclientaddrs</b> command in the machine's AFS initialization script.</p>
<p>Changes made with this command do not propagate automatically to File Servers to which the Cache Manager has already established a connection. To force such File Servers to use the revised list, either reboot each file server machine, or change the <i>NetInfo</i> file and reboot the client machine.</p>
<p>The fs command interpreter verifies that each of the addresses specified as a value for the <b>-address</b> argument is actually configured with the operating system on the client machine. If it is not, the command fails with an error message that marks the address as a &quot;Nonexistent interface&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-address</b> &lt;<i>client network interfaces</i>&gt;+</dt> 
<dd>Specifies each IP address to place in the list of interfaces, in dotted decimal format. Hostnames are not acceptable. Separate each address with one or more spaces.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The message</p>

<pre>   Adding &lt;interface&gt;
</pre>
<p>confirms that each new interface was added to the Cache Manager's list. The address appears in hexadecimal format to match the notation used in the File Server log, <i>/var/log/openafs/FileLog</i>.</p> <h2>EXAMPLES</h2>
<p>The following example sets the two interfaces that the Cache Manager registers with File Servers.</p>

<pre>   % fs setclientaddrs 191.255.105.68 191.255.108.84
   Adding 0xbfff6944
   Adding 0xbfff6c54
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>NetInfo</b>(5), <b>NetRestrict</b>(5), <b>fileserver</b>(8), <b>fs_getclientaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
