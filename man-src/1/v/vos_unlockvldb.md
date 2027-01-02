---
title: "vos_unlockvldb(1)"
name: "vos_unlockvldb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_unlockvldb/"
description: "vos_unlockvldb – Unlocks several locked VLDB entries"
---

<p>vos_unlockvldb – Unlocks several locked VLDB entries</p> <h2>SYNOPSIS</h2>
<p>vos unlockvldb [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos unlockv [-s &lt;machine name&gt;] [-p &lt;partition name&gt;] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos unlockvldb</b> command releases the lock on the Volume Location Database (VLDB) entries indicated by the combination of arguments provided:</p>
<ul> <li>To unlock all entries in the VLDB, provide no arguments.</li> <li>To unlock all entries that mention a file server machine in a site definition, provide its name with the <b>-server</b> argument.</li> <li>To unlock all entries that mention a partition on any file server machine in a site definition, provide the partition name with the <b>-partition</b> argument.</li> <li>To unlock all entries that mention a specific site, provide both the <b>-server</b> and <b>-partition</b> arguments.</li>
</ul>
<p>To unlock a single volume, use the <b>vos unlock</b> command instead.</p> <h2>CAUTIONS</h2>
<p>Do not use this command under normal circumstances.</p>
<p>It is useful if VLDB entries for volumes at a certain site are locked but there is no reason to suspect inconsistency within the volume or between it and the VLDB. Note that it is possible to list information from locked VLDB entries, even though they cannot be manipulated in other ways.</p>
<p>The <b>vos lock</b> command locks a VLDB entry so that no one else can perform an action that requires writing the VLDB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine for which to unlock VLDB entries. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) for which to unlock VLDB entries. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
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
<p>The following command unlocks all locked entries in the VLDB.</p>

<pre>   % vos unlockvldb
</pre>
<p>The following command unlocks all locked VLDB entries that mention the <i>/vicepa</i> partition in a site definition.</p>

<pre>   % vos unlockvldb -partition a
</pre>
<p>The following command unlocks all locked VLDB entries that refer to volumes on the <i>/vicepc</i> partition of the file server machine &quot;fs3.example.com&quot;.</p>

<pre>   % vos unlockvldb -server fs3.example.com -partition c
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_lock</b>(1), <b>vos_unlock</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
