---

title: "console(1)"
name: "console"
section: "1"
letter: "c"
url: "/docs/linux/man/1-console/"
description: "console – console server client program"
---

<p>console – console server client program</p> <h2>SYNOPSIS</h2>
<p>console [generic-args] [-aAfFsS] [-e esc] console console [generic-args] [-iIuwWx] [console] console [generic-args] [-hPqQrRV] [-[bB] message] [-d [user][@console]] [-t [user][@console] message] [-[zZ] cmd]</p><p>generic-args: [-7DEknUv] [-c cred] [-C config] [-M master] [-p port] [-l user]</p><h2>DESCRIPTION</h2>
<p><b>Console</b> is used to manipulate console terminals remotely or to poll running <b><a href="/docs/linux/man/8-conserver/">conserver</a></b>(8) daemons for status information.</p>
<p>In the first form above, <b>console</b> asks the user's password before granting interactive access to a console (on a non-trusted system), since such a session may provide single-user access. If the server's autocompletion feature is enabled, only as much of the console name as is required to identify it uniquely to the server is required.</p>
<p>For non-interactive options, <b>console</b> outputs only the requested information and exits.</p>
<p><b>Console</b> knows only of a primary <b>conserver</b> host (see the <b>-M</b> option below), to which it initially connects. In a multi-server environment, the primary server may refer the client to a different server handling the requested console, or it will provide a list of all servers if required (as when <b>console</b> is invoked with the <b>-r</b> option). <b>Console</b> then opens connections to the appropriate server(s). It is not necessary for the user of <b>console</b> to know which server manages which consoles, as long as <b>console</b> knows a valid primary server and all available consoles are listed in the primary server's configuration file.</p> <h2>OPTIONS</h2>
<p>Options may be given as separate arguments (e.g., <b>-v</b> <b>-w</b>) or clustered (e.g., <b>-vw</b>). Options and their arguments may be separated by optional white space. Option arguments containing spaces or other characters special to the shell must be quoted.</p>
<dl> 
<dt><b>-7</b></dt> 
<dd>Strip the high bit off of all data received, whether from user input or from the server, before any processing occurs. Disallows escape sequence characters with the high bit set.</dd> 
<dt><b>-a</b></dt> 
<dd>Access a console with a two-way (read-write) connection (this is the default). The connection is dropped to spy mode if someone else is attached read-write.</dd> 
<dt><b>-b</b><i>message</i></dt> 
<dd>Broadcast a <i>message</i> to all users connected to each server.</dd> 
<dt><b>-B</b><i>message</i></dt> 
<dd>Same as <b>-b</b> but just send a <i>message</i> to users on the primary server.</dd> 
<dt><b>-c</b><i>cred</i></dt> 
<dd>Load an SSL certificate and key from the PEM encoded file <i>cred</i>.</dd> 
<dt><b>-C</b><i>config</i></dt> 
<dd>Use the per-user configuration file <i>config</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Disconnect the users specified by <i>user</i>@<i>console</i>. You may specify the target as <i>user</i> (disconnect the <i>user,</i> regardless of what console they are attached to), @<i>console</i> (disconnect all users attached to <i>console</i>), or <i>user</i>@<i>console</i> (disconnect the <i>user</i> attached to <i>console</i>).</dd> 
<dt><b>-D</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>-e</b><i>esc</i></dt> 
<dd>Set the initial two-character escape sequence to those represented by <i>esc</i>. Any of the forms output by <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1)'s <b>-v</b> option are accepted. The default value is ``<b>^Ec</b>''.</dd> 
<dt><b>-E</b></dt> 
<dd>If encryption has been built into the code (<b>--with-openssl</b>), encrypted client connections are, by default, a requirement. This option disables any attempt at creating an encrypted connection. If you'd like to use encrypted connections when your server supports it, but fallback to non-encrypted otherwise, the <b>-U</b> option is what you want.</dd> 
<dt><b>-f</b></dt> 
<dd>Same as <b>-a</b> except it will force any existing connection into spy mode.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief help message.</dd> 
<dt><b>-i</b></dt> 
<dd>Display status information in a machine-parseable format (see below for the details).</dd> 
<dt><b>-I</b></dt> 
<dd>Same as <b>-i</b> but just acts on the primary server.</dd> 
<dt><b>-k</b></dt> 
<dd>Abort the connection if the console is not in the `up' state immediately upon connecting.</dd> 
<dt><b>-l</b><i>user</i></dt> 
<dd>Set the login name used for authentication to <i>user</i>. By default, <b>console</b> uses $USER if its uid matches the user's real uid, or $LOGNAME if its uid matches the user's real uid, or else the name associated with the user's real uid.</dd> 
<dt><b>-M</b><i>master</i></dt> 
<dd>The <b>console</b> client program polls <i>master</i> as the primary server, rather than the default set at compile time (typically ``<b>console</b>''). The default <i>master</i> may be changed at compile time using the <b>--with-master</b> option. If <b>--with-uds</b> is used to enable Unix domain sockets, however, this option points <b>console</b> to the directory which holds those sockets. The default <i>master</i> directory (``<b>/tmp/conserver</b>'') may be changed at compile time using the <b>--with-uds</b> option.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not read the system-wide configuration file.</dd> 
<dt><b>-p</b><i>port</i></dt> 
<dd>Set the port to connect to. This may be either a port number or a service name. The default <i>port</i> may be changed at compile time using the <b>--with-port</b> option. If the <b>--with-uds</b> option was used, this option is ignored.</dd> 
<dt><b>-P</b></dt> 
<dd>Display the pid of the master daemon process on each server.</dd> 
<dt><b>-q</b></dt> 
<dd>The <b>console</b> client connects to each server to request that the server daemon quit (shut down). The root password of the host(s) running conserver is required unless the local host is listed as ``trusted'' in the conserver.cf file; in that case, just press &lt;return&gt;.</dd> 
<dt><b>-Q</b></dt> 
<dd>Same as <b>-q</b> but just acts on the primary server.</dd> 
<dt><b>-r</b></dt> 
<dd>Display daemon versions. The <b>console</b> client connects to each server to request its version information.</dd> 
<dt><b>-R</b></dt> 
<dd>Same as <b>-r</b> but just acts on the primary server.</dd> 
<dt><b>-s</b></dt> 
<dd>Request a read-only (spy mode) connection. In this mode all the escape sequences (below) work, or report errors, but all other keyboard input is discarded.</dd> 
<dt><b>-t</b></dt> 
<dd>Send a text <i>message</i> to <i>user</i>@<i>console</i>. You may specify the target as <i>user</i> (send to <i>user,</i> regardless of what console they are attached to), @<i>console</i> (send to all users attached to <i>console</i>), or <i>user</i>@<i>console</i> (send to <i>user</i> attached to <i>console</i>).</dd> 
<dt><b>-u</b></dt> 
<dd>Show a list of all consoles with status (`up', `down', or `init') and attached users (<i>user</i>@<i>host</i> if attached read-write, `&lt;spies&gt;' if only users in spy mode, or `&lt;none&gt;').</dd> 
<dt><b>-U</b></dt> 
<dd>If encryption has been built into the code (<b>--with-openssl</b>), encrypted client connections are, by default, a requirement. This option allows the client to attempt an encrypted connection but fall back to a non-encrypted connection if the server doesn't support encryption. If the encryption handshake is failing, disabling encryption on the client with the <b>-E</b> option is probably what you want.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose when building the connection(s). Use this option in combination with any of `show' options (below) for added benefit.</dd> 
<dt><b>-V</b></dt> 
<dd>Output the version and settings of the console client program and then exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Show a list of all who are currently connected to consoles, including the hostnames where the <b>console</b> connections originate and the idle times. This is useful to see if anybody is actively using the console system if it becomes necessary to shut down <b>conserver</b>.</dd> 
<dt><b>-W</b></dt> 
<dd>Same as <b>-w</b> but just acts on the primary server.</dd> 
<dt><b>-x</b></dt> 
<dd>Show a list of consoles and devices.</dd> 
<dt><b>-z</b><i>cmd</i></dt> 
<dd>Sends a command (<i>cmd</i>) to each server and displays the result. The valid commands are:</dd>
</dl> 
<dl> 
<dt><b>bringup</b></dt> 
<dd>Try to connect all consoles marked as down (this is equivalent to sending the server a SIGUSR1)</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Same as <b>bringup</b></dd> 
<dt><b>help</b></dt> 
<dd>Displays the help message</dd> 
<dt><b>pid</b></dt> 
<dd>Returns the pid of the server (this is equivalent to <b>-P</b>)</dd> 
<dt><b>quit</b></dt> 
<dd>Instructs the server to shut down (this is equivalent to <b>-q</b> or sending the server a SIGTERM)</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Same as <b>quit</b></dd> 
<dt><b>reconfig</b></dt> 
<dd>Instructs the server to reload the configuration file, then perform the actions of <b>reopen</b> (this is equivalent to sending the server a SIGHUP)</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>Same as <b>reconfig</b></dd> 
<dt><b>reopen</b></dt> 
<dd>Instructs the server to reopen all logfiles, then perform the actions of <b>bringup</b> (this is equivalent to sending the server a SIGUSR2)</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Same as <b>reopen</b></dd> 
<dt><b>version</b></dt> 
<dd>Returns the version of the server (this is equivalent to <b>-V</b>)</dd>
</dl> <dl> 
<dt><b>-Z</b><i>cmd</i></dt> 
<dd>Same as <b>-z</b> but just sends <i>cmd</i> to the primary server.</dd>
</dl>
<p>The <b>-A</b>, <b>-F</b>, or <b>-S</b> options have the same effect as their lower-case variants. In addition, they each request the last 20 lines of the console output after making the connection (as if ``<b>^Ecr</b>'' were typed).</p>
<p>The <b>-i</b>, <b>-u</b>, <b>-w</b>, and <b>-x</b> options can be given a console name, which will limit their output to that console.</p>
<p>The <b>-i</b> option outputs status information regarding each console in 15 colon-separated fields.</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the console.</dd> 
<dt><i>hostname,pid,socket</i></dt> 
<dd>The hostname, pid, and socket number of the child process managing the console.</dd> 
<dt><i>type</i></dt> 
<dd>The type of console. Values will be a `/' for a local device, `|' for a command, `!' for a remote port, `%' for a Unix domain socket, and `#' for a noop console.</dd> 
<dt><i>console-details</i></dt> 
<dd>The details regarding the console. The values here (all comma-separated) depend on the type of the console. Local devices will have values of the device file, baud rate/parity, and file descriptor for the device. Commands will have values of the command, the command's pid, the pseudo-tty, and file descriptor for the pseudo-tty. Remote ports will have values of the remote hostname, remote port number, ``raw'' or ``telnet'' protocol, and file descriptor for the socket connection. Unix domain sockets will have the path to the socket and the file descriptor for the socket connection. Noop consoles will have nothing.</dd> 
<dt><i>users-list</i></dt> 
<dd>The details of each user connected to the console. The details for each user are an `@' separated list of `w', `r', or `s' (for read-write, read-only, or suspended), username, hostname the user is on, the user's idle time, and (for `r' and `s' users only) ``rw'' or ``ro'' (if the user wants read-write mode or not). Each user bundle is separated by commas.</dd> 
<dt><i>state</i></dt> 
<dd>The state of the console. Values with either be ``up'', ``down'', or ``init''.</dd> 
<dt><i>perm</i></dt> 
<dd>This value will either be ``rw'' or ``ro''. It will only be ``ro'' if the console is a local device (`/' type) and the permissions are such that the server can open the file for read, but not write.</dd> 
<dt><i>logfile-details</i></dt> 
<dd>The details regarding the logging for the console. The comma-separated values will be the logfile, ``log'' or ``nolog'' (if logging is on or not - toggled via ``^EcL''), ``act'' or ``noact'' (if activity logging is enabled or not - the `a' timestamp option), the timestamp interval, and the file descriptor of the logfile.</dd> 
<dt><i>break</i></dt> 
<dd>The default break sequence used for the console.</dd> 
<dt><i>reup</i></dt> 
<dd>If the console is currently down and the automatic reconnection code is at work, it will have the value of ``autoup'', otherwise it will be ``noautoup''.</dd> 
<dt><i>aliases</i></dt> 
<dd>The console aliases are presented in a comma-separated list.</dd> 
<dt><i>options</i></dt> 
<dd>The active options for the console are presented in a comma-separated list.</dd> 
<dt><i>initcmd</i></dt> 
<dd>The initcmd configuration option for the console.</dd> 
<dt><i>idletimeout</i></dt> 
<dd>The idletimeout configuration option for the console.</dd> 
<dt><i>idlestring</i></dt> 
<dd>The idlestring configuration option for the console.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>Console</b> reads configuration information from the system-wide configuration file (<b>console.cf</b>), then the per-user configuration file (<b>.consolerc</b>), and then applies command-line arguments. Each configuration location can override the previous. The same happens when parsing an individual file - the later entries always override the earlier entries. Because of that, you should put ``global'' defaults first and more specific defaults second.</p>
<p>The configuration file is read using the same parser as <b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5), and you should check that manpage for parser details. <b>Console</b> recognizes the following configuration blocks.</p>
<dl> 
<dt><b>config</b> <i>hostname</i>|<i>ipaddr</i></dt> 
<dd>Define a configuration block for the client host named <i>hostname</i> or using the address <i>ipaddr</i>. If the value of ``*'' is used, the configuration block will be applied to all client hosts.</dd>
</dl> <dl> 
<dt><b>escape</b> <i>esc</i></dt> 
<dd>Set the escape sequence (see the <b>-e</b> command-line flag).</dd> 
<dt><b>master</b> <i>master</i></dt> 
<dd>Set the default master to <i>master</i> (see the <b>-M</b> command-line flag).</dd> 
<dt><b>playback</b> <i>num</i>|<b>&quot;&quot;</b></dt> 
<dd>Override the playback length for the <b>p</b> escape command to <i>num</i> lines (if the server supports it). Using the special value of ``0'' will cause the client to use the number of lines of the current terminal (if that can be determined). If the null string (``&quot;&quot;'') is used, the playback length will not be overridden.</dd> 
<dt><b>port</b> <i>port</i></dt> 
<dd>Set the default port to <i>port</i> (see the <b>-p</b> command-line flag).</dd> 
<dt><b>replay</b> <i>num</i>|<b>&quot;&quot;</b></dt> 
<dd>Override the replay length for the <b>r</b> escape command to <i>num</i> lines (if the server supports it). Using the special value of ``0'' will cause the client to use the number of lines of the current terminal (if that can be determined). If the null string (``&quot;&quot;'') is used, the replay length will not be overridden.</dd> 
<dt><b>sslcacertificatefile</b> <i>filename</i></dt> 
<dd>Load the valid CA certificates for the <small>SSL</small> connection from the PEM encoded file.</dd> 
<dt><b>sslcacertificatepath</b> <i>directory</i></dt> 
<dd>Load the valid CA certificates for the <small>SSL</small> connection from the PEM encoded files in the directory.</dd> 
<dt><b>sslcredentials</b> <i>filename</i></dt> 
<dd>Set the <small>SSL</small> credentials file location (see the <b>-c</b> command-line flag).</dd> 
<dt><b>sslenabled</b> <b>yes</b>|<b>true</b>|<b>on</b>|<b>no</b>|<b>false</b>|<b>off</b></dt> 
<dd>Set whether or not encryption is attempted when talking to servers (see the <b>-E</b> command-line flag).</dd> 
<dt><b>sslrequired</b> <b>yes</b>|<b>true</b>|<b>on</b>|<b>no</b>|<b>false</b>|<b>off</b></dt> 
<dd>Set whether or not encryption is required when talking to servers (see the <b>-U</b> command-line flag).</dd> 
<dt><b>striphigh</b> <b>yes</b>|<b>true</b>|<b>on</b>|<b>no</b>|<b>false</b>|<b>off</b></dt> 
<dd>Set whether or not to strip the high bit off all data received (see the <b>-7</b> command-line flag).</dd> 
<dt><b>username</b> <i>user</i></dt> 
<dd>Set the username passed to the server to <i>user</i> (see the <b>-l</b> command-line flag).</dd>
</dl> <dl> 
<dt><b>terminal</b> <i>type</i></dt> 
<dd>Define a configuration block when using a terminal of type <i>type</i>. If the value of ``*'' is used, the configuration block will be applied to all terminal types.</dd>
</dl> <dl> 
<dt><b>attach</b> <i>string</i>|<b>&quot;&quot;</b></dt> 
<dd>Set a <i>string</i> to print when successfully attached to a console. Character substitions will be performed based on the <b>attachsubst</b> value and occur <i>before</i> interpretation of the special characters below. If the null string (``<b>&quot;&quot;</b>'') is used, no string will be printed. <i>string</i> is a simple character string with the exception of `\' and `^':</dd>
</dl> 
<dl> 
<dt><b>\a</b></dt> 
<dd>alert</dd> 
<dt><b>\b</b></dt> 
<dd>backspace</dd> 
<dt><b>\f</b></dt> 
<dd>form-feed</dd> 
<dt><b>\n</b></dt> 
<dd>newline</dd> 
<dt><b>\r</b></dt> 
<dd>carriage-return</dd> 
<dt><b>\t</b></dt> 
<dd>tab</dd> 
<dt><b>\v</b></dt> 
<dd>vertical-tab</dd> 
<dt><b>\\</b></dt> 
<dd>backslash</dd> 
<dt><b>\^</b></dt> 
<dd>circumflex</dd> 
<dt><b>\</b><i>ooo</i></dt> 
<dd>octal representation of a character (where <i>ooo</i> is one to three octal digits)</dd> 
<dt><b>\</b><i>c</i></dt> 
<dd>character <i>c</i></dd> 
<dt><b>^?</b></dt> 
<dd>delete</dd> 
<dt><b>^</b><i>c</i></dt> 
<dd>control character (<i>c</i> is ``and''ed with 0x1f)</dd>
<dd>An interesting use of <b>attach</b> and <b>attachsubst</b> would be:</dd><dd> <pre>terminal xterm {
    attach &quot;^[]0;conserver: U@C^G&quot;;
    attachsubst U=us,C=cs;
}</pre> </dd></dl> <dl> 
<dt><b>attachsubst</b> <i>c</i><b>=</b><i>t</i>[<i>n</i>]<i>f</i>[<b>,</b>...]|<b>&quot;&quot;</b></dt> 
<dd>Perform character substitutions on the <b>attach</b> value. A series of replacements can be defined by specifying a comma-separated list of <i>c</i><b>=</b><i>t</i>[<i>n</i>]<i>f</i> sequences where <i>c</i> is any printable character, <i>t</i> specifies the replacement value, <i>n</i> is a field length (optional), and <i>f</i> is the format string. <i>t</i> can be one of the characters below, catagorized as a string replacement or a numeric replacement, which dictates the use of the <i>n</i> and <i>f</i> fields.</dd>
</dl> 
<dl> 
<dt>String Replacement</dt> 
 
