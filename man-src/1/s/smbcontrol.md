---

title: "smbcontrol(1)"
name: "smbcontrol"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbcontrol/"
description: "smbcontrol – send messages to smbd, nmbd or winbindd processes"
---

<p>smbcontrol – send messages to smbd, nmbd or winbindd processes</p> <h2>SYNOPSIS</h2>
<p>smbcontrol [-?|--help] [--usage] [-t|--timeout] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full]</p><p>smbcontrol [destination] [message-type] [parameter]</p><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>smbcontrol is a very small program, which sends messages to a <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8), a <b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8), or a <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon running on the system.</p> <h2>OPTIONS</h2>
<p>-t|--timeout</p>
<p>Set timeout to seconds.</p>
<p>destination</p>
<p>One of <i>nmbd</i>, <i>smbd</i>, <i>winbindd</i> or a process ID.</p><p>The <i>all</i> destination causes the message to &quot;broadcast&quot; to all running daemons including nmbd and winbind. This is a change for Samba 3.3, prior to this the parameter smbd used to do this.</p>
<p>The <i>smbd</i> destination causes the message to be sent to the smbd daemon specified in the smbd.pid file.</p>
<p>The <i>nmbd</i> destination causes the message to be sent to the nmbd daemon specified in the nmbd.pid file.</p>
<p>The <i>winbindd</i> destination causes the message to be sent to the winbind daemon specified in the winbindd.pid file.</p>
<p>If a single process ID is given, the message is sent to only that process.</p> <p>message-type</p>
<p>Type of message to send. See the section <b>MESSAGE-TYPES</b> for details.</p>
<p>parameters</p>
<p>any parameters required for the message-type</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p> <h2>MESSAGE-TYPES</h2>
<p>Available message types are:</p>
<p>close-share</p>
<p>Order smbd to close the client connections to the named share. Note that this doesn't affect client connections to any other shares. This message-type takes an argument of the share name for which client connections will be closed, or the &quot;*&quot; character which will close all currently open shares. This may be useful if you made changes to the access controls on the share. This message can only be sent to <b>smbd</b>.</p>
<p>close-denied-share</p>
<p>Behave like <b>close-share</b>, but don't disconnect users that are still allowed to access the share. It can safely be sent to all smbds after changing share access controls. It will only affect users who have been denied access since having connected initially. This message can only be sent to <b>smbd</b>.</p>
<p>debug</p>
<p>Set debug level to the value specified by the parameter. This can be sent to any of the destinations. If this message is sent to either the smbd or winbindd daemons, the parent process will rebroadcast the message to all child processes changing the debug level in each one.</p>
<p>kill-client-ip</p>
<p>Order smbd to close the client connections from a given IP address. This message-type takes an argument of the IP address from which client connections will be closed. This message can only be sent to <b>smbd</b>.</p>
<p>force-election</p>
<p>This message causes the nmbd daemon to force a new browse master election.</p>
<p>ping</p>
<p>Send specified number of &quot;ping&quot; messages and wait for the same number of reply &quot;pong&quot; messages. This can be sent to any of the destinations.</p>
<p>profile</p>
<p>Change profile settings of a daemon, based on the parameter. The parameter can be &quot;on&quot; to turn on profile stats collection, &quot;off&quot; to turn off profile stats collection, &quot;count&quot; to enable only collection of count stats (time stats are disabled), and &quot;flush&quot; to zero the current profile stats. This can be sent to any smbd or nmbd destinations.</p>
<p>debuglevel</p>
<p>Request debuglevel of a certain daemon and write it to stdout. This can be sent to any of the destinations.</p>
<p>profilelevel</p>
<p>Request profilelevel of a certain daemon and write it to stdout. This can be sent to any smbd or nmbd destinations.</p>
<p>printnotify</p>
<p>Order smbd to send a printer notify message to any Windows NT clients connected to a printer. This message-type takes the following arguments:</p><p>queuepause printername</p>
<p>Send a queue pause change notify message to the printer specified.</p>
<p>queueresume printername</p>
<p>Send a queue resume change notify message for the printer specified.</p>
<p>jobpause printername unixjobid</p>
<p>Send a job pause change notify message for the printer and unix jobid specified.</p>
<p>jobresume printername unixjobid</p>
<p>Send a job resume change notify message for the printer and unix jobid specified.</p>
<p>jobdelete printername unixjobid</p>
<p>Send a job delete change notify message for the printer and unix jobid specified.</p>
<p>Note that this message only sends notification that an event has occurred. It doesn't actually cause the event to happen.</p>
<p>This message can only be sent to <b>smbd</b>.</p> <p>dmalloc-mark</p>
<p>Set a mark for dmalloc. Can be sent to both smbd and nmbd. Only available if samba is built with dmalloc support.</p>
<p>dmalloc-log-changed</p>
<p>Dump the pointers that have changed since the mark set by dmalloc-mark. Can be sent to both smbd and nmbd. Only available if samba is built with dmalloc support.</p>
<p>shutdown</p>
<p>Shut down specified daemon. Can be sent to both smbd and nmbd.</p>
<p>pool-usage</p>
<p>Print a human-readable description of all talloc(pool) memory usage by the specified daemon/process. Available for both smbd and nmbd.</p>
<p>ringbuf-log</p>
<p>Fetch and print the ringbuf log. Requires <i>logging = ringbuf</i>. Available for smbd, winbindd and nmbd.</p>
<p>drvupgrade</p>
<p>Force clients of printers using specified driver to update their local version of the driver. Can only be sent to smbd.</p>
<p>reload-config</p>
<p>Force daemon to reload smb.conf configuration file. Can be sent to <b>smbd</b>, <b>nmbd</b>, or <b>winbindd</b>.</p>
<p>reload-printers</p>
<p>Force smbd to reload printers. Can only be sent to <b>smbd</b>.</p>
<p>idmap</p>
<p>Notify about changes of id mapping. Can be sent to <b>smbd</b> or (not implemented yet) <b>winbindd</b>.</p><p>flush [uid|gid]</p>
<p>Flush caches for sid &lt;-&gt; gid and/or sid &lt;-&gt; uid mapping.</p>
<p>delete &lt;ID&gt;</p>
<p>Remove a mapping from cache. The mapping is given by &lt;ID&gt; which may either be a sid: S-x-..., a gid: &quot;GID number&quot; or a uid: &quot;UID number&quot;.</p>
<p>kill &lt;ID&gt;</p>
<p>Remove a mapping from cache. Terminate <b>smbd</b> if the id is currently in use.</p> <p>num-children</p>
<p>Query the number of smbd child processes. This message can only be sent to <b>smbd</b>.</p>
<p>reload-certs</p>
<p>Instruct the LDAP server of a Samba AD DC to reload the TLS certificates protecting ldaps:// connections. This message can only be sent to <b>ldap_server</b>.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8) and <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
