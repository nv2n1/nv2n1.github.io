---
title: "vos_delentry(1)"
name: "vos_delentry"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_delentry/"
description: "vos_delentry – Removes a volume entry from the VLDB."
---

<p>vos_delentry – Removes a volume entry from the VLDB.</p> <h2>SYNOPSIS</h2>
<p>vos delentry [-id &lt;volume name or ID&gt;+] [-prefix &lt;prefix of volume whose VLDB entry is to be deleted&gt;] [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-dryrun] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos de [-i &lt;volume name or ID&gt;+] [-pr &lt;prefix of volume whose VLDB entry is to be deleted&gt;] [-s &lt;machine name&gt;] [-pa &lt;partition name&gt;] [-c &lt;cell name&gt;] [-noa] [-l] [-d] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos delentry</b> command removes the Volume Location Database (VLDB) entry for each specified volume. A specified volume can be any of the three types (read/write, read-only, or backup), but the entire entry is removed no matter which type is provided. The command has no effect on the actual volumes on file server machines, if they exist.</p>
<p>This command is useful if a volume removal operation did not update the VLDB (perhaps because the <b>vos zap</b> command was used), but the system administrator does not feel it is necessary to use the <b>vos syncserv</b> and <b>vos syncvldb</b> commands to synchronize an entire file server machine.</p>
<p>To remove the VLDB entry for a single volume, use the <b>-id</b> argument. To remove groups of volumes, combine the <b>-prefix</b>, <b>-server</b>, and <b>-partition</b> arguments. The following list describes how to remove the VLDB entry for the indicated group of volumes:</p>
<ul> <li>For every volume whose name begins with a certain character string (for example, &quot;sys.&quot; or &quot;user.&quot;): use the <b>-prefix</b> argument.</li> <li>Every volume for which the VLDB lists a site on a certain file server machine: specify the file server name with the <b>-server</b> argument.</li> <li>Every volume for which the VLDB lists a site on a partition of the same name (for instance, on the <i>/vicepa</i> partition on any file server machine): specify the partition name with the <b>-partition</b> argument.</li> <li>Every volume for which the VLDB lists a site one a specific partition of a file server machine: specify both the <b>-server</b> and <b>-partition</b> arguments.</li> <li>Every volume whose name begins with a certain prefix and for which the VLDB lists a site on a file server machine: combine the <b>-prefix</b> and <b>-server</b> arguments. Combine the <b>-prefix</b> argument with the <b>-partition</b> argument, or both the <b>-server</b> and <b>-partition</b> arguments, to remove a more specific group of volumes.</li>
</ul> <h2>CAUTIONS</h2>
<p>Do not use this command to remove a volume in normal circumstances; it does not remove a volume from the file server machine, and so is likely to make the VLDB inconsistent with state of the volumes on server machines. Use the <b>vos remove</b> command to remove both the volume and its VLDB entry.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;+</dt> 
<dd>Specifies the complete name or the volume ID number of each volume for which to remove the VLDB entry. The entire entry is removed, regardless of whether the read/write, read-only, or backup version is indicated. Provide this argument or some combination of the <b>-prefix</b>, <b>-server</b>, and <b>-partition</b> arguments.</dd> 
<dt><b>-prefix</b> &lt;<i>prefix of volume entry</i></dt> 
<dd>Specifies a character string of any length; the VLDB entry for a volume whose name begins with the string is removed. Include field separators (such as periods) if appropriate. Combine this argument with the <b>-server</b> argument, <b>-partition</b> argument, or both.</dd> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies a file server machine; if a volume's VLDB entry lists a site on the machine, the entry is removed. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1). <p>Combine this argument with the <b>-prefix</b> argument, the <b>-partition</b> argument, or both.</p> </dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies a partition; if a volume's VLDB entry lists a site on the partition, the entry is removed. Provide the partition's complete name with preceding slash (for example, <i>/vicepa</i>) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1). <p>Combine this argument with the <b>-prefix</b> argument, the <b>-server</b> argument, or both.</p> </dd> 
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
</dl> <h2>OUTPUT</h2>
<p>The following message confirms the success of the command by indicating how many VLDB entries were removed.</p>

<pre>   Deleted &lt;number&gt; VLDB entries
</pre> <h2>EXAMPLES</h2>
<p>The following command removes the VLDB entry for the volume &quot;user.temp&quot;.</p>

<pre>   % vos delentry user.temp
</pre>
<p>The following command removes the VLDB entry for every volume whose name begins with the string &quot;test&quot; and for which the VLDB lists a site on the file server machine &quot;fs3.example.com&quot;.</p>

<pre>   % vos delentry -prefix test -server fs3.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_remove</b>(1), <b>vos_syncserv</b>(1), <b>vos_syncvldb</b>(1), <b>vos_zap</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
