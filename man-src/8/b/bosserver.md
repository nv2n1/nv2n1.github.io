---
title: "bosserver(8)"
name: "bosserver"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bosserver/"
description: "bosserver – Initializes the BOS Server"
---

<p>bosserver – Initializes the BOS Server</p> <h2>SYNOPSIS</h2>
<pre><code>bosserver
[-noauth]
[-log]
[-enable_peer_stats]
[-auditlog &lt;log path&gt;]
[-audit-interface ( file | sysvmq )]
[-enable_process_stats]
[-allow-dotted-principals]
[-cores[=none|&lt;path&gt;]]
[-restricted]
[-rxmaxmtu &lt;bytes&gt;]
[-rxbind]
[-syslog[=&lt;facility&gt;]&gt;]
[-transarc-logs]
[-pidfiles[=&lt;path&gt;]]
[-nofork]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The bosserver command initializes the Basic OverSeer (BOS) Server (<b>bosserver</b> process). In the conventional configuration, the binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The BOS Server must run on every file server machine and helps to automate file server administration by performing the following tasks:</p>
<ul> <li>Monitors the other AFS server processes on the local machine, to make sure they are running correctly.</li> <li>Automatically restarts failed processes, without contacting a human operator. When restarting multiple server processes simultaneously, the BOS Server takes interdependencies into account and initiates restarts in the correct order.</li> <li>Processes commands from the bos suite that administrators issue to verify the status of server processes, install and start new processes, stop processes either temporarily or permanently, and restart halted processes.</li> <li>Manages system configuration information: the files that list the cell's server encryption keys, database server machines, and users privileged to issue commands from the <b>bos</b> and <b>vos</b> suites.</li>
</ul>
<p>The BOS Server is configured via the <i>BosConfig</i> configuration file. Normally, this file is managed via the <b>bos</b> command suite rather than edited directly. See the <b>BosConfig</b>(5) man page for the syntax of this file.</p>
<p>The BOS Server will rewrite <b>BosConfig</b> when shutting down, so changes made manually to it will be discarded. Instead, to change the BOS Server configuration only for the next restart of <b>bosserver</b>, create a file named <i>/etc/openafs/BosConfig.new</i>. If <b>BosConfig.new</b> exists when <b>bosserver</b> starts, it is renamed to <i>/etc/openafs/BosConfig</i>, removing any existing file by that name, before <b>bosserver</b> reads its configuration.</p>
<p>The BOS Server logs a default set of important events in the file <i>/var/log/openafs/BosLog</i>. To record the name of any user who performs a privileged <b>bos</b> command (one that requires being listed in the <i>/etc/openafs/server/UserList</i> file), add the <b>-log</b> flag. To display the contents of the <b>BosLog</b> file, use the <b>bos getlog</b> command.</p>
<p>The first time that the BOS Server initializes on a server machine, it creates several files and subdirectories in the local <i>/usr/afs</i> directory, and sets their mode bits to protect them from unauthorized access. Each time it restarts, it checks that the mode bits still comply with the settings listed in the following chart. A question mark indicates that the BOS Server initially turns off the bit (sets it to the hyphen), but does not check it at restart.</p>

<pre>   /usr/afs              drwxr?xr-x
   /var/lib/openafs/backup       drwx???---
   /usr/lib/openafs          drwxr?xr-x
   /var/lib/openafs/db           drwx???---
   /etc/openafs/server          drwxr?xr-x
   /etc/openafs/server/KeyFile  -rw????---
   /etc/openafs/server/UserList -rw?????--
   /var/lib/openafs/local        drwx???---
   /var/log/openafs         drwxr?xr-x
</pre>
<p>If the mode bits do not comply, the BOS Server writes the following warning to the <i>BosLog</i> file:</p>

