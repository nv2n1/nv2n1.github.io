---
title: "vos_syncvldb(1)"
name: "vos_syncvldb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_syncvldb/"
description: "vos_syncvldb – Verifies VLDB entries for volumes residing at specified site"
---

<p>vos_syncvldb – Verifies VLDB entries for volumes residing at specified site</p> <h2>SYNOPSIS</h2>
<p>vos syncvldb [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] [-volume &lt;volume name or ID&gt;] [-dryrun] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos syncv [-s &lt;machine name&gt;] [-p &lt;partition name&gt;] [-vo &lt;volume name or ID&gt;] [-d] [-c &lt;cell name&gt;] [-noa] [-l] [-ve] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos syncvldb</b> command verifies that the status of the volumes housed either on all partitions on the file server machine specified by the <b>-server</b> argument, or on the single partition specified by the <b>-server</b> and <b>-partition</b> arguments, is recorded correctly in the VLDB. If the <b>-volume</b> argument is included to indicate a single volume, the command compares only its status on the file server machine with its VLDB entry.</p>
<p>If the <b>-volume</b> argument is not included, the command interpreter obtains from the Volume Server a list of the volumes that reside on each partition, then changes information in the VLDB as necessary to reflect their state on the partition. For example, it creates or updates a VLDB entry when it finds a volume for which the VLDB entry is missing or incomplete. However, if there is already a VLDB entry that defines a different location for the volume, or there are irreconcilable conflicts with other VLDB entries, it instead writes a message about the conflict to the standard error stream. The command never removes volumes from the file server machine.</p>
<p>To achieve complete VLDB consistency, run this command on all file server machines in the cell, and then run the <b>vos syncserv</b> command on all file server machines in the cell.</p>
<p>Using the <b>-volume</b> argument basically combines the effects of this command with those of the <b>vos syncserv</b> command, for a single volume. The command not only verifies that the VLDB entry is correct for the specified volume type (read/write, backup, or read-only), but also checks that any related volume types mentioned in the VLDB entry actually exist at the site listed in the entry. It is not necessary to provide the <b>-server</b> argument (and optionally, <b>-partition</b> argument); if one or both is provided, the results are reliable only if they specify the actual location of the volume indicated by the <b>-volume</b> argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine housing the volumes for which to verify VLDB entries. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition housing the volumes for which to verify VLDB entries. Provide the <b>-server</b> argument along with this one. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-volume</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies the name or volume ID number of a single volume for which to verify the VLDB entry. This argument can be combined with the <b>-server</b> (and optionally, the <b>-partition</b>) argument.</dd> 
<dt><b>-dryrun</b></dt> 
<dd>Show the actions which would be taken, but do not make changes.</dd> 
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
<p>The following example command verifies the VLDB entry for each volume stored on the file server machine &quot;fs4.example.com&quot;.</p>

<pre>   % vos syncvldb fs4.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_syncserv</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
