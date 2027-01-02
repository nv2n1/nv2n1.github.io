---
title: "davolserver(8)"
name: "davolserver"
section: "8"
letter: "d"
url: "/docs/linux/man/8-davolserver/"
description: "davolserver – Initializes the Volume Server component of the dafs process"
---

<p>davolserver – Initializes the Volume Server component of the dafs process</p> <h2>SYNOPSIS</h2>
<pre><code>volserver
[-log] [-p &lt;number of processes&gt;]
[-auditlog &lt;log path&gt;]
[-audit-interface (file | sysvmq)]
[-logfile &lt;log file] [-config &lt;configuration path&gt;]
[-udpsize &lt;size of socket buffer in bytes&gt;]
[-d &lt;debug level&gt;]
[-nojumbo] [-jumbo]
[-enable_peer_stats] [-enable_process_stats]
[-allow-dotted-principals] [-clear-vol-stats]
[-sync &lt;sync behavior&gt;]
[-rxmaxmtu &lt;bytes&gt;]
[-rxbind]
[-syslog[=&lt;FACILITY]]
[-transarc-logs]
[-sleep &lt;sleep time/run time&gt;]
[-restricted_query (anyuser | admin)]
[-s2scrypt (never | always | inherit)]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>davolserver</b> command initializes the Volume Server component of the &quot;dafs&quot; process. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The <b>davolserver</b> command is not normally issued at the command shell prompt but rather placed into a file server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a database server machine as the local superuser &quot;root&quot;.</p>
<p>The Volume Server records a trace of its activity in the <i>/var/log/openafs/VolserLog</i> file. Use the <b>bos getlog</b> command to display the contents of the file.</p>
<p>The Volume Server processes the <b>vos</b> commands that administrators use to create, delete, move, and replicate volumes, as well as prepare them for archiving to tape or other media.</p>
<p>By default, the VL Server runs nine lightweight processes (LWPs). To change the number, use the <b>-p</b> argument.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> &lt;<i>debug level</i>&gt;</dt> 
<dd>Sets the detail level for the debugging trace written to the <i>/var/log/openafs/VolserLog</i> file. Provide one of the following values, each of which produces an increasingly detailed trace: 0, 1, 5, 25, and 125.</dd> 
<dt><b>-log</b></dt> 
<dd>Records in the /var/log/openafs/VolserLog file the names of all users who successfully initiate a <b>vos</b> command. The Volume Server also records any file removals that result from issuing the <b>vos release</b> command with the <b>-f</b> flag.</dd> 
<dt><b>-transarc-logs</b></dt> 
<dd>Use Transarc style logging features. Rename the log file <i>/var/log/openafs/VolserLog</i> to <i>/var/log/openafs/VolserLog.old</i> when the volume server is restarted. This option is provided for compatibility with older versions.</dd> 
<dt><b>-p</b> &lt;<i>number of processes</i>&gt;</dt> 
<dd>Sets the number of server lightweight processes (LWPs) to run. Provide an integer between 4 and 16. The default is 9.</dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> (file | sysvmq)</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-udpsize</b> &lt;<i>size of socket buffer</i>&gt;</dt> 
<dd>Sets the size of the UDP buffer in bytes, which is 64 KB by default. Provide a positive integer, preferably larger than the default.</dd> 
<dt><b>-jumbo</b></dt> 
<dd>Allows the server to send and receive jumbograms. A jumbogram is a large-size packet composed of 2 to 4 normal Rx data packets that share the same header. The volserver does not use jumbograms by default, as some routers are not capable of properly breaking the jumbogram into smaller packets and reassembling them.</dd> 
<dt><b>-nojumbo</b></dt> 
<dd>Deprecated; jumbograms are disabled by default.</dd> 
<dt><b>-enable_peer_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. For each connection with a specific UDP port on another machine, a separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-enable_process_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. A separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received, aggregated over all connections to other machines. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-allow-dotted-principals</b></dt> 
<dd>By default, the RXKAD security layer will disallow access by Kerberos principals with a dot in the first component of their name. This is to avoid the confusion where principals user/admin and user.admin are both mapped to the user.admin PTS entry. Sites whose Kerberos realms don't have these collisions between principal names may disable this check by starting the server with this option.</dd> 
<dt><b>-clear-vol-stats</b></dt> 
<dd>Clear volume access statistics during volume restore and reclone operations. This includes clearing the volume access statistics of read-only volumes during a volume release. By default, volume access statistics are preserved during volume restore and reclone operations. <p>Volume access statistics were cleared by default in versions prior to OpenAFS 1.8.0. This flag is intended to provide compatible behaviour.</p> </dd> 
<dt><b>-sync</b> &lt;<i>sync behavior</i>&gt;</dt> 
<dd>This is the same as the <b>-sync</b> option in <b>fileserver</b>(8). See <b>fileserver</b>(8).</dd> 
<dt><b>-logfile</b> &lt;<i>log file</i>&gt;</dt> 
<dd>Sets the file to use for server logging. If logfile is not specified and no other logging options are supplied, this will be <i>/var/log/openafs/VolserLog</i>. Note that this option is intended for debugging and testing purposes. Changing the location of the log file from the command line may result in undesirable interactions with tools such as <b>bos</b>.</dd> 
<dt><b>-config</b> &lt;<i>configuration directory</i>&gt;</dt> 
<dd>Set the location of the configuration directory used to configure this service. In a typical configuration this will be <i>/etc/openafs/server</i> - this option allows the use of alternative configuration locations for testing purposes.</dd> 
<dt><b>-rxmaxmtu</b> &lt;<i>bytes</i>&gt;</dt> 
<dd>Defines the maximum size of an MTU. The value must be between the minimum and maximum packet data sizes for Rx.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. (If not specified, the Rx socket will listen on all interfaces.)</dd> 
<dt><b>-syslog</b>[=&lt;<i>syslog facility</i>&gt;]</dt> 
<dd>Specifies that logging output should go to syslog instead of the normal log file. <b>-syslog</b>=<i>FACILITY</i> can be used to specify to which facility the log message should be sent.</dd> 
<dt><b>-sleep</b> &lt;<i>sleep_time</i>/<i>run_time</i>&gt;</dt> 
<dd>This option is obsolete, and is now only accepted for compatibility with older releases. All it does now is log a warning message about how the option is obsolete.</dd> 
<dt><b>-restricted_query</b> (anyuser | admin)</dt> 
<dd>Restrict RPCs that query information about volumes to a specific group of users. You can use &quot;admin&quot; to restrict to AFS administrators. The &quot;anyuser&quot; option doesn't restrict the RPCs and leaves it open for all users including unauthenticated users, this is the default.</dd> 
<dt><b>-s2scrypt</b> (never | always | inherit)</dt> 
<dd>Set the cryptographic disposition of inter-volserver traffic.</dd>
</dl> <dl> 
<dt><b>never</b></dt> 
<dd>All inter-volserver traffic is unencrypted. This is the default behavior.</dd> 
<dt><b>always</b></dt> 
<dd>All inter-volserver traffic is encrypted (using rxkad).</dd> 
<dt><b>inherit</b></dt> 
<dd>Inter-volserver traffic will be encrypted if the client connection triggering the server-to-server traffic is encrypted. This has the effect of encrypting inter-server traffic if the &quot;-encrypt&quot; option is provided to <b>vos release</b>, for example.</dd>
</dl> 
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following <b>bos create</b> command creates a &quot;davolserver&quot; process on the machine &quot;fs2.example.com&quot; as part of the dafs process:</p>

<pre>   % bos create -server fs2.example.com -instance dafs -type dafs \
                -cmd &quot;/usr/lib/openafs/dafileserver&quot; \
                /usr/lib/openafs/davolserver \
                /usr/lib/openafs/salvageserver \
                /usr/lib/openafs/dasalvager
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>VolserLog</b>(5), <b>bos_create</b>(8), <b>bos_getlog</b>(8), <b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
