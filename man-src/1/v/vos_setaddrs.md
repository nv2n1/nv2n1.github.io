---
title: "vos_setaddrs(1)"
name: "vos_setaddrs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_setaddrs/"
description: "vos_setaddrs – Set new addresses for a file server's entry in the VLDB"
---

<p>vos_setaddrs – Set new addresses for a file server's entry in the VLDB</p> <h2>SYNOPSIS</h2>
<p>vos setaddrs -uuid &lt;UUID of server&gt; -host &lt;IP address&gt;+ [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos seta -u &lt;UUID of server&gt; -ho &lt;IP address&gt;+ [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos setaddrs</b> command sets the IP addresses for a server entry in the Volume Location Database (VLDB). Specify one or several IP addresses. All existing addresses in the VLDB server entry are replaced with the new addresses given on the command line.</p>
<p>To find the UUID for a server entry, use the &quot;vos listaddrs -printuuid&quot; command to display all VLDB server entries with their UUIDs.</p> <h2>CAUTIONS</h2>
<p>Normally, the best way to change the registered addresses for a server entry is to restart the File Server process after changing the network configuration for that server and possibly the <i>NetInfo</i> and <i>NetRestrict</i> files for that server. See <b>NetInfo</b>(5) and <b>NetRestrict</b>(5) for more information about configuring the File Server to register the correct set of addresses. This command can be used to change the registered addresses without restarting the File Server, but the next time the File Server is restarted, it will register all of its known addresses again. You should therefore always ensure that the File Server configuration is correct for whenever it is next restarted before using this command.</p>
<p>Setting the wrong addresses will make the volumes on that file server unreachable from AFS clients.</p>
<p>This command was introduced in OpenAFS 1.5.74, but can be used with any version of the Volume Location Server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-uuid</b> &lt;<i>UUID of server</i>&gt;</dt> 
<dd>The unique ID as provided by the &quot;vos listaddrs -printuuid&quot; command.</dd> 
<dt><b>-host</b> &lt;<i>IP address</i>&gt;+</dt> 
<dd>The new list of IP addresses for the File Server.</dd> 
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
</dl> <h2>EXAMPLES</h2>
<p>The following command sets addresses 192.12.107.214 and 10.47.11.17 for the UUID 008f157e-bad0-157c-0ffee-357c4d1faa77</p>

<pre>   % vos setaddrs -uuid 008f157e-bad0-157c-0ffee-357c4d1faa77 \
       -host 192.12.107.214 -host 10.47.11.17 -verbose
   vos: Changed UUID with addresses:
   UUID: 008f157e-bad0-157c-0ffee-357c4d1faa77
   192.12.107.214
   10.47.11.17
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on each database server machine.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>NetInfo</b>(5), <b>NetRestrict</b>(5), <b>UserList</b>(5), <b>sysid</b>(5), <b>fileserver</b>(8), <b>vos</b>(1), <b>vos_listaddrs</b>(1), <b>vos_remaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>KTH 2010. All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0.</p>
