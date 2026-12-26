---

title: "distccd(1)"
name: "distccd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distccd/"
description: "distccd – distributed C/C++ compiler server"
---

<p>distccd – distributed C/C++ compiler server</p> <h2>SYNOPSIS</h2>
<pre><code>distccd --daemon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><i>distccd</i> is the server for the <a href="/docs/linux/man/1-distcc/">distcc</a>(1) distributed compiler. It accepts and runs compilation jobs for network clients.</p>
<p>distcc can run over either TCP or a connection command such as <a href="/docs/linux/man/1-ssh/">ssh</a>(1). TCP connections are fast but relatively insecure. SSH connections are secure but slower.</p>
<p>For SSH connections, distccd must be installed on the volunteer but should not run as a daemon -- it will be started over SSH as needed. SSH connections have several advantages: neither the client nor server listens on any new ports; compilations run with the privileges of the user that requested them; unauthorized users cannot access the server; and source and output is protected in transit.</p>
<p>For TCP connections, distccd can run either from an inetd-style program, or as a standalone server. Standalone mode is recommended because it is slightly more efficient and allows distccd to regulate the number of incoming jobs. The <b>--listen</b> and <b>--allow</b> options can be used for simple IP-based access control.</p>
<p>distcc may be started either by root or any other user. If run by root, it gives away privileges and changes to the user specified by the <b>--user</b> option, or the user called &quot;distcc&quot;, or the user called &quot;nobody&quot;.</p>
<p>distccd does not have a configuration file; it's behaviour is controlled only by command-line options and requests from clients.</p> <h2>STANDALONE SERVER</h2>
<p>The recommended method for running distccd is as a standalone server. distccd will listen for network connections and fork several child processes to serve them.</p>
<p>If you installed distcc using a packaged version you may be able to start the server using the standard mechanism for your operating system, such as</p> <p># service distcc start</p> <p>To start distccd as a standalone service, run a command like this either as root or an ordinary user:</p> <p># distccd --daemon</p> <h2>RUNNING FROM INIT</h2>
<p>distccd may be run as a standalone daemon under the control of another program like <a href="/docs/linux/man/8-init/">init</a>(8) or daemontools. The super-server starts distccd when the system boots, and whenever it exits.</p>
<p>distccd should be started just as for a standalone server, except that the <b>--no-detach</b> option should be used so that the super-server can monitor it.</p>
<p>For example, to add distccd as a process to Linux sysvinit, add this line to <i>/etc/inittab</i></p> <p>dscc:2345:respawn:/usr/local/bin/distccd --verbose --no-detach --daemon</p> <h2>RUNNING FROM INETD</h2>
<p>distccd may be started from a network super-server such as inetd or xinetd. In this case inetd listens for network connections and invokes distccd when one arrives.</p>
<p>This is slightly less efficient than running a standalone distccd daemon. distccd is not able to regulate the number of concurrent jobs accepted, but there may be an option in your inetd configuration to do so.</p>
<p>For traditional Unix inetd, a line like this can be added to /etc/inetd.conf:</p> <p>distcc stream tcp nowait.6000 root /usr/local/bin/distccd distccd --inetd</p> <p>inetd imposes a limit on the rate of connections to a service to protect against accidental or intentional overuse. The default in Linux NetKit inetd is 40 per minute, which is far too low for distccd. The .6000 option raises the limit to 6000 per minute.</p> <h2>TERMINATING DISTCCD</h2>
<p>To shut down a standalone server, send a SIGTERM signal to the parent process. The most reliable way to do this from a script is to use the <i>--pid-file</i> option to record its process ID. Shutting down the server in this way should allow any jobs currently in progress to complete.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display summary usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows the daemon version and exits.</dd> 
<dt><b>-j, --jobs JOBS</b></dt> 
<dd>Sets a limit on the number of jobs that can be accepted at any time. By default this is set to two greater than the number of CPUs on the machine, to allow for some processes being blocked on network IO. (Daemon mode only.)</dd> 
<dt><b>-N, --nice NICENESS</b></dt> 
<dd>Makes the daemon more nice about giving up the CPU to other tasks on the machine. NICENESS is an increment to the current priority of the process. The range of priorities depends on the operating system but is typically 0 to 20. By default the niceness is increased by 5.</dd> 
<dt><b>-p, --port PORT</b></dt> 
<dd>Set the TCP port to listen on, rather than the default of 3632. (Daemon mode only.)</dd> 
<dt><b>--listen ADDRESS</b></dt> 
<dd>Instructs the distccd daemon to listen on the IP address ADDRESS. This can be useful for access control on dual-homed hosts. (Daemon mode only.)</dd> 
<dt><b>-P, --pid-file FILE</b></dt> 
<dd>Save daemon process id to file FILE. (Daemon mode only.)</dd> 
<dt><b>--user USER</b></dt> 
<dd>If distccd gets executed as root, change to user USER.</dd> 
<dt><b>-a, --allow IPADDR[/MASK]</b></dt> 
<dd>Instructs distccd to accept connections from the IP address IPADDR. A CIDR mask length can be supplied optionally after a trailing slash, e.g. 192.168.0.0/24, in which case addresses that match in the most significant MASK bits will be allowed. If no --allow options are specified, distccd will exit immediately! Unauthorized connections are rejected by closing the TCP connection immediately. A warning is logged on the server but nothing is sent to the client.</dd> 
<dt><b>--allow-private</b></dt> 
<dd>Allow private networks (10.0.0.0/8, 192.168.0.0/16, 172.16.0.0/12, and 127.0.0.0/8).</dd> 
<dt><b>--job-lifetime SECONDS</b></dt> 
<dd>Kills a distccd job if it runs for more than SECONDS seconds. This prevents denial of service from clients that don't properly disconnect and compilers that fail to terminate. By default this is turned off.</dd> 
<dt><b>--no-detach</b></dt> 
<dd>Do not detach from the shell that started the daemon.</dd> 
<dt><b>--no-fork</b></dt> 
<dd>Don't fork children for each connection, to allow attaching gdb. Don't use this if you don't understand it!</dd> 
<dt><b>--log-file FILE</b></dt> 
<dd>Send messages to file FILE instead of syslog. Logging directly to a file is significantly faster than going via syslog and is recommended.</dd> 
<dt><b>--log-level LEVEL</b></dt> 
<dd>Set the minimum severity of error that will be included in the log file. Useful if you only want to see error messages rather than an entry for each connection. LEVEL can be any of the standard syslog levels, and in particular <i>critical, error, warning, notice, info,</i> or <i>debug.</i></dd> 
<dt><b>--log-stderr</b></dt> 
<dd>Send log messages to stderr, rather than to a file or syslog. This is mainly intended for use in debugging. Do not use in inetd mode.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Include debug messages in log. Equivalent to <b>--log-level=debug</b></dd> 
<dt><b>--wizard</b></dt> 
<dd>Turn on all options appropriate for starting distccd under gdb: run as a daemon, log verbosely to stderr, and do not detach or fork. For wizards only.</dd> 
<dt><b>--stats</b></dt> 
<dd>Turn on the statistics HTTP server. By default it is off. (Daemon mode only.)</dd> 
<dt><b>--stats-port PORT</b></dt> 
<dd>Set the TCP port to listen on for HTTP requests, rather than the default of 3633. (Daemon mode only.)</dd> 
<dt><b>--inetd</b></dt> 
<dd>Serve a client connected to stdin/stdout. As the name suggests, this option should be used when distccd is run from within a super-server like inetd. distccd assumes inetd mode when stdin is a socket.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Bind and listen on a socket, rather than running from inetd. This is used for standalone mode. distccd assumes daemon mode at startup if stdin is a tty, so --daemon should be explicitly specified when starting distccd from a script or in a non-interactive ssh connection.</dd> 
<dt><b>--enable-tcp-insecure</b></dt> 
<dd>By default (since Distcc 3.3) distcc will only execute binaries that are masqueraded to distcc in /usr/lib/distcc. This turns that off, and opens distcc up to executing arbitrary code. This feature is mainly for distcc's test suite. See MASQUERADING of <b><a href="/docs/linux/man/1-distcc/">distcc</a></b>(1).</dd> 
<dt><b>--zeroconf</b></dt> 
<dd>Register the availability of this distccd server using Avahi Zeroconf DNS Service Discovery (DNS-SD). This allows distcc clients on the local network to access this distccd server without explicitly listing its host name or IP address in their distcc host list: the distcc clients can just use &quot;+zeroconf&quot; in their distcc host lists. Can optionally use -j parameter to specify the maximum number of jobs that this server can process concurrently. <b>This option is only available if distccd was compiled with</b> <b>Avahi support enabled.</b></dd> 
<dt><b>--auth</b></dt> 
<dd>Perform GSS-API based mutual authentication. <b>This option is only available if distccd was compiled with</b> <b>the --with-auth configure option.</b></dd> 
<dt><b>--show-principal</b></dt> 
<dd>Displays the name of the distccd security principal extracted from the environment. <b>This option is only available if distccd was compiled with</b> <b>the --with-auth configure option.</b></dd> 
<dt><b>--blacklist=FILE</b></dt> 
<dd>Instruct distccd to reject connections from users whose principal names are listed in FILE. <b>This option is only available if distccd was compiled with</b> <b>the --with-auth configure option and if distccd is run with the</b> <b>--auth option.</b></dd> 
<dt><b>--whitelist=FILE</b></dt> 
<dd>Instruct distccd to accept connections only from users whose principal names are listed in FILE. <b>This option is only available if distccd was compiled with</b> <b>the --with-auth configure option and if distccd is run with the</b> <b>--auth option.</b></dd>
</dl> <h2>SEARCH PATHS</h2>
<p>distcc can pass either a relative or an absolute name for the compiler to distccd. If distcc is given an explicit absolute compiler filename, that name is used verbatim on both the client and server. If the compiler name is not an absolute path, or if the client is used in masquerade mode, then the server's PATH is searched.</p>
<p>distccd inherits its search path from its parent process. By default distccd tries to remove directories that seem to contain distccd masquerade links, to guard against inadvertent recursion. The <b>DISTCCD_PATH</b> environment variable may be used to set the path.</p>
<p>The search path is logged when --verbose is given. In case of confusion, check the logs.</p>
<p>When distccd is run over ssh, the <i>$HOME/.ssh/environment</i> file may be useful in setting the path. See <b><a href="/docs/linux/man/1-ssh/">ssh</a>(1).</b></p> <h2>DIAGNOSTICS</h2>
<p>distccd logs messages to syslog's <i>daemon</i> facility by default, which normally writes to <i>/var/log/daemon</i> or <i>/var/log/messages.</i> Log messages can be sent to a different file using the <b>--log-file option.</b></p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DISTCC_CMDLIST</b></dt> 
<dd>If the environment variable DISTCC_CMDLIST is set, load a list of supported commands from the file named by DISTCC_CMDLIST, and refuse to serve any command whose last DISTCC_CMDLIST_MATCHWORDS last words do not match those of a command in that list. See the comments in src/serve.c.</dd> 
<dt><b>DISTCC_CMDLIST_NUMWORDS</b></dt> 
<dd>The number of words, from the end of the command, to match. The default is 1.</dd> 
<dt><b>DISTCCD_PATH</b></dt> 
<dd>When starting distccd, if this value is set it will be used unaltered for the command-execution PATH. The code that normally tries to remove masquerade directories from the path is skipped.</dd> 
<dt><b>DISTCC_SAVE_TEMPS</b></dt> 
<dd>If set to 1, temporary files are not deleted after use.</dd>
</dl>
<p>Note that <b>DISTCC_LOG</b> does not affect the log destination for the server.</p>
<dl> 
<dt><b>DISTCC_TCP_DEFER_ACCEPT</b></dt> 
<dd>On Linux, turn on the TCP_DEFER_ACCEPT socket option. Defaults to on.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory for temporary files such as preprocessor output. By default /tmp/ is used.</dd> 
<dt><b>DISTCCD_PRINCIPAL</b></dt> 
<dd>If set, specifies the name of the principal that distccd runs under, and is used to authenticate with the client. <b>This environment variable is only used if distccd was compiled with</b> <b>the --with-auth configure option and if distccd is run with the --auth option.</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-distcc/">distcc</a></b>(1), <b>distcc-pump</b>(1), <b><a href="/docs/linux/man/1-include_server/">include_server</a></b>(1), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), and <b><a href="/docs/linux/man/1-ccache/">ccache</a></b>(1) <i>http://code.google.com/p/distcc/</i></p> <h2>BUGS</h2>
<p>IP-based access control is not secure against attackers able to spoof TCP connections, and cannot discriminate different users on a client.</p>
<p>TCP connections are not secure against attackers able to observe or modify network traffic.</p>
<p>Because ccache does not cache compilation from <b>.i</b> files, it is not useful to call it from distccd.</p> <h2>LICENCE</h2>
<p>You are free to use distcc. distcc (including this manual) may be copied, modified or distributed only under the terms of the GNU General Public Licence version 2 or later. distcc comes with absolutely no warrany. A copy of the GPL is included in the file COPYING.</p> <h2>AUTHOR</h2>
<p>distcc was written by Martin Pool &lt;mbp@sourcefrog.net&gt;, with the co-operation of many scholars including Wayne Davison, Frerich Raabe, Dimitri Papadopoulos and others noted in the NEWS file. See <b>distcc-pump</b>(1) for the authors of pump mode. Please report bugs to &lt;distcc@lists.samba.org&gt;.</p>
