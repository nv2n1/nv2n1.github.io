---
title: "smbd(8)"
name: "smbd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbd/"
description: "smbd – server to provide SMB/CIFS services to clients"
---

<p>smbd – server to provide SMB/CIFS services to clients</p> <h2>SYNOPSIS</h2>
<pre><code>smbd [-D|--daemon] [-i|--interactive] [-F|--foreground]
    [--no-process-group] [-b|--build-options]
    [-p &lt;port number(s)&gt;]
    [-P &lt;profiling level&gt;]
    [-d &lt;debug level&gt;] [--debug-stdout]
    [--configfile=&lt;configuration file&gt;]
    [--option=&lt;name&gt;=&lt;value&gt;]
    [-l|--log-basename &lt;log directory&gt;] [--leak-report]
    [--leak-report-full] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>smbd is the server daemon that provides filesharing and printing services to Windows clients. The server provides filespace and printer services to clients using the SMB (or CIFS) protocol. This is compatible with the LanManager protocol, and can service LanManager clients. These include MSCLIENT 3.0 for DOS, Windows for Workgroups, Windows 95/98/ME, Windows NT, Windows 2000, OS/2, DAVE for Macintosh, and smbfs for Linux.</p>
<p>An extensive description of the services that the server can provide is given in the man page for the configuration file controlling the attributes of those services (see <b>smb.conf</b>(5). This man page will not describe the services, but will concentrate on the administrative aspects of running the server.</p>
<p>Please note that there are significant security implications to running this server, and the <b>smb.conf</b>(5) manual page should be regarded as mandatory reading before proceeding with installation.</p>
<p>A session is created whenever a client requests one. Each client gets a copy of the server for each session. This copy then services all connections made by the client during that session. When all connections from its client are closed, the copy of the server for that client terminates.</p>
<p>The configuration file, and any files that it includes, are automatically reloaded every three minutes, if they change. One can force a reload by sending a SIGHUP to the server. Reloading the configuration file will not affect connections to any service that is already established. Either the user will have to disconnect from the service, or smbd killed and restarted.</p>
<p>Instead of sending a SIGHUP signal, a request to reload configuration file may be sent using <b><a href="/docs/linux/man/1-smbcontrol/">smbcontrol</a></b>(1) program.</p> <h2>OPTIONS</h2>
<p>-D|--daemon</p>
<p>If specified, this parameter causes the server to operate as a daemon. That is, it detaches itself and runs in the background, fielding requests on the appropriate port. Operating the server as a daemon is the recommended way of running smbd for servers that provide more than casual use file and print services. This switch is assumed if smbd is executed on the command line of a shell.</p>
<p>-i|--interactive</p>
<p>If this parameter is specified it causes the server to run &quot;interactively&quot;, not as a daemon, even if the server is executed on the command line of a shell. Setting this parameter negates the implicit daemon mode when run from the command line. smbd will only accept one connection and terminate. It will also log to standard output, as if the -S parameter had been given.</p>
<p>-F|--foreground</p>
<p>If specified, this parameter causes the main smbd process to not daemonize, i.e. double-fork and disassociate with the terminal. Child processes are still created as normal to service each connection request, but the main process does not exit. This operation mode is suitable for running smbd under process supervisors such as supervise and svscan from Daniel J. Bernstein's daemontools package, or the AIX process monitor.</p>
<p>--no-process-group</p>
<p>Do not create a new process group for smbd.</p>
<p>-b|--build-options</p>
<p>Prints information about how Samba was built.</p>
<p>-p|--port&lt;port number(s)&gt;</p>
<p><i>port number(s)</i> is a space or comma-separated list of TCP ports smbd should listen on. The default value is taken from the <b>ports</b> parameter in /etc/samba/smb.conf</p><p>The default ports are 139 (used for SMB over NetBIOS over TCP) and port 445 (used for plain SMB over TCP).</p> <p>-P|--profiling-level&lt;profiling level&gt;</p>
<p><i>profiling level</i> is a number specifying the level of profiling data to be collected. 0 turns off profiling, 1 turns on counter profiling only, 2 turns on complete profiling, and 3 resets all profiling data.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 0.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default server daemons are logging to a log file.</p>
<p>--configfile=CONFIGFILE</p>
<p>The file specified contains the configuration details required by the server. The information in this file includes server-specific information such as what printcap file to use, as well as descriptions of all the services that the server is to provide. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p> <h2>FILES</h2>
<p>/etc/inetd.conf</p>
<p>If the server is to be run by the inetd meta-daemon, this file must contain suitable startup information for the meta-daemon.</p>
<p>/etc/rc</p>
<p>or whatever initialization script your system uses).</p><p>If running the server as a daemon at startup, this file will need to contain an appropriate startup sequence for the server.</p> <p>/etc/services</p>
<p>If running the server via the meta-daemon inetd, this file must contain a mapping of service name (e.g., netbios-ssn) to service port (e.g., 139) and protocol type (e.g., tcp).</p>
<p>/usr/local/samba/lib/smb.conf</p>
<p>This is the default location of the <b>smb.conf</b>(5) server configuration file. Other common places that systems install this file are /usr/samba/lib/smb.conf and /etc/samba/smb.conf.</p><p>This file describes all the services the server is to make available to clients. See <b>smb.conf</b>(5) for more information.</p> <h2>LIMITATIONS</h2>
<p>On some systems smbd cannot change uid back to root after a setuid() call. Such systems are called trapdoor uid systems. If you have such a system, you will be unable to connect from a client (such as a PC) as two different users at once. Attempts to connect the second user will result in access denied or similar.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>PRINTER</b></p>
<p>If no printer name is specified to printable services, most systems will use the value of this variable (or <b>lp</b> if this variable is not defined) as the name of the printer to use. This is not specific to the server, however.</p> <h2>PAM INTERACTION</h2>
<p>Samba uses PAM for authentication (when presented with a plaintext password), for account checking (is this account disabled?) and for session management. The degree too which samba supports PAM is restricted by the limitations of the SMB protocol and the <b>obey pam restrictions</b> <b>smb.conf</b>(5) parameter. When this is set, the following restrictions apply:</p> 
<p>•<i>Account Validation</i>: All accesses to a samba server are checked against PAM to see if the account is valid, not disabled and is permitted to login at this time. This also applies to encrypted logins.</p>