<dt><b>u</b></dt> 
<dd>username</dd> 
<dt><b>c</b></dt> 
<dd>console name  </dd>
</dl>
<p>Numeric Replacement</p>
<dl> 
<dt>none available (yet)</dt> 

<dd>For string replacements, if the replacement isn't at least <i>n</i> characters, it will be padded with space characters on the left. <i>f</i> must be `s'. For numeric replacements, the value will be formatted to at least <i>n</i> characters, padded with 0s if <i>n</i> begins with a 0, and space characters otherwise. <i>f</i> must be either `d', `x' or `X', specifying a decimal, lower-case hexadecimal, or an uppercase hexadecimal conversion. If the null string (``<b>&quot;&quot;</b>'') is used, no replacements will be done.</dd></dl>
<dl> 
<dt><b>detach</b> <i>string</i>|<b>&quot;&quot;</b></dt> 
<dd>Set a <i>string</i> to print once detached from a console. Character substitions will be performed based on the <b>detachsubst</b> value. See the <b>attach</b> option for an explanation of <i>string</i>. If the null string (``<b>&quot;&quot;</b>'') is used, no string will be printed.</dd> 
<dt><b>detachsubst</b> <i>c</i><b>=</b><i>t</i>[<i>n</i>]<i>f</i>[<b>,</b>...]|<b>&quot;&quot;</b></dt> 
<dd>Perform character substitutions on the <b>detach</b> value. See the <b>attachsubst</b> option for an explanation of the format string.</dd>
</dl> <p>A simple configuration to set a new default escape sequence and override the master location would be:</p>
<dl> 
 
