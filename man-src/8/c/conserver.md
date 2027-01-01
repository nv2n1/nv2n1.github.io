---
title: "conserver(8)"
name: "conserver"
section: "8"
letter: "c"
url: "/docs/linux/man/8-conserver/"
description: "conserver – console server daemon"
---

<p>conserver – console server daemon</p> <h2>SYNOPSIS</h2>
<pre><code>conserver [-7dDEFhinoRSuvV] [-a type] [-m max] [-M master] [-p port] [-b port] [-c cred] [-C config] [-P passwd] [-L logfile] [-O min] [-U logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>Conserver</b> is the daemon that manages remote access to system consoles by multiple users via the <b><a href="/docs/linux/man/1-console/">console</a></b>(1) client program and (optionally) log the console output. It can connect to consoles via local serial ports, Unix domain sockets, TCP sockets (for terminal servers and the like), or any external program.</p>
<p>When started, <b>conserver</b> reads the <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5) file for details of each console. The console type, logging options, serial or network parameters, and user access levels are just a few of the things that can be specified. Command-line options are then applied, possibly overriding <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5) settings. <b>Conserver</b> categorizes consoles into two types: those it should actively manage, and those it should just know about, so it can refer clients to other <b>conserver</b> instances. If the <b>master</b> value of a console matches the hostname or ip address of the local machine, <b>conserver</b> will actively manage the console. Otherwise, it's considered a ``remote'' console and managed by a different server. <b>Conserver</b> forks a child for each group of consoles it must manage and assigns each process a port number to listen on. The maximum number of consoles managed by each child process is set using the <b>-m</b> option. The <b><a href="/docs/linux/man/1-console/">console</a></b>(1) client program communicates with the master console server process to find the port (and host, in a multi-server configuration) on which the appropriate child is listening. <b>Conserver</b> restricts connections from clients based on the host access section of its <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5) file, restricts users based on the console access lists of the <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5) file, and authenticates users against its <b><a href="/docs/linux/man/5-conserver-passwd/">conserver.passwd</a></b>(5) file. <b>Conserver</b> can also restrict clients using the tcp-wrappers package (enabled using <b>--with-libwrap</b>). This authentication is done before consulting the <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5) access list.</p>
<p>When Unix domain sockets are used between the client and server (enabled using <b>--with-uds</b>), authentication checks are done on the hardcoded address ``127.0.0.1''. Automatic client redirection is also disabled (as if the <b>-R</b> option was used) since the client cannot communicate with remote servers. The directory used to hold the sockets is checked to make sure it's empty when the server starts. The server will <b>not</b> remove any files in the directory itself, just in case the directory is accidentally specified as ``/etc'' or some other critical location. The server will do its best to remove all the sockets when it shuts down, but it could stop ungracefully (crash, ``kill -9'', etc) and leave files behind. It would then be up to the admin (or a creative startup script) to clean up the directory before the server will start again.</p>
<p><b>Conserver</b> completely controls any connection to a console. All escape sequences given by the user to <b>console</b> are passed to the server without interpretation. The server recognizes and processes all escape sequences.</p>
<p>The <b>conserver</b> parent process will automatically respawn any child process that dies. The following signals are propagated by the parent process to its children.</p>
<dl> 
<dt>SIGTERM</dt> 
<dd>Close all connections and exit.</dd> 
<dt>SIGHUP</dt> 
<dd>Reread the configuration file. New consoles are managed by forking off new children, deleted consoles (and their clients) are dropped, and changes to consoles are done &quot;in place&quot;, resetting the console port (bringing it down and up) only when necessary. The console name is used to determine when consoles have been added/removed/changed. All actions performed by SIGUSR2 are also performed.</dd> 
<dt>SIGUSR1</dt> 
<dd>Try to connect to any consoles marked as down. This can come in handy if you had a terminal server (or more) that wasn't accepting connections at startup and you want <b>conserver</b> to try to reconnect to all those downed ports.</dd> 
<dt>SIGUSR2</dt> 
<dd>Close and reopen all console logfiles and, if in daemon mode (<b>-d</b> option), the error logfile (see the <b>-L</b> option). All actions performed by SIGUSR1 are also performed.</dd>
</dl>
<p>Consoles which have no current client connection might produce important error messages. With the <b>-u</b> option, these ``unloved'' errors are labeled with a machine name and output on stdout (or, in daemon mode, to the logfile). This allows a live operator or an automated log scanner to find otherwise unseen errors by watching in a single location.</p>
<p><b>Conserver</b> must be run as root if it is to bind to a port under 1024 or if it must read protected password files (like shadow passwords) for authentication (see <b><a href="/docs/linux/man/5-conserver-passwd/">conserver.passwd</a></b>(5)). Otherwise, it may be run by any user, with <b>-p</b> used to specify a port above 1024.</p>
<p>If encryption has been built into the code (<b>--with-openssl</b>), encrypted client connections (without certificate exchanges) happen by default. To add certificate exchanges, use the <b>-c</b> option with the client and server. For authentication of the certificates to work, the signing certificate must be properly trusted, which usually means the public portion is in <i>OPENSSL_ROOT</i><b>/ssl/certs</b> (on both the client and server sides). See the sample self-signing certificate making script <b>contrib/maketestcerts</b> for further clues. To allow non-encrypted client connections (in addition to encrypted client connections), use the <b>-E</b> option.</p> <h2>OPTIONS</h2>
<p>Options may be given as separate arguments (e.g., <b>-n</b> <b>-d</b>) or clustered (e.g., <b>-nd</b>). Options and their arguments may be separated by optional white space. Option arguments containing spaces or other characters special to the shell must be quoted.</p>
<dl> 
<dt><b>-7</b></dt> 
<dd>Strip the high bit off of all data received, whether from the <b>console</b> client or from the console device, before any processing occurs.</dd> 
<dt><b>-a</b><i>type</i></dt> 
<dd>Set the default access type for incoming connections from <b>console</b> clients: `<b>r</b>' for refused (the default), `<b>a</b>' for allowed, or `<b>t</b>' for trusted. This applies to hosts for which no matching entry is found in the access section of <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5).</dd> 
<dt><b>-b</b><i>port</i></dt> 
<dd>Set the base port for children to listen on. Each child starts looking for free ports at <i>port</i> and working upward, trying a maximum number of ports equal to twice the maximum number of groups. If no free ports are available in that range, <b>conserver</b> exits. By default, <b>conserver</b> lets the operating system choose a free port.</dd> 
<dt><b>-c</b><i>cred</i></dt> 
<dd>Load an SSL certificate and key from the PEM encoded file <i>cred</i>.</dd> 
<dt><b>-C</b><i>config</i></dt> 
<dd>Read configuration information from the file <i>config</i>. The default <i>config</i> may be changed at compile time using the <b>--with-cffile</b> option.</dd> 
<dt><b>-d</b></dt> 
<dd>Become a daemon. Disconnects from the controlling terminal and sends all output (including any debug output) to the logfile (see <b>-L</b>).</dd> 
<dt><b>-D</b></dt> 
<dd>Enable debugging output, sent to stderr. Multiple <b>-D</b> options increases debug output.</dd> 
<dt><b>-E</b></dt> 
<dd>If encryption has been built into the code (<b>--with-openssl</b>), encrypted client connections are a requirement. This option allows non-encrypted clients (as well as encrypted clients) to connect to consoles.</dd> 
<dt><b>-F</b></dt> 
<dd>Do not automatically reinitialize failed (unexpectedly closed) consoles. If the console is a program (`|' syntax) and it closes with a zero exit status, the console is reinitialized regardless of this option. Without this option, a console is immediately reopened, and if that fails, retried every minute until successful. This option has no effect on the <b>-o</b> and <b>-O</b> options.</dd> 
<dt><b>-h</b></dt> 
<dd>Output a brief help message.</dd> 
<dt><b>-i</b></dt> 
<dd>Initiate console connections on demand (and close them when not used).</dd> 
<dt><b>-L</b><i>logfile</i></dt> 
<dd>Log errors and informational messages to <i>logfile</i> after startup in daemon mode (<b>-d</b>). This option does not apply when not running in daemon mode. The default <i>logfile</i> may be changed at compile time using the <b>--with-logfile</b> option.</dd> 
<dt><b>-m</b><i>max</i></dt> 
<dd>Set the maximum consoles managed per process. The default <i>max</i> may be changed at compile time using the <b>--with-maxmemb</b> option.</dd> 
<dt><b>-M</b><i>master</i></dt> 
<dd>Normally, this allows conserver to bind to a particular IP address (like `127.0.0.1') instead of all interfaces. The default is to bind to all addresses. However, if <b>--with-uds</b> was used to enable Unix domain sockets for client/server communication, this points conserver to the directory where it should store the sockets. The default <i>master</i> directory (``<b>/tmp/conserver</b>'') may be changed at compile time using the <b>--with-uds</b> option.</dd> 
<dt><b>-n</b></dt> 
<dd>Obsolete (now a no-op); see <b>-u</b>.</dd> 
<dt><b>-o</b></dt> 
<dd>Normally, a client connecting to a ``downed'' console does just that. Using this option, the server will automatically attempt to open (``bring up'') the console when the client connects.</dd> 
<dt><b>-O</b><i>min</i></dt> 
<dd>Enable periodic attempts (every <i>min</i> minutes) to open (``bring up'') all downed consoles (similar to sending a SIGUSR1). Without this option, or if <i>min</i> is zero, no periodic attempts occur.</dd> 
<dt><b>-p</b><i>port</i></dt> 
<dd>Set the TCP port for the master process to listen on. This may be either a port number or a service name. The default <i>port</i>, ``conserver'' (typically 782), may be changed at compile time using the <b>--with-port</b> option. If the <b>--with-uds</b> option was used, this option is ignored.</dd> 
<dt><b>-P</b><i>passwd</i></dt> 
<dd>Read the table of authorized user data from the file <i>passwd</i>. The default <i>passwd</i> may be changed at compile time using the <b>--with-pwdfile</b> option.</dd> 
<dt><b>-R</b></dt> 
<dd>Disable automatic client redirection to other conserver hosts. This means informational commands like <b>-w</b> and <b>-i</b> will only show the status of the local conserver host and attempts to connect to remote consoles will result in an informative message to the user.</dd> 
<dt><b>-S</b></dt> 
<dd>Do not run the server, just perform a syntax check of configuration file and exit with a non-zero value if there is an error. Using more than one <b>-S</b> will cause conserver to output various information about each console in 5 colon-separated fields, enclosed in curly-braces. The philosophy behind the output is to provide information to allow external detection of multiple consoles access the same physical port. Since this is <i>highly</i> environment-specific, conserver cannot do the check internally.</dd>
</dl> <dl> 
<dt><i>name</i></dt> 
<dd>The name of the console.</dd> 
<dt><i>master</i></dt> 
<dd>The hostname of the master conserver host for the console.</dd> 
<dt><i>aliases</i></dt> 
<dd>The console aliases in a comma-separated list.</dd> 
<dt><i>type</i></dt> 
<dd>The type of console. Values will be a `/' for a local device, `|' for a command, `!' for a remote port, `%' for a Unix domain socket, and `#' for a noop console.</dd> 
<dt><i>details</i></dt> 
<dd>Multiple values are comma-separated and depend on the type of the console. Local devices will have the values of the device file and baud rate/parity. Commands will have string to invoke. Remote ports will have the values of the remote hostname and port number. Unix domain sockets will have the path to the socket. Noop consoles will have nothing.</dd>
</dl> <dl> 
<dt><b>-u</b></dt> 
<dd>Send unloved console output to <b>conserver</b>'s stdout (which, in daemon mode, is redirected to the logfile). This applies to all consoles to which no user is attached, independent of whether logging of individual consoles is enabled via <b>conserver.cf</b> entries.</dd> 
<dt><b>-U</b><i>logfile</i></dt> 
<dd>Copy all console data to the ``unified'' <i>logfile</i>. The output is the same as the <b>-u</b> output, but all consoles, not just those without a user, are logged. Each line of output is prefixed with the console name. If a user is attached read/write, a `*' is appended to the console name, to allow log watching utilities to ignore potential user-introduced alarms.</dd> 
<dt><b>-v</b></dt> 
<dd>Echo the configuration as it is being read (be verbose).</dd> 
<dt><b>-V</b></dt> 
<dd>Output the version number and settings of the <b>conserver</b> program and then exit.</dd>
</dl> <h2>PROTOCOL</h2>
<p>The protocol used to interact with the <b>conserver</b> daemon has two basic styles. The first style is the initial line-based mode, which occurs before connecting to a console. The second style is the character-based, escape-sequence mode, while connected to a console.</p>
<p>The initial line-based mode begins the same for both the master process and its children. Upon a successful (non-rejected) client connection, an ``ok'' is sent. The client then issues a command and the server responds to it with a result string (``ok'' being the sign of success for most commands). The commands available are ``help'', ``ssl'' (if SSL was built into the code), ``login'', and ``exit''. Using the ``login'' command, the client authenticates and gains access to the extended command set. This is where the master process and its children differ. The master process gives the client access to global commands, and the child provides commands for interacting with the consoles it manages. The ``help'' command, in both cases, will provide a complete list of commands and a short description of what they do.</p>
<p>The second, character-based, style of interaction occurs when the client issues the ``call'' command with a child process. This command connects the client to a console and, at that point, relays all traffic between the client and the console. There is no more command-based interaction between the client and the server, any interaction with the server is done with the default escape sequence.</p>
<p>This is, by no means, a complete description of the entire client/server interaction. It is, however, a brief explanation in order to give a idea of what the program does. See the <b>PROTOCOL</b> file in the distribution for further details.</p> <h2>FILES</h2>
<p>The following default file locations may be overridden at compile time or by the command-line options described above. Run <b>conserver -V</b> to see the defaults set at compile time.</p>

<dl> 
<dt><b>/etc/conserver.cf</b></dt> 
<dd>description of console terminal lines and client host access levels; see <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5).</dd> 
<dt><b>/etc/conserver.passwd</b></dt> 
<dd>users allowed to access consoles; see <b><a href="/docs/linux/man/5-conserver-passwd/">conserver.passwd</a></b>(5).</dd> 
<dt><b>/var/run/conserver.pid</b></dt> 
<dd>the master conserver process ID</dd> 
<dt><b>/var/log/conserver</b></dt> 
<dd>log of errors and informational messages</dd> 
<dt><b>/tmp/conserver</b></dt> 
<dd>directory to hold Unix domain sockets (if enabled)</dd>
</dl>
<p>Additionally, output from individual consoles may be logged to separate files specified in <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5).</p> <h2>BUGS</h2>
<p>I'm sure there are bugs, I just don't know where they are. Please let me know if you find any.</p> <h2>AUTHORS</h2>
<p>Thomas A. Fine, Ohio State Computer Science <br/> Kevin S Braunsdorf, Purdue University Computing Center <br/> Bryan Stansell, conserver.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-console/">console</a></b>(1), <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5), <b><a href="/docs/linux/man/5-conserver-passwd/">conserver.passwd</a></b>(5)</p>
