---
title: "vos_zap(1)"
name: "vos_zap"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_zap/"
description: "vos_zap – Removes a volume from its site without writing to the VLDB"
---

<p>vos_zap – Removes a volume from its site without writing to the VLDB</p> <h2>SYNOPSIS</h2>
<p>vos zap -server &lt;machine name&gt; -partition &lt;partition name&gt; -id &lt;volume ID&gt; [-force] [-backup] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos z -s &lt;machine name&gt; -p &lt;partition name&gt; -i &lt;volume ID&gt; [-f] [-b] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos zap</b> command removes the volume with the specified <i>volume ID</i> from the site defined by the <b>-server</b> and <b>-partition</b> arguments, without attempting to change the corresponding Volume Location Database (VLDB) entry. If removing the volume can possibly result in incorrect data in the VLDB, a warning message is displayed.</p>
<p>The <b>-force</b> flag removes a volume even if it cannot be &quot;attached&quot; (brought online), which can happen either because the volume is extremely damaged or because the Salvager functioned abnormally. Without this flag, this command cannot remove volumes that are not attachable. See also &quot;CAUTIONS&quot;.</p>
<p>To remove the specified read/write volume's backup version at the same time, include the <b>-backup</b> flag.</p> <h2>CAUTIONS</h2>
<p>Do not use this command as the standard way to remove a volume, as it is likely to put the VLDB out of sync with the volumes on servers. Use the <b>vos remove</b> command instead.</p>
<p>This command is useful in situations where it is important to delete the volume, but for some reason the VLDB is unreachable -- for example, because the Volume Location Server is unavailable. The issuer can remove the VLDB entry later with the <b>vos remove</b> or <b>vos delentry</b> command, or it is removed automatically when the <b>vos syncserv</b> and <b>vos syncvldb</b> commands run.</p>
<p>To remove a read-only site defined in the VLDB by mistake, before a copy actually exists at the site, use the <b>vos remsite</b> command. To remove an entire VLDB entry without affecting volumes at their sites, use the <b>vos</b> <b>delentry</b> command.</p>
<p>Do not use the <b>-force</b> flag if the volume is online, but only when attempts to remove the volume with the <b>vos remove</b> or the <b>vos zap</b> command have failed, or the volume definitely cannot be attached. After using the <b>-force</b> flag, make sure that the volume's VLDB entry is also removed (issue the <b>vos delentry</b> command if necessary).</p>
<p>Adding the <b>-force</b> flag makes the command take considerably longer -- about as long as a salvage of the relevant partition -- since the Volume Server examines all inodes on the partition for traces of the volume.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine from which to remove the volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) from which to remove the volume. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-id</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the volume ID number of the volume to remove, which can be of any of the three types. The volume name is not acceptable.</dd> 
<dt><b>-force</b></dt> 
<dd>Removes the volume even though it cannot be attached (brought online). Use only after the failure of previous attempts to remove the volume by using the <b>vos remove</b> command or the <b>vos zap</b> command without this flag.</dd> 
<dt><b>-backup</b></dt> 
<dd>Removes the backup version of the read/write volume specified by the <b>-id</b> argument. Do not use this flag if the <b>-id</b> argument identifies a read-only or backup volume.</dd> 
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
<p>The following example removes the volume with volume ID 536870988 from the <i>/vicepf</i> partition of the file server machine &quot;fs6.example.com&quot;, without noting the change in the VLDB.</p>

<pre>   % vos zap -server fs6.example.com -partition f -id 536870988
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_delentry</b>(1), <b>vos_remove</b>(1), <b>vos_remsite</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