<dd> <pre># override options for all hosts
config * {
    master localhost;
    escape ^Ee;
}
# set things more specific to host1
# note: if the entries were reversed, host1
# would also use localhost.
config host1 {
    master console1;
}</pre> </dd>
</dl> <h2>ESCAPE SEQUENCES</h2>
<p>The connection can be controlled by a two-character escape sequence, followed by a command. The default escape sequence is ``control-E c'' (octal 005 143). (The escape sequences are actually processed by the server; see the <b><a href="/docs/linux/man/8-conserver/">conserver</a></b>(8) man page for more information.) Commands are:</p>

<dl> 
<dt><b>.</b></dt> 
<dd>disconnect</dd> 
<dt><b>;</b></dt> 
<dd>move to another console</dd> 
<dt><b>a</b></dt> 
<dd>attach read-write if nobody already is</dd> 
<dt><b>b</b></dt> 
<dd>send broadcast message to all users on this console</dd> 
<dt><b>c</b></dt> 
<dd>toggle flow control (don't do this)</dd> 
<dt><b>d</b></dt> 
<dd>down the current console</dd> 
<dt><b>e</b><i>cc</i></dt> 
<dd>change the escape sequence to the next two characters</dd> 
<dt><b>f</b></dt> 
<dd>forcibly attach read-write</dd> 
<dt><b>g</b></dt> 
<dd>group info</dd> 
<dt><b>i</b></dt> 
<dd>information dump</dd> 
<dt><b>L</b></dt> 
<dd>toggle logging on/off</dd> 
<dt><b>l?</b></dt> 
<dd>list the break sequences available</dd> 
<dt><b>l0</b></dt> 
<dd>send the break sequence associated with this console</dd> 
<dt><b>l1-9a-z</b></dt> 
<dd>send the specific break sequence</dd> 
<dt><b>m</b></dt> 
<dd>display the &quot;message of the day&quot;</dd> 
<dt><b>o</b></dt> 
<dd>close (if open) and reopen the line (to clear errors (silo overflows)) and the log file</dd> 
<dt><b>p</b></dt> 
<dd>playback the last 60 lines of output</dd> 
<dt><b>P</b></dt> 
<dd>set number of playback lines</dd> 
<dt><b>r</b></dt> 
<dd>replay the last 20 lines of output</dd> 
<dt><b>R</b></dt> 
<dd>set number of replay lines</dd> 
<dt><b>s</b></dt> 
<dd>switch to spy mode (read only)</dd> 
<dt><b>u</b></dt> 
<dd>show status of hosts/users in this group</dd> 
<dt><b>v</b></dt> 
<dd>show the version of the group server</dd> 
<dt><b>w</b></dt> 
<dd>who is using this console</dd> 
<dt><b>x</b></dt> 
<dd>examine this group's devices and modes</dd> 
<dt><b>z</b></dt> 
<dd>suspend this connection</dd> 
<dt><b>!</b></dt> 
<dd>invoke task</dd> 
<dt><b>|</b></dt> 
<dd>attach a local command to the console</dd> 
<dt><b>?</b></dt> 
<dd>display list of commands</dd> 
<dt><b>^M</b> (return)</dt> 
<dd>continue, ignore the escape sequence</dd> 
<dt><b>^R</b> (ctrl-R)</dt> 
<dd>replay the last line only</dd> 
<dt><b>\</b><i>ooo</i></dt> 
<dd>send character having octal code <i>ooo</i> (must specify three octal digits)</dd>
</dl>
<p>If any other character is hit after the escape sequence, all three characters will be discarded. Note that a line break or a down command can only be sent from a read-write connection. To send the escape sequence through the connection one must redefine the outer escape sequence, or use <b>^Ec\</b><i>ooo</i> to send the first escape character before typing the second character directly.</p>
<p>In the <b>-u</b> output, the login ``&lt;none&gt;'' indicates no one is viewing that console, and the login ``&lt;spies&gt;'' indicates that no one has a read-write connection (only read-only).</p>
<p>When running a local command via ``<b>^Ec|</b>'', you can type `<b>^C</b>' to send the command a SIGHUP, `<b>^\</b>' to send the command a SIGKILL, and `<b>o</b>' to toggle the display of the console data.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>console -u</dt> 
<dd>Outputs something like:</dd>
<dd> <pre>dumb      up      &lt;none&gt;
expert    up      ksb@mentor
tyro      up      &lt;spies&gt;
mentor    up      &lt;none&gt;
sage      up      fine@cis</pre> </dd> 
 
<dd>The <b>&lt;none&gt;</b> indicates no one is viewing <i>dumb</i> or <i>mentor</i>, the <b>&lt;spies&gt;</b> indicates only read-only connections exist for <i>tyro</i>, and other <i>login</i>@<i>host</i> entries indicate users attached read-write to <i>sage</i> and <i>expert</i>.</dd></dl>
<dl> 
<dt>console -w</dt> 
<dd>Outputs something like:</dd>
<dd> <pre>ksb@extra       attach  2days     expert
file@cis        attach  21:46     sage
dmr@alice       spy      0:04     tyro</pre> </dd> 
 
<dd>The third column is the idle time of the user. Either <i>hours</i>:<i>minutes</i> or number of days is displayed.</dd></dl>
<dl> 
<dt>console -e &quot;^[1&quot; lv426</dt> 
<dd>Requests a connection to the host ``lv426'' with the escape characters set to ``escape one''.</dd>
</dl> <h2>FILES</h2>
<p>The following default file locations may be overridden at compile time or by the command-line options described above. Run <b>console -V</b> to see the defaults set at compile time.</p>

<dl> 
<dt><b>/etc/console.cf</b></dt> 
<dd>system-wide configuration file</dd> 
<dt><b>$HOME/.consolerc</b></dt> 
<dd>per-user configuration file</dd>
</dl> <h2>BUGS</h2>
<p>It is possible to create a loop of console connections, with ugly results. Never run <b>console</b> from within a console connection (unless you set each escape sequence differently).</p>
<p>The -i output can produce more than the stated number of fields of information if the user-provided information has embedded colons.</p>
<p>I'm sure there are more, I just don't know where they are. Please let me know if you find any.</p> <h2>AUTHORS</h2>
<p>Thomas A. Fine, Ohio State Computer Science <br/> Kevin Braunsdorf, Purdue University Computing Center <br/> Bryan Stansell, conserver.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-conserver-cf/">conserver.cf</a></b>(5), <b><a href="/docs/linux/man/5-conserver-passwd/">conserver.passwd</a></b>(5), <b><a href="/docs/linux/man/8-conserver/">conserver</a></b>(8)</p>