<p>•<i>Session Management</i>: When not using share level security, users must pass PAM's session checks before access is granted. Note however, that this is bypassed in share level security. Note also that some older pam configuration files may need a line added for session support.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>DIAGNOSTICS</h2>
<p>Most diagnostics issued by the server are logged in a specified log file. The log file name is specified at compile time, but may be overridden on the command line.</p>
<p>The number and nature of diagnostics available depends on the debug level used by the server. If you have problems, set the debug level to 3 and peruse the log files.</p>
<p>Most messages are reasonably self-explanatory. Unfortunately, at the time this man page was created, there are too many diagnostics available in the source code to warrant describing each and every diagnostic. At this stage your best bet is still to grep the source code and inspect the conditions that gave rise to the diagnostics you are seeing.</p> <h2>TDB FILES</h2>
<p>Samba stores it's data in several TDB (Trivial Database) files, usually located in /var/lib/samba.</p>
<p>(*) information persistent across restarts (but not necessarily important to backup).</p>
<p>account_policy.tdb*</p>
<p>NT account policy settings such as pw expiration, etc...</p>
<p>brlock.tdb</p>
<p>byte range locks</p>
<p>browse.dat</p>
<p>browse lists</p>
<p>gencache.tdb</p>
<p>generic caching db</p>
<p>group_mapping.tdb*</p>
<p>group mapping information</p>
<p>locking.tdb</p>
<p>share modes &amp; oplocks</p>
<p>login_cache.tdb*</p>
<p>bad pw attempts</p>
<p>messages.tdb</p>
<p>Samba messaging system</p>
<p>netsamlogon_cache.tdb*</p>
<p>cache of user net_info_3 struct from net_samlogon() request (as a domain member)</p>
<p>ntdrivers.tdb*</p>
<p>installed printer drivers</p>
<p>ntforms.tdb*</p>
<p>installed printer forms</p>
<p>ntprinters.tdb*</p>
<p>installed printer information</p>
<p>printing/</p>
<p>directory containing tdb per print queue of cached lpq output</p>
<p>registry.tdb</p>
<p>Windows registry skeleton (connect via regedit.exe)</p>
<p>smbXsrv_session_global.tdb</p>
<p>session information (e.g. support for 'utmp = yes')</p>
<p>smbXsrv_tcon_global.tdb</p>
<p>share connections (used to enforce max connections, etc...)</p>
<p>smbXsrv_open_global.tdb</p>
<p>open file handles (used durable handles, etc...)</p>
<p>share_info.tdb*</p>
<p>share acls</p>
<p>winbindd_cache.tdb</p>
<p>winbindd's cache of user lists, etc...</p>
<p>winbindd_idmap.tdb*</p>
<p>winbindd's local idmap db</p>
<p>wins.dat*</p>
<p>wins database when 'wins support = yes'</p> <h2>SIGNALS</h2>
<p>Sending the smbd a SIGHUP will cause it to reload its smb.conf configuration file within a short period of time.</p>
<p>To shut down a user's smbd process it is recommended that SIGKILL (-9) <i>NOT</i> be used, except as a last resort, as this may leave the shared memory area in an inconsistent state. The safe way to terminate an smbd is to send it a SIGTERM (-15) signal and wait for it to die on its own.</p>
<p>The debug log level of smbd may be raised or lowered using <b><a href="/docs/linux/man/1-smbcontrol/">smbcontrol</a></b>(1) program (SIGUSR[1|2] signals are no longer used since Samba 2.2). This is to allow transient problems to be diagnosed, whilst still running at a normally low log level.</p>
<p>Note that as the signal handlers send a debug write, they are not re-entrant in smbd. This you should wait until smbd is in a state of waiting for an incoming SMB before issuing them. It is possible to make the signal handlers safe by un-blocking the signals before the select call and re-blocking them after, however this would affect performance.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), <b>inetd</b>(8), <b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8), <b>smb.conf</b>(5), <b><a href="/docs/linux/man/1-smbclient/">smbclient</a></b>(1), <b><a href="/docs/linux/man/1-testparm/">testparm</a></b>(1), and the Internet RFC's rfc1001.txt, rfc1002.txt. In addition the CIFS (formerly SMB) specification is available as a link from the Web page https://www.samba.org/cifs/.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
