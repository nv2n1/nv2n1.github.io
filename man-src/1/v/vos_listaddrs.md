---
title: "vos_listaddrs(1)"
name: "vos_listaddrs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_listaddrs/"
description: "vos_listaddrs – Displays all VLDB server entries"
---

<p>vos_listaddrs – Displays all VLDB server entries</p> <h2>SYNOPSIS</h2>
<p>vos listaddrs [-uuid &lt;uuid of server&gt;] [-host &lt;address of host&gt;] [-printuuid] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos lista [-u &lt;uuid of server&gt;] &gt;&gt;&gt; [-h &lt;address of host&gt;] [-p] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-he]</p><h2>DESCRIPTION</h2>
<p>The <b>vos listaddrs</b> command displays all of the server entries from the Volume Location Database (VLDB). An entry is created as the File Server initializes and registers the contents of its <i>/var/lib/openafs/local/sysid</i> file in the VLDB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-host</b> &lt;<i>address of host</i>&gt;</dt> 
<dd>Rather than displaying all the server entries, display only server entries for the specified host. This will show all multihomed addresses registered by that File Server in the VLDB.</dd> 
<dt><b>-uuid</b> &lt;<i>uuid of server</i>&gt;</dt> 
<dd>Rather than displaying all the server entries, display only server entries for the File Server with the specified UUID. This will show all multihomed addresses registered by that File Server in the VLDB and also allows mapping a File Server UUID to its address.</dd> 
<dt><b>-printuuid</b></dt> 
<dd>Prints the UUID of server entries in addition to the registered addresses. The <b>-printuuid</b> option is available in OpenAFS versions 1.4.5 or later and 1.5.8 or later.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>vos</b> command interpreter presents it to the Volume Server and Volume Location Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument or <b>-noauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Produces on the standard output stream a detailed trace of the command's execution. If this argument is omitted, only warnings and error messages appear.</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Encrypts the command so that the operation's results are not transmitted across the network in clear text. This option is available in OpenAFS versions 1.4.11 or later and 1.5.60 or later.</dd> 
<dt><b>-noresolve</b></dt> 
<dd>Shows all servers as IP addresses instead of the DNS name. This is very useful when the server address is registered as 127.0.0.1 or when dealing with multi-homed servers. This option is available in OpenAFS versions 1.4.8 or later and 1.5.35 or later.</dd> 
<dt><b>-config</b> &lt;<i>configuration directory</i>&gt;</dt> 
<dd>Set the location of the configuration directory to be used. This defaults to <i>/etc/openafs</i>, except if <b>-localauth</b> is specified, in which case the default is <i>/etc/openafs/server</i>. This option allows the use of alternative configuration locations for testing purposes.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays all server entries from the VLDB, each on its own line. If a file server machine is multihomed, all of its registered addresses appear on the line. The first one is the one reported as a volume's site in the output from the <b>vos examine</b> and <b>vos listvldb</b> commands.</p>
<p>The VLDB records IP addresses, and the command interpreter has the local name service (either a process like the Domain Name Service or a local host table) translate them to hostnames before displaying them. If an IP address appears in the output, it is not possible to translate it.</p>
<p>The existence of an entry does not necessarily indicate that the machine that is still an active file server machine. To remove obsolete server entries, use the <b>vos changeaddr</b> command with the <b>-remove</b> argument.</p> <h2>EXAMPLES</h2>
<p>The following command displays the VLDB server entries in the Example Corporation cell:</p>

<pre>   % vos listaddrs
   sv5.example.com
   sv1.example.com
   sv2.example.com  afs2.example.com
   sv6.example.com
</pre>
<p>The following command displays the VLDB server entry and UUID for host sv5.example.com in the Example Corporation cell:</p>

<pre>   % vos listaddrs -p -ho sv5.example.com
   UUID: 000c5aff-8246-1699-96-c4-437b5a45aa77
   sv5.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_uuid</b>(1), <b>sysid</b>(5), <b>vos</b>(1), <b>vos_examine</b>(1), <b>vos_listvldb</b>(1), <b>vos_setaddrs</b>(1), <b>vos_remaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
