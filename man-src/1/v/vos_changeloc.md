---
title: "vos_changeloc(1)"
name: "vos_changeloc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_changeloc/"
description: "vos_changeloc – Change a volume's entry in the VLDB"
---

<p>vos_changeloc – Change a volume's entry in the VLDB</p> <h2>SYNOPSIS</h2>
<p>vos changeloc [-server] &lt;new server name&gt; [-partition] &lt;new partition location&gt; [-id] &lt;volume name or ID&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos changel [-s] &lt;new server name&gt; [-p] &lt;new partition location&gt; [-i] &lt;volume name or ID&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos changeloc</b> command changes the location of a volume in the Volume Location Database (VLDB) without needing to contact the original file server on which the volume was hosted. This is useful when a file server has gone down permanently and the data that was stored on that server has been moved to a new file server with a different name and IP address (perhaps by mounting the same /vicepX partitions on a different host). After moving the data and running <b>vos changeloc</b>, run <b>vos</b> <b>syncvldb</b> and then <b>vos syncserv</b> against the new server to ensure full synchronization of the VLDB with the file server.</p>
<p>In essence, <b>vos changeloc</b> performs the same operations on the VLDB as <b>vos move</b>, but it does NOT move the data from one server's file system to another.</p> <h2>CAUTIONS</h2>
<p>Using <b>vos changeloc</b> changes the VLDB without modifying the file server data, so it inherently causes the VLDB to be out of sync with the data on the servers. It should only be used when recovering from server failure. If the servers are on-line, <b>vos move</b> should be used instead. It is highly recommended that <b>vos syncvldb</b> and <b>vos syncserv</b> be run after using the <b>vos changeloc</b> command to ensure properly synchronization of the VLDB with the file servers.</p> <h2>OPTIONS</h2>
<p><b>vos changeloc</b> takes the following options:</p>
<dl> 
<dt><b>-server</b> &lt;<i>new server name</i>&gt;</dt> 
<dd>Specifies the new server where the VLDB should believe the volume resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Specifies the partition where the VLDB should believe the volume resides. Provide the <b>-server</b> argument along with this one. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies the name or volume ID number on which to operate.</dd> 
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
<p><b>vos changeloc</b> shows a brief message upon completion:</p>

<pre>   Changed location to server2 /vicepa for volume user.jdoe
</pre> <h2>EXAMPLES</h2>
<p>The following command changes the location of the &quot;user.jdoe&quot; volume to be <i>/vicepa</i> on the file server machine &quot;server2&quot; while being verbose:</p>

<pre>   % vos changeloc server2 a user.jdoe -verbose
    done
   Changed location to server2 /vicepa for volume user.jdoe
</pre>
<p>The following command changes the location of the &quot;user.jdoe&quot; volume to be <i>/vicepa</i> on &quot;server1&quot; without being verbose:</p>

<pre>   % vos changeloc server1 a user.jdoe
   Changed location to server1 /vicepa for volume user.jdoe
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_move</b>(1), <b>vos_syncserv</b>(1), <b>vos_syncvldb</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
