---
title: "rasterisk(8)"
name: "rasterisk"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rasterisk/"
description: "asterisk – All-purpose telephony server."
---

<p>asterisk – All-purpose telephony server.</p> <h2>SYNOPSIS</h2>
<pre><code>asterisk
[-BcdfFghiImnpqRtTvVW] [-C file] [-e memory] [-G group] [-L loadaverage] [-M value] [-U user] [-s socket-file]
asterisk -r
[-v] [-d] [-x command]
asterisk -R
[-v] [-d] [-x command]</code></pre><h2>DESCRIPTION</h2>
<p><b>asterisk</b> is a full-featured telephony server which provides Private Branch eXchange (PBX), Interactive Voice Response (IVR), Automated Call Distribution (ACD), Voice over IP (VoIP) gatewaying, Conferencing, and a plethora of other telephony applications to a broad range of telephony devices including packet voice (SIP, IAX2, H.323, Unistim) devices (both endpoints and proxies), as well as traditional TDM hardware including T1, E1, ISDN PRI, GR-303, RBS, Loopstart, Groundstart, ISDN BRI and many more.</p>
<p>At start, Asterisk reads the /etc/asterisk/asterisk.conf main configuration file and locates the rest of the configuration files from the configuration in that file. The -C option specifies an alternate main configuration file. Virtually all aspects of the operation of asterisk's configuration files can be found in the sample configuration files. The format for those files is generally beyond the scope of this man page.</p>
<p>When running with <b>-c</b>, <b>-r</b> or <b>-R</b> options, Asterisk supplies a powerful command line, including command completion, which may be used to monitors its status, perform a variety of administrative actions and even explore the applications that are currently loaded into the system.</p>
<p>Asterisk is a trademark of Digium, Inc.</p> <h2>OPTIONS</h2>
<p>Running Asterisk starts the asterisk daemon (optionally running it in the foreground). However running it with <b>-r</b> or <b>-R</b> connects to an existing Asterisk instance through a remote console.</p>
<dl> 
<dt>-B</dt> 
<dd>Force the background of the terminal to be black, in order for terminal colors to show up properly. Equivalent to <b>forceblackbackground = yes</b> in <i>asterisk.conf</i>. See also <b>-n</b> and <b>-W</b>.</dd> 
<dt>-C <i>file</i></dt> 
<dd>Use <i>file</i> as master configuration file instead of the default, /etc/asterisk/asterisk.conf</dd> 
<dt>-c</dt> 
<dd>Provide a control console on the calling terminal. The console is similar to the remote console provided by <b>-r</b>. Specifying this option implies <b>-f</b> and will cause asterisk to no longer fork or detach from the controlling terminal. Equivalent to <b>console = yes</b> in <i>asterisk.conf</i>.</dd> 
<dt>-d</dt> 
<dd>Enable extra debugging statements. This parameter may be used several times, and each increases the debug level. Equivalent to <b>debug = </b><i>num</i> in <i>asterisk.conf</i> to explicitly set the initian debug level to <i>num</i>. When given at startup, this option also implies <b>-f</b> (no forking). However when connecting to an existing Asterisk instance (<b>-r</b> or <b>-R</b>), it may only increase the debug level.</dd> 
<dt>-e <i>memory</i></dt> 
<dd>Limit the generation of new channels when the amount of free memory has decreased to under <i>memory</i> megabytes. Equivalent to <b>minmemfree = </b><i>memory</i> in <i>asterisk.conf</i>.</dd> 
<dt>-f</dt> 
<dd>Do not fork or detach from controlling terminal. Overrides any preceding specification of <b>-F</b> on the command line. Equivalent to <b>nofork = yes</b> in <i>asterisk.conf</i>. See also <b>-c</b>.</dd> 
<dt>-F</dt> 
<dd>Always fork and detach from controlling terminal. Overrides any preceding specification of <b>-f</b> on the command line. May also be used to prevent <b>-d</b> and <b>-v</b> to imply no forking. Equivalent to <b>alwaysfork = yes</b> in <i>asterisk.conf</i>.</dd> 
<dt>-g</dt> 
<dd>Remove resource limit on core size, thus forcing Asterisk to dump core in the unlikely event of a segmentation fault or abort signal. <b>NOTE:</b> in some cases this may be incompatible with the <b>-U</b> or <b>-G</b> flags.</dd> 
<dt>-G <i>group</i></dt> 
<dd>Run as group <i>group</i> instead of the calling group. <b>NOTE:</b> this requires substantial work to be sure that Asterisk's environment has permission to write the files required for its operation, including logs, its comm socket, the asterisk database, etc.</dd> 
<dt>-h</dt> 
<dd>Provide brief summary of command line arguments and terminate.</dd> 
<dt>-i</dt> 
<dd>Prompt user to intialize any encrypted private keys for IAX2 secure authentication during startup.</dd> 
<dt>-I</dt> 
<dd>Enable internal timing if DAHDI timing is available. The default behaviour is that outbound packets are phase locked to inbound packets. Enabling this switch causes them to be locked to the internal DAHDI timer instead.</dd> 
<dt>-L <i>loadaverage</i></dt> 
<dd>Limits the maximum load average before rejecting new calls. This can be useful to prevent a system from being brought down by terminating too many simultaneous calls.</dd> 
<dt>-m</dt> 
<dd>Temporarily mutes output to the console and logs. To return to normal, use <b>logger mute</b>.</dd> 
<dt>-M <i>value</i></dt> 
<dd>Limits the maximum number of calls to the specified value. This can be useful to prevent a system from being brought down by terminating too many simultaneous calls.</dd> 
<dt>-n</dt> 
<dd>Disable ANSI colors even on terminals capable of displaying them. This option can be used only at startup (e.g. not with remote console).</dd> 
<dt>-p</dt> 
<dd>If supported by the operating system (and executing as root), attempt to run with realtime priority for increased performance and responsiveness within the Asterisk process, at the expense of other programs running on the same machine. <p>Note: <b>astcanary</b> will run concurrently with <b>asterisk</b>. If <b>astcanary</b> stops running or is killed, <b>asterisk</b> will slow down to normal process priority, to avoid locking up the machine.</p> </dd> 
<dt>-q</dt> 
<dd>Reduce default console output when running in conjunction with console mode (<b>-c</b>).</dd> 
<dt>-r</dt> 
<dd>Instead of running a new Asterisk process, attempt to connect to a running Asterisk process and provide a console interface for controlling it.</dd> 
<dt>-R</dt> 
<dd>Much like <b>-r</b>. Instead of running a new Asterisk process, attempt to connect to a running Asterisk process and provide a console interface for controlling it. Additionally, if connection to the Asterisk process is lost, attempt to reconnect for as long as 30 seconds.</dd> 
<dt>-s <i>socket file name</i></dt> 
<dd>In combination with <b>-r</b>, connect directly to a specified Asterisk server socket.</dd> 
<dt>-t</dt> 
<dd>When recording files, write them first into a temporary holding directory, then move them into the final location when done.</dd> 
<dt>-T</dt> 
<dd>Add timestamp to all non-command related output going to the console when running with verbose and/or logging to the console.</dd> 
<dt>-U <i>user</i></dt> 
<dd>Run as user <i>user</i> instead of the calling user. <b>NOTE:</b> this requires substantial work to be sure that Asterisk's environment has permission to write the files required for its operation, including logs, its comm socket, the asterisk database, etc.</dd> 
<dt>-v</dt> 
<dd>Increase the level of verboseness on the console. The more times <b>-v</b> is specified, the more verbose the output is. Specifying this option implies <b>-f</b> and will cause asterisk to no longer fork or detach from the controlling terminal. This option may also be used in conjunction with <b>-r</b> and <b>-R</b>. <p>Note: This always sets the verbose level in the asterisk process, even if it is running in the background. This will affect the size of your log files.</p> </dd> 
<dt>-V</dt> 
<dd>Display version information and exit immediately.</dd> 
<dt>-W</dt> 
<dd>Display colored terminal text as if the background were white or otherwise light in color. Normally, terminal text is displayed as if the background were black or otherwise dark in color.</dd> 
<dt>-x <i>command</i></dt> 
<dd>Connect to a running Asterisk process and execute a command on a command line, passing any output through to standard out and then terminating when the command execution completes. Implies <b>-r</b> when <b>-R</b> is not explicitly supplied.</dd> 
<dt>-X</dt> 
<dd>Enables executing of includes via <b>#exec</b> directive inside <i>asterisk.conf</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>asterisk</b> - Begin Asterisk as a daemon</p>
<p><b>asterisk -vvvgc</b> - Run on controlling terminal</p>
<p><b>asterisk -rx &quot;core show channels&quot;</b> - Display channels on running server</p> <h2>BUGS</h2>
<p>Bug reports and feature requests may be filed at https://github.com/asterisk/asterisk/issues/</p> <h2>SEE ALSO</h2>
<p>https://www.asterisk.org - The Asterisk Home Page</p>
<p>http://www.asteriskdocs.org - The Asterisk Documentation Project</p>
<p>https://docs.asterisk.org - The Asterisk documentation</p>
<p>https://www.digium.com/ - Asterisk is sponsored by Digium</p> <h2>AUTHOR</h2>
<p>Mark Spencer &lt;markster@digium.com&gt;</p>
<p>Countless other contributors, see CREDITS with distribution for more information.</p>