<pre>   Bosserver reports inappropriate access on server directories
</pre>
<p>However, the BOS Server does not reset the mode bits, so the administrator can set them to alternate values if desired (with the understanding that the warning message then appears at startup).</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-noauth</b></dt> 
<dd>Turns off all authorization checks, and allows all connecting users to act as administrators, even unauthenticated users. The use of this option is inherently insecure, and should only be used in controlled environments for experimental or debug purposes. See <b>NoAuth</b>(5).</dd> 
<dt><b>-log</b></dt> 
<dd>Records in the <i>/var/log/openafs/BosLog</i> file the names of all users who successfully issue a privileged <b>bos</b> command (one that requires being listed in the <i>/etc/openafs/server/UserList</i> file).</dd> 
<dt><b>-cores=</b>none|&lt;<i>path</i>&gt;</dt> 
<dd>The argument none turns off core file generation. Otherwise, the argument is a path where core files will be stored.</dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> (file | sysvmq)</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-enable_peer_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. For each connection with a specific UDP port on another machine, a separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-enable_process_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. A separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received, aggregated over all connections to other machines. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-allow-dotted-principals</b></dt> 
<dd>By default, the RXKAD security layer will disallow access by Kerberos principals with a dot in the first component of their name. This is to avoid the confusion where principals user/admin and user.admin are both mapped to the user.admin PTS entry. Sites whose Kerberos realms don't have these collisions between principal names may disable this check by starting the server with this option.</dd> 
<dt><b>-restricted</b></dt> 
<dd>In normal operation, the bos server allows a super user to run any command. When the bos server is running in restricted mode (either due to this command line flag, or when configured by <b>bos_setrestricted</b>(8)) a number of commands are unavailable. Note that this flag persists across reboots. Once a server has been placed in restricted mode, it can only be opened up by sending the SIGFPE signal.</dd> 
<dt><b>-rxmaxmtu</b> &lt;<i>bytes</i>&gt;</dt> 
<dd>Sets the maximum transmission unit for the RX protocol.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. If not specified, the Rx socket will listen on all interfaces.</dd> 
<dt><b>-syslog</b>[=&lt;<i>facility</i>&gt;]&gt;</dt> 
<dd>Specifies that logging output should go to syslog instead of the normal log file. <b>-syslog</b>=<i>facility</i> can be used to specify to which facility the log message should be sent.</dd> 
<dt><b>-transarc-logs</b></dt> 
<dd>Use Transarc style logging features. Rename the existing log file <i>/var/log/openafs/BosLog</i> to <i>/var/log/openafs/BosLog.old</i> when the bos server is restarted. This option is provided for compatibility with older versions.</dd> 
<dt><b>-pidfiles</b>[=&lt;<i>path</i>&gt;]</dt> 
<dd>Create a one-line file containing the process id (pid) for each non-cron process started by the BOS Server. This file is removed by the BOS Server when the process exits. The optional &lt;<i>path</i>&gt; argument specifies the path where the pid files are to be created. The default location is &quot;/var/lib/openafs/local&quot;. <p>The name of the pid files for &quot;simple&quot; BOS Server process types are the BOS Server instance name followed by &quot;.pid&quot;.</p> <p>The name of the pid files for &quot;fs&quot; and &quot;dafs&quot; BOS Server process types are the BOS Server type name, &quot;fs&quot; or &quot;dafs&quot;, followed by the BOS Server core name of the process, followed by &quot;.pid&quot;. The pid file name for the &quot;fileserver&quot; process is &quot;fs.file.pid&quot;. The pid file name for the &quot;volserver&quot; is &quot;fs.vol.pid&quot;.</p> <p>BOS Server instance names are specfied using the <b>bos create</b> command. See bos_create for a description of the BOS Server process types and instance names.</p> </dd> 
<dt><b>-nofork</b></dt> 
<dd>Run the BOS Server in the foreground. By default, the BOS Server process will fork and detach the stdio, stderr, and stdin streams.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command initializes the BOS Server and logs the names of users who issue privileged <b>bos</b> commands.</p>

<pre>   % bosserver -log
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer most be logged onto a file server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>BosLog</b>(5), <b>bos</b>(8), <b>bos_create</b>(8), <b>bos_exec</b>(8), <b>bos_getlog</b>(8), <b>bos_getrestart</b>(8), <b>bos_restart</b>(8), <b>bos_setrestricted</b>(8), <b>bos_shutdown</b>(8), <b>bos_start</b>(8), <b>bos_startup</b>(8), <b>bos_status</b>(8), <b>bos_stop</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
