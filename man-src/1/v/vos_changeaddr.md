---
title: "vos_changeaddr(1)"
name: "vos_changeaddr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_changeaddr/"
description: "vos_changeaddr – Changes or removes a file server machine's entry in the VLDB"
---

<p>vos_changeaddr – Changes or removes a file server machine's entry in the VLDB</p> <h2>SYNOPSIS</h2>
<p>vos changeaddr -oldaddr &lt;original IP address&gt; [-newaddr &lt;new IP address&gt;] [-remove] [-force] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos changea -o &lt;original IP address&gt; [-ne &lt;new IP address&gt;] [-r] [-f] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos changeaddr</b> command removes a server entry from the Volume Location Database (VLDB) when the <b>-remove</b> flag is combined with the <b>-oldaddr</b> argument. There must be no VLDB entries that list the machine as a site for any version of a volume (if necessary, use the <b>vos move</b> or <b>vos remove</b> command to move or remove volumes). It is appropriate to remove a VLDB server entry when removing the corresponding file server machine from service.</p>
<p>To display all VLDB server entries, use the <b>vos listaddrs</b> command.</p> <h2>CAUTIONS</h2>
<p>Combining the command's <b>-oldaddr</b> and <b>-newaddr</b> arguments is no longer the appropriate way to change the IP address registered for a file server machine. Furthermore, if a machine is multihomed and its server entry includes several addresses, then the address specified with the <b>-newaddr</b> argument replaces all of the addresses currently listed in the server entry that includes the address specified by the <b>-oldaddr</b> argument. This effectively makes the machine single-homed with respect to AFS operations, which is probably not the desired result.</p>
<p>The recommended method for changing the IP addresses in a server entry is instead to restart the &quot;fs&quot; process group (which includes the File Server) after using the utilities provided by the operating system to reconfigure the machine's network interfaces. For a description of how the File Server constructs and registers a list of its network interfaces in the VLDB, see <b>sysid</b>(5).</p>
<p>If, counter to recommended usage, the command is used to change the IP address in a server entry, it does not also change the names of machine entries in the Protection Database. Operations fail when they refer to a protection group that has an obsolete IP address in it. Use the <b>pts</b> <b>rename</b> command to change the names of machine entries that correspond to the addresses changed with this command. Changing the address of a database server machine also requires updating the client and server versions of the <i>CellServDB</i> file on every machine.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-oldaddr</b> &lt;<i>original IP address</i>&gt;</dt> 
<dd>Specifies the IP address currently registered for the file server machine in the VLDB server entry. If there are multiple addresses registered for a multihomed machine, use any of them to identify the server entry.</dd> 
<dt><b>-newaddr</b> &lt;<i>new IP address</i>&gt;</dt> 
<dd>Specifies the new IP address that replaces all currently registered addresses. <p>Unless the <b>-force</b> option is given, <b>vos changeaddr</b> will refuse to change addresses when the address given in <b>-oldaddr</b> is registered with a multihomed server entry in the VLDB. See &quot;CAUTIONS&quot;.</p> </dd> 
<dt><b>-remove</b></dt> 
<dd>Removes from the VLDB the server entry that includes the address specified by the <b>-oldaddr</b> argument.</dd> 
<dt><b>-force</b></dt> 
<dd>Overrides the multihomed server entry check when the <b>-oldaddr</b> and <b>-newaddr</b> options are combined. The <b>-force</b> flag is provided for historical compatibility and is not recommended.</dd> 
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
<p>The following command removes the VLDB server entry that includes the IP address 192.12.107.214.</p>

<pre>   % vos changeaddr -oldaddr 192.12.107.214 -remove
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>Issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-oldaddr</b> argument and on each database server machine.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>UserList</b>(5), <b>sysid</b>(5), <b>fileserver</b>(8), <b>pts_rename</b>(1), <b>vos</b>(1), <b>vos_listaddrs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
