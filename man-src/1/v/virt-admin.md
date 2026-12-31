---

title: "virt-admin(1)"
name: "virt-admin"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-admin/"
description: "virt-admin – daemon administration interface"
---

<p>virt-admin - daemon administration interface</p> <h2>SYNOPSIS</h2>
<p>virt-admin [OPTION]... [COMMAND_STRING]</p><p>virt-admin [OPTION]... COMMAND [ARG]...</p><h2>DESCRIPTION</h2>
<p>The <b>virt-admin</b> program is the main administration interface for modifying the libvirt daemon configuration at runtime, changing daemon behaviour as well as for monitoring and managing all clients connected to the daemon.</p>
<p>The basic structure of most virt-admin usage is:</p> 
<pre>virt-admin [OPTION]... &lt;command&gt; [ARG]...
</pre>
<p>Where <i>command</i> is one of the commands listed below. Any <i>command</i> starting with <b>#</b> is treated as a comment and silently ignored, all other unrecognized <i>commands</i> are diagnosed.</p>
<p>The <b>virt-admin</b> program can be used either to run one <i>COMMAND</i> by giving the command and its arguments on the shell command line, or a <i>COMMAND_STRING</i> which is a single shell argument consisting of multiple <i>COMMAND</i> actions and their arguments joined with whitespace and separated by semicolons or newlines between commands, where unquoted backslash-newline pairs are elided. Within <i>COMMAND_STRING</i>, virt-admin understands the same single, double, and backslash escapes as the shell, although you must add another layer of shell escaping in creating the single shell argument, and any word starting with unquoted <i>#</i> begins a comment that ends at newline. If no command is given in the command line, <b>virt-admin</b> will then start a minimal interpreter waiting for your commands, and the <b>quit</b> command will then exit the program.</p>
<p>The <b>virt-admin</b> program understands the following <i>OPTIONS</i>.</p>
<p><b>-c</b>, <b>--connect</b> <i>URI</i></p>
<p>Connect to the specified <i>URI</i>, as if by the <b>connect</b> command, instead of the default connection. See NOTES.</p>
<p><b>-d</b>, <b>--debug</b> <i>LEVEL</i></p>
<p>Enable debug messages at integer <i>LEVEL</i> and above. <i>LEVEL</i> can range from 0 to 4 (default). See the documentation of <b>VIRT_ADMIN_DEBUG</b> environment variable below for the description of each <i>LEVEL</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Ignore all other arguments, and behave as if the <b>help</b> command were given instead.</p>
<p><b>-l</b>, <b>--log</b> <i>FILE</i></p>
<p>Output logging details to <i>FILE</i>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Avoid extra informational messages.</p>
<p><b>-v</b>, <b>--version[=short]</b></p>
<p>Ignore all other arguments, and prints the version of the libvirt library virt-admin is coming from</p>
<p><b>-V</b>, <b>--version=long</b></p>
<p>Ignore all other arguments, and prints the version of the libvirt library virt-admin is coming from.</p> <h2>NOTES</h2>
<p>The <b>virt-admin</b> supports both the monolithic <b>libvirtd</b> daemon and the modular daemons &lt;https://libvirt.org/daemons.html#modular-driver-daemons&gt; whichever is in use by your system. The connection <i>URI</i> used with <b>-c/--connect</b> or the connect command is based on the name of the controlled daemon e.g.: <b>virtqemud:///system</b>, <b>libvirtd:///system</b>.</p>
<p>Running <b>virt-admin</b> requires root privileges when communicating with the system instance of a daemon (<i>URI</i> ending in <b>/system</b>) due to the communications channels used to talk to the daemon.</p> <h2>GENERIC COMMANDS</h2>
<p>The following commands are generic.</p> <h3>help</h3>
<p><b>Syntax:</b></p> 
<pre>help [command-or-group]
</pre>
<p>This lists each of the virt-admin commands. When used without options, all commands are listed, one per line, grouped into related categories, displaying the keyword for each group.</p>
<p>To display detailed information for a specific command, use its name as the option.</p> <h3>quit, exit</h3>
<p><b>Syntax:</b></p> 
<pre>quit
exit
</pre>
<p>quit this interactive terminal</p> <h3>version</h3>
<p><b>Syntax:</b></p> 
<pre>version
</pre>
<p>will print out the version info about which libvirt library was this client built from. As opposed to <i>virsh</i> client, the output already includes the version of the daemon.</p>
<p><b>Example:</b></p> 
<pre>$ virt-admin version
Compiled against library: libvirt 1.2.21
Using library: libvirt 1.2.21
Running against daemon: 1.2.20
</pre>
<h3>cd</h3>
<p><b>Syntax:</b></p> 
<pre>cd [directory]
</pre>
<p>Will change current directory to <i>directory</i>. The default directory for the <b>cd</b> command is the home directory or, if there is no <i>HOME</i> variable in the environment, the root directory.</p>
<p>This command is only available in interactive mode.</p> <h3>pwd</h3>
<p><b>Syntax:</b></p> 
<pre>pwd
</pre>
<p>Will print the current directory.</p> <h3>connect</h3>
<p><b>Syntax:</b></p> 
<pre>connect [URI]
</pre>
<p>(Re)-Connect to a daemon's administrating server. The <i>URI</i> parameter specifies how to connect to the administrating server. If <i>LIBVIRT_ADMIN_DEFAULT_URI</i> or <i>uri_default</i> (see below) were set, <i>connect</i> is automatically issued every time a command that requires an active connection is executed. Note that this only applies if there is no connection at all or there is an inactive one.</p>
<p>See NOTES on picking the correct <i>URI</i> corresponding to a libvirt daemon.</p>
<p>To find the currently used URI, check the <i>uri</i> command documented below.</p> <h3>uri</h3>
<p><b>Syntax:</b></p> 
<pre>uri
</pre>
<p>Prints the administrating server canonical URI, can be useful in shell mode. If no <i>uri</i> was specified, neither <i>LIBVIRT_ADMIN_DEFAULT_URI</i> environment variable nor <i>uri_default</i> option (libvirt-admin.conf) were set, libvirtd:///system is used.</p> <h2>DAEMON COMMANDS</h2>
<p>The following commands allow one to monitor the daemon's state as well as directly change its internal configuration.</p> <h3>server-list</h3>
<p><b>Syntax:</b></p> 
<pre>server-list
</pre>
<p>Lists all manageable servers contained within the daemon the client is currently connected to.</p> <h3>daemon-log-filters</h3>
<p><b>Syntax:</b></p> 
<pre>daemon-log-filters [--filters string]
</pre>
<p>When run without arguments, this returns the currently defined set of logging filters. Providing an argument will cause the command to define a new set of logging filters.</p> <dl> 
<dt>•</dt> 
<dd><i>--filters</i></dd>
</dl><p>Define a new set of logging filters where multiple filters are delimited by space. Each filter must conform to the form described in detail by <i>/etc/libvirt/libvirtd.conf</i> (section 'Logging filters').</p>
<p><b>Example:</b></p>
<p>To define a filter which suppresses all e.g. 'virObjectUnref' DEBUG messages, use the following:</p> 
<pre>$ virt-admin daemon-log-filters &quot;4:util.object&quot;
</pre>
<p>(Note the '.' symbol which can be used to more fine-grained filters tailored to specific modules, in contrast, to affect the whole directory containing several modules this would become &quot;4:util&quot;):</p> <h3>daemon-log-outouts</h3>
<p><b>Syntax:</b></p> 
<pre>daemon-log-outputs [--outputs string]
</pre>
<p>When run without arguments, this returns the currently defined set of logging outputs. Providing an argument will cause the command to define a new set of logging outputs.</p> <dl> 
<dt>•</dt> 
<dd><i>--outputs</i></dd>
</dl><p>Define a new set of logging outputs where multiple outputs are delimited by space. Each output must conform to the form described in detail by <i>/etc/libvirt/libvirtd.conf</i> (section 'Logging outputs').</p>
<p><b>Example:</b></p>
<p>To replace the current setting for logging outputs with one that writes to a file while logging errors only, the following could be used:</p> 
<pre>$ virt-admin daemon-log-outputs &quot;4:file:&lt;absolute_path_to_the_file&gt;&quot;
</pre>
<p>To define multiple outputs at once they need to be delimited by spaces:</p> 
<pre>$ virt-admin daemon-log-outputs &quot;4:stderr 2:syslog:&lt;msg_ident&gt;&quot;
</pre>
<h3>daemon-timeout</h3>
<p><b>Syntax:</b></p> 
<pre>daemon-timeout [--timeout] NUM
</pre>
<p>Sets the daemon timeout to the value of '--timeout' argument. Use <b>--timeout 0</b> to disable auto-shutdown of the daemon.</p> <h3>daemon-shutdown</h3>
<p><b>Syntax:</b></p> 
<pre>daemon-shutdown [--preserve]
</pre>
<p>Instruct the daemon to exit gracefully. If the <b>--preserve</b> flag is given, it will save state in the same manner that would be done on a host OS shutdown (privileged daemons) or a login session quit (unprivileged daemons).</p> <h2>SERVER COMMANDS</h2>
<p>The following commands manipulate daemon's server internal configuration. The <i>server</i> is specified by its name.</p> <h3>server-threadpool-info</h3>
<p><b>Syntax:</b></p> 
<pre>server-threadpool-info server
</pre>
<p>Retrieve server's threadpool attributes. These attributes include:</p> <ul> <li><i>minWorkers</i> as the bottom limit to the number of active workers,</li> <li><i>maxWorkers</i> as the top limit to the number of active workers,</li> <li><i>nWorkers</i> as the current number of workers in the threadpool,</li> <li><i>freeWorkers</i> as the current number of workers available for a task,</li> <li><i>prioWorkers</i> as the current number of priority workers in the threadpool, and</li> <li><i>jobQueueDepth</i> as the current depth of threadpool's job queue.</li>
</ul><p><b>Background</b></p>
<p>Each daemon server utilizes a threadpool to accomplish tasks requested by clients connected to it. Every time a client request arrives to the server, it checks whether there is a worker available to accomplish the given task or it should create a new worker for the job (rather than being destroyed, the worker becomes free once the task is finished). Creating new workers, however, is only possible when the current number of workers is still below the configured upper limit. In addition to these 'standard' workers, a threadpool also contains a special set of workers called <i>priority</i> workers. Their purpose is to perform tasks that, unlike tasks carried out by normal workers, are within libvirt's full control and libvirt guarantees that such a task cannot hang, thus will always finish. An example of such a task this would be destroying a domain:</p> 
<pre>$ virsh destroy &lt;domain&gt;.
</pre>
<h3>server-threadpool-set</h3>
<p><b>Syntax:</b></p> 
<pre>server-threadpool-set server [--min-workers count] [--max-workers count] [--priority-workers count]
</pre>
<p>Change threadpool attributes on a server. Only a fraction of all attributes as described in <i>server-threadpool-info</i> is supported for the setter.</p> <ul> <li><i>--min-workers</i> <p>The bottom limit to number of active workers in a threadpool.</p> </li> <li><i>--max-workers</i> <p>The upper limit to number of active workers in a threadpool. If used in combination with option <i>--min-workers</i>, the value for the upper limit has to be greater than the value for the bottom limit, otherwise the command results in an error.</p> </li> <li><i>--priority-workers</i> <p>The current number of active priority workers in a threadpool.</p> </li>
</ul><h3>server-clients-info</h3>
<p><b>Syntax:</b></p> 
<pre>server-clients-info server
</pre>
<p>Get information about the current setting of limits regarding connections of new clients. This information comprises of the limits to the maximum number of clients connected to <i>server</i>, maximum number of clients waiting for authentication, in order to be connected to the server, as well as the current runtime values, more specifically, the current number of clients connected to <i>server</i> and the current number of clients waiting for authentication.</p>
<p><b>Example:</b></p> 
<pre># virt-admin server-clients-info libvirtd
nclients_max        : 120
nclients            : 3
nclients_unauth_max : 20
nclients_unauth     : 0
</pre>
<h3>server-clients-set</h3>
<p><b>Syntax:</b></p> 
<pre>server-clients-set server [--max-clients count] [--max-unauth-clients count]
</pre>
<p>Set new client-related limits on <i>server</i>.</p> <ul> <li><i>--max-clients</i> <p>Change the upper limit of the maximum overall number of clients connected to <i>server</i> to value <b>count</b>. The value for this limit has to be always greater than the value of <i>--max-unauth-clients</i>.</p> </li> <li><i>--max-unauth-clients</i> <p>Change the upper limit of the maximum number of clients waiting for authentication, in order to be connected to <i>server</i>, to value <b>count</b>. The value for this limit has to be always lower than the value of <i>--max-clients</i>.</p> </li>
</ul><h3>server-update-tls</h3>
<p><b>Syntax:</b></p> 
<pre>server-update-tls server
</pre>
<p>Update tls context on <i>server</i>.</p> <dl> 
<dt>•</dt> 
<dd><i>server</i> <p>Available servers on a daemon. Currently only supports 'libvirtd' or 'virtproxyd'.</p> </dd>
</dl><h2>CLIENT COMMANDS</h2>
<p>The following commands provide management and monitoring of clients connected to one of daemon's available servers. Clients are specified by their numeric ID which is obtained by listing all clients connected to a specified server (see command <b>client-list</b>).</p> <h3>client-list</h3>
<p><b>Syntax:</b></p> 
<pre>client-list server
</pre>
<p>Print a table showing the list of clients connected to &lt;server&gt;, also providing information about transport type used on client's connection (supported transports include <b>unix</b>, <b>tcp</b>, and <b>tls</b>), as well as providing information about client's connection time (system local time is used).</p> <h3>client-info</h3>
<p><b>Syntax:</b></p> 
<pre>client-info server client
</pre>
<p>Retrieve identity information about <i>client</i> from <i>server</i>. The attributes returned may vary depending on the connection transport used. Transport-dependent attributes include local client process's pid, uid, user name, and group name, as well as socket address of the remote peer, see <b>Examples</b> below.</p>
<p>On the other hand, transport-independent attributes include client's SELinux context (if enabled on the host) and SASL username (if SASL authentication is enabled within daemon).</p>
<p><b>Examples:</b></p> 
<pre># virt-admin client-info libvirtd 1
id             : 1
connection_time: 2016-05-03 13:27:04+0200
transport      : unix
readonly       : yes
unix_user_id   : 0
unix_user_name : root
unix_group_id  : 0
unix_group_name: root
unix_process_id: 10201
# virt-admin client-info libvirtd 2
id             : 2
connection_time: 2016-05-03 13:30:33+0200
transport      : tcp
readonly       : no
sock_addr      : 127.0.0.1:57060
</pre>
<h3>client-disconnect</h3>
<p><b>Syntax:</b></p> 
<pre>client-disconnect server client
</pre>
<p>Close a connection originating from <i>client</i>. The <i>server</i> argument specifies the name of the server <i>client</i> is currently connected to.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be set to alter the behaviour of <b>virt-admin</b></p> <dl> 
<dt>•</dt> 
<dd>VIRT_ADMIN_DEBUG=&lt;0 to 4&gt; <p>Turn on verbose debugging of virt-admin commands. Valid levels are</p> </dd>
</dl> <ul> <li>VIRT_ADMIN_DEBUG=0 <p>DEBUG - Messages at ALL levels get logged</p> </li> <li>VIRT_ADMIN_DEBUG=1 <p>INFO - Logs messages at levels INFO, NOTICE, WARNING and ERROR</p> </li> <li>VIRT_ADMIN_DEBUG=2 <p>NOTICE - Logs messages at levels NOTICE, WARNING and ERROR</p> </li> <li>VIRT_ADMIN_DEBUG=3 <p>WARNING - Logs messages at levels WARNING and ERROR</p> </li> <li>VIRT_ADMIN_DEBUG=4 <p>ERROR - Messages at only ERROR level gets logged.</p> </li>
</ul>
<ul> <li>VIRT_ADMIN_LOG_FILE=``LOGFILE`` <p>The file to log virt-admin debug messages.</p> </li> <li>LIBVIRT_ADMIN_DEFAULT_URI <p>The daemon whose admin server to connect to by default. Set this to a URI, in the same format as accepted by the <b>connect</b> option. This overrides the default URI set in any client config file.</p> </li> <li>VIRT_ADMIN_HISTSIZE <p>The number of commands to remember in the command history. The default value is 500.</p> </li> <li>LIBVIRT_DEBUG=LEVEL <p>Turn on verbose debugging of all libvirt API calls. Valid levels are</p> </li>
</ul> <ul> <li>LIBVIRT_DEBUG=1 <p>Messages at level DEBUG or above</p> </li> <li>LIBVIRT_DEBUG=2 <p>Messages at level INFO or above</p> </li> <li>LIBVIRT_DEBUG=3 <p>Messages at level WARNING or above</p> </li> <li>LIBVIRT_DEBUG=4 <p>Messages at level ERROR or above</p> </li>
</ul>
<p>For further information about debugging options consult &lt;https://libvirt.org/logging.html&gt;</p> <h2>AUTHORS</h2>
<p>Please refer to the AUTHORS file distributed with libvirt.</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 Red Hat, Inc., and the authors listed in the libvirt AUTHORS file.</p> <h2>LICENSE</h2>
<p><b>virt-admin</b> is distributed under the terms of the GNU LGPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), <a href="/docs/linux/man/1-virt-xml-validate/">virt-xml-validate</a>(1), <a href="/docs/linux/man/1-virt-host-validate/">virt-host-validate</a>(1), &lt;https://libvirt.org/&gt;</p>
