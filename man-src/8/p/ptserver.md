---
title: "ptserver(8)"
name: "ptserver"
section: "8"
letter: "p"
url: "/docs/linux/man/8-ptserver/"
description: "ptserver – Initializes the Protection Server"
---

<p>ptserver – Initializes the Protection Server</p> <h2>SYNOPSIS</h2>
<pre><code>ptserver [-database | -db &lt;db path&gt;]
[-p &lt;number of threads&gt;]
[-d &lt;debug level&gt;]
[-groupdepth | -depth &lt;# of nested groups&gt;]
[-default_access &lt;user access mask&gt; &lt;group access mask&gt;]
[-restricted] [-restrict_anonymous] [-enable_peer_stats]
[-enable_process_stats] [-allow-dotted-principals]
[-rxbind] [-auditlog &lt;file path&gt;]
[-audit-interface (file | sysvmq)]
[-syslog[=&lt;FACILITY&gt;]]
[-logfile &lt;log file&gt;]
[-transarc-logs]
[-config &lt;configuration path&gt;]
[-rxmaxmtu &lt;bytes&gt;]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ptserver</b> command initializes the Protection Server, which must run on every database server machine. In the conventional configuration, its binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The ptserver command is not normally issued at the command shell prompt, but rather placed into a database server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a file server machine as the local superuser &quot;root&quot;.</p>
<p>The Protection Server performs the following tasks:</p>
<ul> <li>Maintains the Protection Database, which contains entries for every user and group in the cell. Use the <b>pts</b> commands to administer the database.</li> <li>Allocates AFS IDs for new user, machine and group entries and maps each ID to the corresponding name.</li> <li>Generates a current protection subgroup (CPS) at the File Server's request. The CPS lists all groups to which a user or machine belongs.</li>
</ul>
<p>When using Kerberos 5, cross-realm authentication is possible. If the special pts group system:authuser@FOREIGN.REALM exists and its group quota is greater than zero, <b>aklog</b> will automatically create an entry for the foreign user in the local PTS database and add the foreign user to the system:authuser@FOREIGN.REALM PTS group. Each time a foreign user is created in the local PTS database, the group quota for the system:authuser@FOREIGN.REALM PTS group is decremented by one.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> &lt;<i>debug level</i>&gt;</dt> 
<dd>Sets the detail level for the debugging trace written to the <i>/var/log/openafs/PtLog</i> file. Provide one of the following values, each of which produces an increasingly detailed trace: 0, 1, 5, 25, and 125.</dd> 
<dt><b>-database</b> | <b>-db</b> &lt;<i>db path</i>&gt;</dt> 
<dd>Specifies the pathname of an alternate directory in which the Protection Database files reside. Provide the complete pathname, ending in the base filename to which the &quot;.DB0&quot; and &quot;.DBSYS1&quot; extensions are appended. For example, the appropriate value for the default database files is <i>/var/lib/openafs/db/prdb</i>.</dd> 
<dt><b>-p</b> &lt;<i>number of threads</i>&gt;</dt> 
<dd>Sets the number of server lightweight processes (LWPs or pthreads) to run. Provide a positive integer from the range 3 to 64. The default value is 3.</dd> 
<dt><b>-groupdepth</b> | <b>-depth</b> &lt;<i># of nested groups</i>&gt;</dt> 
<dd>Specifies the group depth for nested groups when <b>ptserver</b> is compiled with the SUPERGROUPS option enabled. The default depth for nested groups is 5.</dd> 
<dt><b>-default_access</b> &lt;<i>user access</i>&gt; &lt;<i>group access</i>&gt;</dt> 
<dd>Specifies the default user and group privacy flags to apply to each entry. Provide a string of five characters, one for each of the permissions. See <b>pts_examine</b>(1) or <b>pts_setfields</b>(1) for more information on the flags.</dd> 
<dt><b>-restricted</b></dt> 
<dd>Run the PT Server in restricted mode. While in restricted mode, only members of the system:administrators PTS group may make any PTS changes.</dd> 
<dt><b>-restrict_anonymous</b></dt> 
<dd>Run the PT Server in restricted anonymous access mode. While in this mode, only authenticated users will be able to access the PTS database.</dd> 
<dt><b>-enable_peer_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. For each connection with a specific UDP port on another machine, a separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-enable_process_stats</b></dt> 
<dd>Activates the collection of Rx statistics and allocates memory for their storage. A separate record is kept for each type of RPC (FetchFile, GetStatus, and so on) sent or received, aggregated over all connections to other machines. To display or otherwise access the records, use the Rx Monitoring API.</dd> 
<dt><b>-allow-dotted-principals</b></dt> 
<dd>By default, the RXKAD security layer will disallow access by Kerberos principals with a dot in the first component of their name. This is to avoid the confusion where principals user/admin and user.admin are both mapped to the user.admin PTS entry. Sites whose Kerberos realms don't have these collisions between principal names may disable this check by starting the server with this option.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. (If not specified, the Rx socket will listen on all interfaces.)</dd> 
<dt><b>-syslog</b>[=&lt;<i>syslog facility</i>&gt;]</dt> 
<dd>Specifies that logging output should go to syslog instead of the normal log file. <b>-syslog</b>=<i>FACILITY</i> can be used to specify to which facility the log message should be sent. Logging message sent to syslog are tagged with the string &quot;ptserver&quot;.</dd> 
<dt><b>-logfile</b> &lt;<i>log file</i>&gt;</dt> 
<dd>Sets the file to use for server logging. If logfile is not specified, and no other logging options are supplied, this will be <i>/var/log/openafs/PtLog</i>. Note that this option is intended for debugging and testing purposes. Changing the location of the log file from the command line may result in undesirable interactions with tools such as <b>bos</b>.</dd> 
<dt><b>-transarc-logs</b></dt> 
<dd>Use Transarc style logging features. Rename the log file <i>/var/log/openafs/PtLog</i> to <i>/var/log/openafs/PtLog.old</i> when the PT Server is restarted. This option is provided for compatibility with older versions.</dd> 
<dt><b>-config</b> &lt;<i>configuration directory</i>&gt;</dt> 
<dd>Set the location of the configuration directory used to configure this service. In a typical configuration this will be <i>/etc/openafs/server</i> - this option allows the use of alternative configuration locations for testing purposes.</dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> (file | sysvmq)</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-rxmaxmtu</b> &lt;<i>bytes</i>&gt;</dt> 
<dd>Sets the maximum transmission unit for the RX protocol.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following <b>bos create</b> command creates a &quot;ptserver&quot; process on the machine &quot;fs3.example.com&quot;. The command appears here on multiple lines only for legibility.</p>

<pre>   % bos create -server fs3.example.com -instance ptserver \
                -type simple -cmd /usr/lib/openafs/ptserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BosConfig</b>(5), <b>PtLog</b>(5), <b>prdb.DB0</b>(5), <b>bos_create</b>(8), <b>bos_getlog</b>(8), <b>pts</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
