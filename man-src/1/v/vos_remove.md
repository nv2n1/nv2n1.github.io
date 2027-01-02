---
title: "vos_remove(1)"
name: "vos_remove"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_remove/"
description: "vos_remove – Removes a volume from a site"
---

<p>vos_remove – Removes a volume from a site</p> <h2>SYNOPSIS</h2>
<p>vos remove [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] -id &lt;volume name or ID&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos remo [-s &lt;machine name&gt;] [-p &lt;partition name&gt;] -i &lt;volume name or ID&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos remove</b> command removes the indicated volume from the partition on which it resides. The Volume Location Database (VLDB) record is altered appropriately, as described in the following paragraphs. Use this command to remove any of the three types of volumes; the effect depends on the type.</p>
<ul> <li>If the <b>-id</b> argument names the read/write volume (that is, specifies the volume's base name), both it and the associated backup volume are removed from the partition that houses them. The <b>-server</b> and <b>-partition</b> arguments are optional, because there can be only one read/write site. When the volume is removed, the site information is also removed from the VLDB entry. The read/write and backup volume ID numbers no longer appear in the output from the <b>vos listvldb</b> or <b>vos examine</b> commands, but they are preserved internally. Read-only sites, if any, are not affected, but cannot be changed unless a read/write site is again defined. The site count reported by the <b>vos examine</b> and <b>vos listvldb</b> commands as &quot;number of sites&quot; decrements by one. The entire VLDB entry is removed if there are no read-only sites.</li> <li>If the <b>-id</b> argument names a read-only volume, it is removed from the partition that houses it, and the corresponding site information is removed from the VLDB entry. The site count reported by the <b>vos examine</b> and <b>vos listvldb</b> commands as &quot;number of sites&quot; decrements by one for each volume you remove. If there is more than one read-only site, the <b>-server</b> argument (and optionally <b>-partition</b> argument) must be used to specify the site from which to remove the volume. If there is only one read-only site, the <b>-id</b> argument is sufficient; if there is also no read/write volume in this case, the entire VLDB entry is removed.</li> <li>If the <b>-id</b> argument names a backup volume, it is removed from the partition that houses it. The <b>-server</b> and <b>-partition</b> arguments are optional, because there can be only one backup site. The backup volume ID number no longer appears in the output from the <b>vos listvldb</b> command or in the corresponding portion of the output from the <b>vos examine</b> command, but is preserved internally.</li>
</ul>
<p>This command is the most appropriate one for removing volumes in almost all cases. Other commands that remove only volumes or only VLDB entries (such as the <b>vos delentry</b>, <b>vos remsite</b> and <b>vos zap</b> commands) by definition can put the volumes and VLDB out of sync. Use them only in the special circumstances mentioned on their reference pages. Like the <b>vos</b> <b>delentry</b> command, this command can remove a VLDB entry when no corresponding volumes exist on the file server machine. Like the <b>vos</b> <b>zap</b> command, this command can remove a volume that does not have a VLDB entry, as long as the volume is online, <b>-server</b> and <b>-partition</b> arguments are provided, and the <b>-id</b> argument specifies the volume's ID number.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine that houses the volume to remove. It is necessary only when the <b>-id</b> argument names a read-only volume that exists at multiple sites. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) that houses the volume to remove. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1). <p>Including this argument is necessary only when the <b>-id</b> argument names a read-only volume that exists at multiple sites. Provide the <b>-server</b> argument along with this one.</p> </dd> 
<dt><b>-id</b> &lt;<i>volume name or id</i>&gt;</dt> 
<dd>Identifies the volume to remove, either by its complete name or volume ID number. If identifying a read-only or backup volume by name, include the appropriate extension (&quot;.readonly&quot; or &quot;.backup&quot;).</dd> 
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
<p>The following example removes the read/write volume &quot;user.terry&quot; and its backup version, if any.</p>

<pre>   % vos remove  -id user.terry
</pre>
<p>The following example removes the read-only volume &quot;root.afs.readonly&quot; from one of its sites, the <i>/vicepa</i> partition on the file server machine &quot;fs1.example.com&quot;.</p>

<pre>   % vos remove fs1.example.com  a  root.afs.readonly
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_delentry</b>(1), <b>vos_remsite</b>(1), <b>vos_zap</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
