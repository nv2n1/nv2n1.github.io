---
title: "vlserver(8)"
name: "vlserver"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vlserver/"
description: "vlserver – Initializes the Volume Location Server"
---

<p>vlserver – Initializes the Volume Location Server</p> <h2>SYNOPSIS</h2>
<pre><code>vlserver [-noauth] [-smallmem]
[-p &lt;number of threads&gt;] [-nojumbo]
[-jumbo] [-rxbind]
[-d &lt;debug level&gt;]
[-rxmaxmtu &lt;bytes&gt;]
[-trace &lt;trace file&gt;]
[-allow-dotted-principals]
[-database | -db &lt;database path&gt;]
[-logfile &lt;log file&gt;]
[-transarc-logs]
[-config &lt;configuration path&gt;]
[-syslog[=&lt;facility&gt;]&gt;]
[-enable_peer_stats] [-enable_process_stats]
[-auditlog &lt;log path&gt;]
[-audit-interface (file | sysvmq)]
[-restricted_query (anyuser | admin)]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vlserver</b> command initializes the Volume Location (VL) Server, which runs on every database server machine. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The <b>vlserver</b> command is not normally issued at the command shell prompt but rather placed into a file server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a database server machine as the local superuser &quot;root&quot;.</p>
<p>As it initializes, the VL Server process creates the two files that constitute the Volume Location Database (VLDB), <i>vldb.DB0</i> and <i>vldb.DBSYS1</i>, in the <i>/var/lib/openafs/db</i> directory if they do not already exist. Use the commands in the <b>vos</b> suite to administer the database.</p>
<p>The VL Server maintains the record of volume locations in the Volume Location Database (VLDB). When the Cache Manager fills a file request from an application program, it first contacts the VL Server to learn which file server machine currently houses the volume that contains the file. The Cache Manager then requests the file from the File Server process running on that file server machine.</p>
<p>The VL Server records a trace of its activity in the <i>/var/log/openafs/VLLog</i> file. Use the <b>bos getlog</b> command to display the contents of the file. By default, it records on a minimal number of messages. For instructions on increasing the amount of logging, see <b>VLLog</b>(5).</p>
<p>By default, the VL Server runs nine lightweight processes (LWPs). To change the number, use the <b>-p</b> argument.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> &lt;<i>debug level</i>&gt;</dt> 
<dd>Sets the detail level for the debugging trace written to the <i>/var/log/openafs/VLLog</i> file. Provide one of the following values, each of which produces an increasingly detailed trace: 0, 1, 5, 25, and 125.</dd> 
<dt><b>-p</b> &lt;<i>number of threads</i>&gt;</dt> 
<dd>Sets the number of server lightweight processes (LWPs or pthreads) to run. Provide an integer between 3 and 64. The default is 9.</dd> 
<dt><b>-jumbo</b></dt> 
<dd>Allows the server to send and receive jumbograms. A jumbogram is a large-size packet composed of 2 to 4 normal Rx data packets that share the same header. The VL Server does not use jumbograms by default, as some routers are not capable of properly breaking the jumbogram into smaller packets and reassembling them.</dd> 
<dt><b>-nojumbo</b></dt> 
<dd>Deprecated; Jumbograms are disabled by default.</dd> 
<dt><b>-enable_peer_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. For each connection with a specific UDP port on another machine, a separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-enable_process_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. A separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received, aggregated over all connections to other machines. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-allow-dotted-principals</b></dt> 
<dd>By default, the RXKAD security layer will disallow access by Kerberos principals with a dot in the first component of their name. This is to avoid the confusion where principals user/admin and user.admin are both mapped to the user.admin PTS entry. Sites whose Kerberos realms don't have these collisions between principal names may disable this check by starting the server with this option.</dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> (file | sysvmq)</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. (If not specified, the Rx socket will listen on all interfaces.)</dd> 
<dt><b>-syslog</b>[=&lt;<i>syslog facility</i>&gt;]</dt> 
<dd>Specifies that logging output should go to syslog instead of the normal log file. <b>-syslog</b>=<i>FACILITY</i> can be used to specify to which facility the log message should be sent. Logging message sent to syslog are tagged with the string &quot;vlserver&quot;.</dd> 
<dt><b>-noauth</b></dt> 
<dd>Turns off all authorization checks, and allows all connecting users to act as administrators, even unauthenticated users. The use of this option is inherently insecure, and should only be used in controlled environments for experimental or debug purposes. See <b>NoAuth</b>(5).</dd> 
<dt><b>-smallmem</b></dt> 
<dd>Specifies that the vlserver should limit its memory usage during certain operations, and return an error to the calling client instead of allocating more memory. This option is only useful on systems where memory is severely limited, and should not be needed on any remotely modern system.</dd> 
<dt><b>-rxmaxmtu</b> &lt;<i>bytes</i>&gt;</dt> 
<dd>Sets the maximum transmission unit for the RX protocol.</dd> 
<dt><b>-trace</b> &lt;<i>trace file</i>&gt;</dt> 
<dd>Turns on low-level Rx packet tracing, and logs the trace information to the specified file. The trace file can be later dumped into a human-readable form with a tool called <b>dumptrace</b>. <p>It is not recommended to turn on this option during normal operation, since the detailed tracing may cause performance issues and use up a lot of disk space.</p> </dd> 
<dt><b>-logfile</b> &lt;<i>log file</i>&gt;</dt> 
<dd>Sets the file to use for server logging. If logfile is not specified, and no other logging options are supplied, this will be <i>/var/log/openafs/VLLog</i>. Note that this option is intended for debugging and testing purposes. Changing the location of the log file from the command line may result in undesirable interactions with tools such as <b>bos</b>.</dd> 
<dt><b>-transarc-logs</b></dt> 
<dd>Use Transarc style logging features. Rename the log file <i>/var/log/openafs/VLLog</i> to <i>/var/log/openafs/VLLog.old</i> when the VL Server is restarted. This option is provided for compatibility with older versions.</dd> 
<dt><b>-database</b> | <b>-db</b> &lt;<i>database path</i>&gt;</dt> 
<dd>Set the location of the database used by this program. This option is intended primarily for testing purposes.</dd> 
<dt><b>-config</b> &lt;<i>configuration directory</i>&gt;</dt> 
<dd>Set the location of the configuration directory used to configure this service. In a typical configuration this will be <i>/etc/openafs/server</i> - this option allows the use of alternative configuration locations for testing purposes.</dd> 
<dt><b>-restricted_query</b> (anyuser | admin)</dt> 
<dd>Restrict RPCs that query information about volumes to a specific group of users. Only the RPCs that are not used by cache managers will be restricted, since cache manager connections to the Volume Server are always unauthenticated. You can use &quot;admin&quot; to restrict to AFS administrators. The &quot;anyuser&quot; option doesn't restrict the RPCs and leaves it open for all users including unauthenticated users, this is the default.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following <b>bos create</b> command creates a vlserver process on the machine &quot;fs2.example.com&quot; that uses six lightweight processes. Type the command on a single line:</p>

<pre>   % bos create -server fs2.example.com -instance vlserver -type simple \
                -cmd &quot;/usr/lib/openafs/vlserver -p 6&quot;
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>VLLog</b>(5), <b>vldb.DB0</b>(5), <b>bos_create</b>(8), <b>bos_getlog</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
