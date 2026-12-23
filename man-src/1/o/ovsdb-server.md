---

title: "ovsdb-server(1)"
name: "ovsdb-server"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovsdb-server/"
description: "ovsdb-server – Open vSwitch database server"
---

<p>ovsdb-server – Open vSwitch database server</p> <h2>SYNOPSIS</h2>
<p>ovsdb-server [database]... [relay:schema_name:remote]... [--remote=remote]... [--config-file=file] [--run=command]</p><dl> 
<dt>Daemon options:</dt> 
<dd>[<b>--pidfile</b>[<b>=</b><i>pidfile</i>]] [<b>--overwrite-pidfile</b>] [<b>--detach</b>] [<b>--no-chdir</b>] [<b>--no-self-confinement</b>]</dd> 
<dt>Logging options:</dt> 
<dd>[<b>-v</b>[<i>module</i>[<b>:</b><i>destination</i>[<b>:</b><i>level</i>]]]]... <br/> [<b>--verbose[=</b><i>module</i>[<b>:</b><i>destination</i>[<b>:</b><i>level</i>]]]]... <br/> [<b>--log-file</b>[<b>=</b><i>file</i>]]</dd> 
<dt>Active-backup options:</dt> 
<dd>[<b>--sync-from=</b><i>server</i>] [<b>--sync-exclude-tables=</b><i>db</i><b>:</b><i>table</i>[<b>,</b><i>db</i><b>:</b><i>table</i>]...] [<b>--active</b>]</dd> 
<dt>Public key infrastructure options:</dt> 
<dd>[<b>--private-key=</b><i>privkey.pem</i>] <br/> [<b>--certificate=</b><i>cert.pem</i>] <br/> [<b>--ca-cert=</b><i>cacert.pem</i>] <br/> [<b>--ssl-server-name=</b><i>servername</i>] <br/> [<b>--bootstrap-ca-cert=</b><i>cacert.pem</i>] <br/> [<b>--peer-ca-cert=</b><i>peer-cacert.pem</i>]</dd> 
<dt>SSL/TLS connection options:</dt> 
<dd>[<b>--ssl-protocols=</b><i>protocols</i>] <br/> [<b>--ssl-ciphers=</b><i>ciphers</i>] <br/> [<b>--ssl-ciphersuites=</b><i>ciphersuites</i>]</dd> 
<dt>Runtime management options:</dt> 
<dd><b>--unixctl=</b><i>socket</i></dd> 
<dt>Replay options:</dt> 
<dd>[<b>--record</b>[<b>=</b><i>directory</i>]] [<b>--replay</b>[<b>=</b><i>directory</i>]]</dd> 
<dt>Common options:</dt> 
<dd>[<b>-h</b> | <b>--help</b>] [<b>-V</b> | <b>--version</b>]  </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>ovsdb-server</b> program provides RPC interfaces to one or more Open vSwitch databases (OVSDBs). It supports JSON-RPC client connections over active or passive TCP/IP or Unix domain sockets. For an introduction to OVSDB and its implementation in Open vSwitch, see <b>ovsdb</b>(7).</p>
<p>Each OVSDB file may be specified on the command line as <i>database</i>. Relay databases may be specified on the command line as <i>relay:schema_name:remote</i>. For a detailed description of relay database argument, see <b>ovsdb</b>(7). If none of database files or relay databases is specified, the default is <b>/etc/openvswitch/conf.db</b>. The database files must already have been created and initialized using, for example, <b>ovsdb-tool</b>'s <b>create</b>, <b>create-cluster</b>, or <b>join-cluster</b> command.</p>
<p>All types of databases can alternatively be added using a configuration file provided via <b>--config-file</b> option. This option is mutually exclusive with specifying <i>database</i> on the command line. For a detailed description of the configuration file format see <b>ovsdb</b>(7).</p>
<p>This OVSDB implementation supports standalone, active-backup, relay and clustered database service models, as well as database replication. See the Service Models section of <b>ovsdb</b>(7) for more information.</p>
<p>For clustered databases, when the <b>--detach</b> option is used, <b>ovsdb-server</b> detaches without waiting for the server to successfully join a cluster (if the database file is freshly created with <b>ovsdb-tool join-cluster</b>) or connect to a cluster that it has already joined. Use <b>ovsdb-client wait</b> (see <b><a href="/docs/linux/man/1-ovsdb-client/">ovsdb-client</a></b>(1)) to wait until the server has successfully joined and connected to a cluster. The same is true for relay databases. Same commands could be used to wait for a relay database to connect to the relay source (remote).</p>
<p>In addition to user-specified databases, <b>ovsdb-server</b> version 2.9 and later also always hosts a built-in database named <b>_Server</b>. Please see <b>ovsdb-server</b>(5) for documentation on this database's schema.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--remote=</b><i>remote</i></dt> 
<dd>Adds <i>remote</i> as a connection method used by <b>ovsdb-server</b>. The <i>remote</i> may be an OVSDB active or passive connection method, e.g. <b>pssl:6640</b>, as described in <b>ovsdb</b>(7). The following additional form is also supported:</dd>
</dl> <dl> 
<dt><b>db:</b><i>db</i><b>,</b><i>table</i><b>,</b><i>column</i></dt> 
<dd>Reads additional connection methods from <i>column</i> in all of the rows in <i>table</i> within <i>db</i>. As the contents of <i>column</i> changes, <b>ovsdb-server</b> also adds and drops connection methods accordingly.</dd> 
 
<dd>If <i>column</i>'s type is string or set of strings, then the connection methods are taken directly from the column. The connection methods in the column must have one of the forms described above.</dd> 
 
<dd>If <i>column</i>'s type is UUID or set of UUIDs and references a table, then each UUID is looked up in the referenced table to obtain a row. The following columns in the row, if present and of the correct type, configure a connection method. Any additional columns are ignored.</dd>
</dl> <dl> 
<dt><b>target</b> (string)</dt> 
<dd>Connection method, in one of the forms described above. This column is mandatory: if it is missing or empty then no connection method can be configured.</dd> 
<dt><b>max_backoff</b> (integer)</dt> 
<dd>Maximum number of milliseconds to wait between connection attempts.</dd> 
<dt><b>inactivity_probe</b> (integer)</dt> 
<dd>Maximum number of milliseconds of idle time on connection to client before sending an inactivity probe message.</dd> 
<dt><b>read_only</b> (boolean)</dt> 
<dd>If true, only read-only transactions are allowed on this connection.</dd>
<dd>It is an error for <i>column</i> to have another type.</dd></dl> <dl> 
 
<dd>To connect or listen on multiple connection methods, use multiple <b>--remote</b> options.</dd> 
 
<dd>Alternatively, remotes can be specified in a &quot;remotes&quot; section of the configuration file, if provided using <b>--config-file</b> option. <b>--config-file</b> and <b>--remote</b> options are mutually exclusive.</dd> 
<dt><b>--config-file=</b><i>file</i></dt> 
<dd>Specifies a configuration file for <b>ovsdb-server</b>. This <i>file</i> can contain connection methods and databases used by the server. The <i>file</i> contains a JSON object with two main elements:</dd>
</dl> <dl> 
<dt><b>remotes</b></dt> 
<dd>JSON object that contains a set of connection methods in the following format: &quot;<i>target</i>&quot;: { &quot;<i>option</i>&quot;: <i>value</i>, ... }. Where <i>target</i> is in the same format as <i>remote</i> in <b>--remote</b> option. <i>option</i> can be <b>max-backoff</b> (integer), <b>inactivity-probe</b> (integer), <b>read-only</b> (boolean), <b>role</b> (string) or <b>dscp</b> (integer) with their allowed <i>value</i>s respectively. The meaning of these <i>option</i>s is the same as in configuration of <i>remote</i> via a database row with <b>--remote</b> option.</dd> 
<dt><b>databases</b></dt> 
<dd>JSON object that describes databases that should be added to the <b>ovsdb-server</b> in the following format: &quot;<i>name</i>&quot;:{ &quot;<i>option</i>&quot;: <i>value</i>, ... }. Where <i>name</i> is either a file name of a previously created and initialized database or a schema name in case of relay databases. Available <i>option</i>s are:</dd>
</dl> <dl> 
<dt><b>service-model</b> (string)</dt> 
<dd>Describes the service model of this database. One of: <b>standalone</b>, <b>clustered</b>, <b>active-backup</b> or <b>relay</b>. This option is required for all types, except for standalone and clustered. For these databases the service model will be inferred from the file, if not specified explicitly. <b>ovsdb-server</b> will refuse to add a database if the specified <b>service-model</b> doesn't match with the provided file.</dd> 
<dt><b>source</b> (JSON object; active-backup or relay)</dt> 
<dd>Describes the connection method to the active database or to the relay source. It is a JSON object with exactly one element in the same format as elements of &quot;<b>remotes</b>&quot;, except that <b>read-only</b> and <b>role</b> options are not applicable. E.g. <b>&quot;source&quot;: { &quot;unix:db.sock&quot;: {</b> <b>&quot;inactivity-probe&quot;: 10000, &quot;max-backoff&quot;: 8000 } }</b></dd> 
<dt><b>backup</b> (boolean; active-backup only)</dt> 
<dd>If set to <b>true</b>, <b>ovsdb-server</b> will use this database as a backup for the specified <b>source</b>. Will be served as an active database otherwise.</dd> 
<dt><b>exclude-tables</b> (JSON array of strings; active-backup only)</dt> 
<dd>List of table names that should be excluded from replication in backup mode, e.g. <b>&quot;exclude-tables&quot;: [ &quot;Table_One&quot;, &quot;Table_Two&quot; ]</b>.</dd>
<dd>Content of the most basic configuration file may look like this: <b>{ &quot;remotes&quot;: { &quot;pssl:6640&quot;: {} }, &quot;databases&quot;: { &quot;conf.db&quot;: {} } }</b></dd> 
 
<dd>Examples of configuration files for different service models can be found in in <b>ovsdb</b>(7).</dd> 
 
<dd><b>--config-file</b> option is mutually exclusive with the <b>--remote</b> as well as with specifying <i>database</i> on a command line. It is also mutually exclusive with all the <b>Active-Backup Options</b> and all the <b>RUNTIME MANAGEMENT COMMANDS</b> that can change the configuration of the server in conflict with the content of the file, i.e. all the commands that manipulate with remotes and databases. Read-only commands can still be used.</dd> 
 
<dd>In case of changes in the <i>file</i>, users should run the <b>ovsdb-server/reload</b> command with <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) in order for changes to take effect.</dd></dl><dl> 
<dt><b>--run=</b><i>command</i>]</dt> 
<dd>Ordinarily <b>ovsdb-server</b> runs forever, or until it is told to exit (see <b>RUNTIME MANAGEMENT COMMANDS</b> below). With this option, <b>ovsdb-server</b> instead starts a shell subprocess running <i>command</i>. When the subprocess terminates, <b>ovsdb-server</b> also exits gracefully. If the subprocess exits normally with exit code 0, then <b>ovsdb-server</b> exits with exit code 0 also; otherwise, it exits with exit code 1.</dd> 
 
<dd>This option can be useful where a database server is needed only to run a single command, e.g.: <b>ovsdb-server --remote=punix:socket --run='ovsdb-client dump unix:socket Open_vSwitch'</b></dd>
</dl> <h3>Daemon Options</h3>
<p>The following options are valid on POSIX based platforms.</p>
<dl> 
<dt><b>--pidfile</b>[<b>=</b><i>pidfile</i>]</dt> 
<dd>Causes a file (by default, <b>ovsdb-server.pid</b>) to be created indicating the PID of the running process. If the <i>pidfile</i> argument is not specified, or if it does not begin with <b>/</b>, then it is created in <b>/var/run/openvswitch</b>.</dd>
<dd>If <b>--pidfile</b> is not specified, no pidfile is created.</dd></dl>
<dl> 
<dt><b>--overwrite-pidfile</b></dt> 
<dd>By default, when <b>--pidfile</b> is specified and the specified pidfile already exists and is locked by a running process, <b>ovsdb-server</b> refuses to start. Specify <b>--overwrite-pidfile</b> to cause it to instead overwrite the pidfile.</dd>
</dl>
<dl> 
 
<dd>When <b>--pidfile</b> is not specified, this option has no effect.</dd> 
<dt><b>--detach</b></dt> 
<dd>Runs <b>ovsdb-server</b> as a background process. The process forks, and in the child it starts a new session, closes the standard file descriptors (which has the side effect of disabling logging to the console), and changes its current directory to the root (unless <b>--no-chdir</b> is specified). After the child completes its initialization, the parent exits. <b>ovsdb-server</b> detaches only after it starts listening on all configured remotes. At this point, all standalone and active-backup databases are ready for use. Clustered databases only become ready for use after they finish joining their clusters (which could have already happened in previous runs of <b>ovsdb-server</b>).</dd>
</dl>
<dl> 
<dt><b>--monitor</b></dt> 
<dd>Creates an additional process to monitor the <b>ovsdb-server</b> daemon. If the daemon dies due to a signal that indicates a programming error (<b>SIGABRT</b>, <b>SIGALRM</b>, <b>SIGBUS</b>, <b>SIGFPE</b>, <b>SIGILL</b>, <b>SIGPIPE</b>, <b>SIGSEGV</b>, <b>SIGXCPU</b>, or <b>SIGXFSZ</b>) then the monitor process starts a new copy of it. If the daemon dies or exits for another reason, the monitor process exits.</dd>
<dd>This option is normally used with <b>--detach</b>, but it also functions without it.</dd></dl>
<dl> 
<dt><b>--no-chdir</b></dt> 
<dd>By default, when <b>--detach</b> is specified, <b>ovsdb-server</b> changes its current working directory to the root directory after it detaches. Otherwise, invoking <b>ovsdb-server</b> from a carelessly chosen directory would prevent the administrator from unmounting the file system that holds that directory.</dd>
<dd>Specifying <b>--no-chdir</b> suppresses this behavior, preventing <b>ovsdb-server</b> from changing its current working directory. This may be useful for collecting core files, since it is common behavior to write core dumps into the current working directory and the root directory is not a good directory to use.</dd> 
 
<dd>This option has no effect when <b>--detach</b> is not specified.</dd></dl>
<dl> 
<dt><b>--no-self-confinement</b></dt> 
<dd>By default daemon will try to self-confine itself to work with files under well-known directories determined during build. It is better to stick with this default behavior and not to use this flag unless some other Access Control is used to confine daemon. Note that in contrast to other access control implementations that are typically enforced from kernel-space (e.g. DAC or MAC), self-confinement is imposed from the user-space daemon itself and hence should not be considered as a full confinement strategy, but instead should be viewed as an additional layer of security.</dd> 
<dt><b>--user</b></dt> 
<dd>Causes <b>ovsdb-server</b> to run as a different user specified in &quot;user:group&quot;, thus dropping most of the root privileges. Short forms &quot;user&quot; and &quot;:group&quot; are also allowed, with current user or group are assumed respectively. Only daemons started by the root user accepts this argument.</dd>
<dd>On Linux, daemons will be granted CAP_IPC_LOCK and CAP_NET_BIND_SERVICES before dropping root privileges. Daemons that interact with a datapath, such as <b>ovs-vswitchd</b>, will be granted three additional capabilities, namely CAP_NET_ADMIN, CAP_NET_BROADCAST and CAP_NET_RAW. The capability change will apply even if the new user is root.</dd></dl> <h3>Logging Options</h3>
<dl> 
<dt><b>-v</b>[<i>spec</i>]</dt> 
<dd></dd> 
<dt><b>--verbose=</b>[<i>spec</i>]</dt> 
<dd>Sets logging levels. Without any <i>spec</i>, sets the log level for every module and destination to <b>dbg</b>. Otherwise, <i>spec</i> is a list of words separated by spaces or commas or colons, up to one from each category below:</dd>
</dl> <ul> <li>A valid module name, as displayed by the <b>vlog/list</b> command on <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8), limits the log level change to the specified module.</li> <li><b>syslog</b>, <b>console</b>, or <b>file</b>, to limit the log level change to only to the system log, to the console, or to a file, respectively. (If <b>--detach</b> is specified, <b>ovsdb-server</b> closes its standard file descriptors, so logging to the console will have no effect.)</li> <li><b>off</b>, <b>emer</b>, <b>err</b>, <b>warn</b>, <b>info</b>, or <b>dbg</b>, to control the log level. Messages of the given severity or higher will be logged, and messages of lower severity will be filtered out. <b>off</b> filters out all messages. See <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a definition of each log level.</li>
</ul> <dl> 
 
<dd>Case is not significant within <i>spec</i>.</dd> 
 
<dd>Regardless of the log levels set for <b>file</b>, logging to a file will not take place unless <b>--log-file</b> is also specified (see below).</dd> 
 
<dd>For compatibility with older versions of OVS, <b>any</b> is accepted as a word but has no effect.</dd> 
<dt><b>-v</b></dt> 
<dd></dd> 
<dt><b>--verbose</b></dt> 
<dd>Sets the maximum logging verbosity level, equivalent to <b>--verbose=dbg</b>.</dd> 
<dt><b>-vPATTERN:</b><i>destination</i><b>:</b><i>pattern</i></dt> 
<dd></dd> 
<dt><b>--verbose=PATTERN:</b><i>destination</i><b>:</b><i>pattern</i></dt> 
<dd>Sets the log pattern for <i>destination</i> to <i>pattern</i>. Refer to <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a description of the valid syntax for <i>pattern</i>.</dd> 
<dt><b>-vFACILITY:</b><i>facility</i></dt> 
<dd></dd> 
<dt><b>--verbose=FACILITY:</b><i>facility</i></dt> 
<dd>Sets the RFC5424 facility of the log message. <i>facility</i> can be one of <b>kern</b>, <b>user</b>, <b>mail</b>, <b>daemon</b>, <b>auth</b>, <b>syslog</b>, <b>lpr</b>, <b>news</b>, <b>uucp</b>, <b>clock</b>, <b>ftp</b>, <b>ntp</b>, <b>audit</b>, <b>alert</b>, <b>clock2</b>, <b>local0</b>, <b>local1</b>, <b>local2</b>, <b>local3</b>, <b>local4</b>, <b>local5</b>, <b>local6</b> or <b>local7</b>. If this option is not specified, <b>daemon</b> is used as the default for the local system syslog and <b>local0</b> is used while sending a message to the target provided via the <b>--syslog-target</b> option.</dd>
</dl>
<dl> 
<dt><b>--log-file</b>[<b>=</b><i>file</i>]</dt> 
<dd>Enables logging to a file. If <i>file</i> is specified, then it is used as the exact name for the log file. The default log file name used if <i>file</i> is omitted is <b>/var/log/openvswitch/ovsdb-server.log</b>.</dd>
</dl>
<dl> 
<dt><b>--syslog-target=</b><i>host</i><b>:</b><i>port</i></dt> 
<dd>Send syslog messages to UDP <i>port</i> on <i>host</i>, in addition to the system syslog. The <i>host</i> must be a numerical IP address, not a hostname.</dd> 
<dt><b>--syslog-method=</b><i>method</i></dt> 
<dd>Specify <i>method</i> how syslog messages should be sent to syslog daemon. Following forms are supported:</dd>
</dl> <ul> <li><b>libc</b>, use libc <b>syslog()</b> function. Downside of using this options is that libc adds fixed prefix to every message before it is actually sent to the syslog daemon over <b>/dev/log</b> UNIX domain socket.</li> <li><b>unix:</b><i>file</i>, use UNIX domain socket directly. It is possible to specify arbitrary message format with this option. However, <b>rsyslogd 8.9</b> and older versions use hard coded parser function anyway that limits UNIX domain socket use. If you want to use arbitrary message format with older <b>rsyslogd</b> versions, then use UDP socket to localhost IP address instead.</li> <li><b>udp:</b><i>ip</i>:<i>port</i>, use UDP socket. With this method it is possible to use arbitrary message format also with older <b>rsyslogd</b>. When sending syslog messages over UDP socket extra precaution needs to be taken into account, for example, syslog daemon needs to be configured to listen on the specified UDP port, accidental iptables rules could be interfering with local syslog traffic and there are some security considerations that apply to UDP sockets, but do not apply to UNIX domain sockets.</li> <li><b>null</b>, discards all messages logged to syslog.</li>
</ul> <div>The default is taken from the <b>OVS_SYSLOG_METHOD</b> environment variable; if it is unset, the default is <b>libc</b>.</div> <h3>Active-Backup Options</h3>
<p>These options support the <b>ovsdb-server</b> active-backup service model and database replication. These options apply only to databases in the format used for standalone and active-backup databases, which is the database format created by <b>ovsdb-tool create</b>. By default, when it serves a database in this format, <b>ovsdb-server</b> runs as a standalone server. These options can configure it for active-backup use:</p>
<ul> <li>Use <b>--sync-from=</b><i>server</i> to start the server in the backup role, replicating data from <i>server</i>. When <b>ovsdb-server</b> is running as a backup server, it rejects all transactions that can modify the database content, including lock commands. The same form can be used to configure the local database as a replica of <i>server</i>.</li> <li>Use <b>--sync-from=</b><i>server</i><b> --active</b> to start the server in the active role, but prepared to switch to the backup role in which it would replicate data from <i>server</i>. When <b>ovsdb-server</b> runs in active mode, it allows all transactions, including those that modify the database.</li>
</ul>
<p>At runtime, management commands can change a server's role and otherwise manage active-backup features. See <b>Active-Backup Commands</b>, below, for more information.</p>
<dl> 
<dt><b>--sync-from=</b><i>server</i></dt> 
<dd>Sets up <b>ovsdb-server</b> to synchronize its databases with the databases in <i>server</i>, which must be an active connection method in one of the forms documented in <b><a href="/docs/linux/man/1-ovsdb-client/">ovsdb-client</a></b>(1). Every transaction committed by <i>server</i> will be replicated to <b>ovsdb-server</b>. This option makes <b>ovsdb-server</b> start as a backup server; add <b>--active</b> to make it start as an active server.</dd> 
<dt><b>--sync-exclude-tables=</b><i>db</i><b>:</b><i>table</i>[<b>,</b><i>db</i><b>:</b><i>table</i>]...</dt> 
<dd>Causes the specified tables to be excluded from replication.</dd> 
<dt><b>--active</b></dt> 
<dd>By default, <b>--sync-from</b> makes <b>ovsdb-server</b> start up as a backup for <i>server</i>. With <b>--active</b>, however, <b>ovsdb-server</b> starts as an active server. Use this option to allow the syncing options to be specified using command line options, yet start the server, as the default, active server. To switch the running server to backup mode, use <b>ovs-appctl(1)</b> to execute the <b>ovsdb-server/connect-active-ovsdb-server</b> command.</dd>
</dl>
<p>These options are mutually exclusive with the <b>--config-file</b>.</p> <h3>Public Key Infrastructure Options</h3>
<p>The options described below for configuring the SSL public key infrastructure accept a special syntax for obtaining their configuration from the database. If any of these options is given <b>db:</b><i>db</i><b>,</b><i>table</i><b>,</b><i>column</i> as its argument, then the actual file name is read from the specified <i>column</i> in <i>table</i> within the <i>db</i> database. The <i>column</i> must have type string or set of strings. The first nonempty string in the table is taken as the file name. (This means that ordinarily there should be at most one row in <i>table</i>.)</p>
<dl> 
<dt><b>-p</b> <i>privkey.pem</i></dt> 
<dd></dd> 
<dt><b>--private-key=</b><i>privkey.pem</i></dt> 
<dd>Specifies a PEM file containing the private key used as <b>ovsdb-server</b>'s identity for outgoing SSL/TLS connections.</dd> 
<dt><b>-c</b> <i>cert.pem</i></dt> 
<dd></dd> 
<dt><b>--certificate=</b><i>cert.pem</i></dt> 
<dd>Specifies a PEM file containing a certificate that certifies the private key specified on <b>-p</b> or <b>--private-key</b> to be trustworthy. The certificate must be signed by the certificate authority (CA) that the peer in SSL/TLS connections will use to verify it.</dd> 
<dt><b>-C</b> <i>cacert.pem</i></dt> 
<dd></dd> 
<dt><b>--ca-cert=</b><i>cacert.pem</i></dt> 
<dd>Specifies a PEM file containing the CA certificate that <b>ovsdb-server</b> should use to verify certificates presented to it by SSL/TLS peers. (This may be the same certificate that SSL/TLS peers use to verify the certificate specified on <b>-c</b> or <b>--certificate</b>, or it may be a different one, depending on the PKI design in use.)</dd> 
<dt><b>-C none</b></dt> 
<dd></dd> 
<dt><b>--ca-cert=none</b></dt> 
<dd>Disables verification of certificates presented by SSL/TLS peers. This introduces a security risk, because it means that certificates cannot be verified to be those of known trusted hosts.</dd> 
<dt><b>--ssl-server-name=</b><i>servername</i></dt> 
<dd>Specifies the server name to use for TLS Server Name Indication (SNI). By default, the hostname from the connection string is used for SNI. This option allows overriding the SNI hostname, which is useful when connecting through proxies or service meshes where the connection endpoint differs from the intended server name.</dd> 
<dt><b>--bootstrap-ca-cert=</b><i>cacert.pem</i></dt> 
<dd>When <i>cacert.pem</i> exists, this option has the same effect as <b>-C</b> or <b>--ca-cert</b>. If it does not exist, then <b>ovsdb-server</b> will attempt to obtain the CA certificate from the SSL/TLS peer on its first SSL/TLS connection and save it to the named PEM file. If it is successful, it will immediately drop the connection and reconnect, and from then on all SSL/TLS connections must be authenticated by a certificate signed by the CA certificate thus obtained.</dd> 
 
<dd><b>This option exposes the SSL/TLS connection to a man-in-the-middle</b> <b>attack obtaining the initial CA certificate</b>, but it may be useful for bootstrapping.</dd> 
 
<dd>This option is only useful if the SSL/TLS peer sends its CA certificate as part of the SSL/TLS certificate chain. SSL/TLS protocols do not require the server to send the CA certificate.</dd> 
 
<dd>This option is mutually exclusive with <b>-C</b> and <b>--ca-cert</b>.</dd> 
<dt><b>--peer-ca-cert=</b><i>peer-cacert.pem</i></dt> 
<dd>Specifies a PEM file that contains one or more additional certificates to send to SSL/TLS peers. <i>peer-cacert.pem</i> should be the CA certificate used to sign <b>ovsdb-server</b>'s own certificate, that is, the certificate specified on <b>-c</b> or <b>--certificate</b>. If <b>ovsdb-server</b>'s certificate is self-signed, then <b>--certificate</b> and <b>--peer-ca-cert</b> should specify the same file.</dd> 
 
<dd>This option is not useful in normal operation, because the SSL/TLS peer must already have the CA certificate for the peer to have any confidence in <b>ovsdb-server</b>'s identity. However, this offers a way for a new installation to bootstrap the CA certificate on its first SSL/TLS connection.</dd>
</dl> <h3>SSL Connection Options</h3>
<dl> 
<dt><b>--ssl-protocols=</b><i>protocols</i></dt> 
<dd>Specifies a range or a comma- or space-delimited list of the SSL/TLS protocols <b>ovsdb-server</b> will enable for SSL/TLS connections. Supported <i>protocols</i> include <b>TLSv1.2</b> and <b>TLSv1.3</b>. Ranges can be provided in a form of two protocol names separated with a dash, or as a single protocol name with a plus sign. For example, use <b>TLSv1.2-TLSv1.3</b> to allow <b>TLSv1.2</b> and <b>TLSv1.3</b>. Use <b>TLSv1.2+</b> to allow <b>TLSv1.2</b> and any later protocol. The option accepts a list of protocols or exactly one range. The range is a preferred way of specifying protocols and the option always behaves as if the range between the minimum and the maximum specified version is provided, i.e., if the option is set to <b>TLSv1.X,TLSv1.(X+2)</b>, the <b>TLSv1.(X+1)</b> will also be enabled as if it was a range. Regardless of order, the highest protocol supported by both sides will be chosen when making the connection. The default when this option is omitted is <b>TLSv1.2</b> or later.</dd> 
<dt><b>--ssl-ciphers=</b><i>ciphers</i></dt> 
<dd>Specifies, in OpenSSL cipher string format, the ciphers <b>ovsdb-server</b> will support for SSL/TLS connections with TLSv1.2. The default when this option is omitted is <b>DEFAULT:@SECLEVEL=2</b>.</dd> 
<dt><b>--ssl-ciphersuites=</b><i>ciphersuites</i></dt> 
<dd>Specifies, in OpenSSL ciphersuite string format, the ciphersuites <b>ovsdb-server</b> will support for SSL/TLS connections with TLSv1.3 and later. Default value from OpenSSL will be used when this option is omitted.</dd>
</dl> <h3>Other Options</h3>
<dl> 
<dt><b>--unixctl=</b><i>socket</i></dt> 
<dd>Sets the name of the control socket on which <b>ovsdb-server</b> listens for runtime management commands (see <b>RUNTIME MANAGEMENT COMMANDS</b>, below). If <i>socket</i> does not begin with <b>/</b>, it is interpreted as relative to <b>/var/run/openvswitch</b>. If <b>--unixctl</b> is not used at all, the default socket is <b>/var/run/openvswitch/ovsdb-server.</b><i>pid</i><b>.ctl</b>, where <i>pid</i> is <b>ovsdb-server</b>'s process ID.</dd> 
 
<dd>Specifying <b>none</b> for <i>socket</i> disables the control socket feature.</dd> 
<dt><b>--record[=</b><i>directory</i>]</dt> 
<dd>Sets the process in &quot;recording&quot; mode, in which it will record all the connections, data from streams (Unix domain and network sockets) and some other important necessary bits, so they could be replayed later. Recorded data is stored in replay files in specified <i>directory</i>. If <i>directory</i> does not begin with <b>/</b>, it is interpreted as relative to <b>/var/run/openvswitch</b>. If <i>directory</i> is not specified, <b>/var/run/openvswitch</b> will be used.</dd> 
<dt><b>--replay[=</b><i>directory</i>]</dt> 
<dd>Sets the process in &quot;replay&quot; mode, in which it will read information about connections, data from streams (Unix domain and network sockets) and some other necessary bits directly from replay files instead of using real sockets. Replay files from the <i>directory</i> will be used. If <i>directory</i> does not begin with <b>/</b>, it is interpreted as relative to <b>/var/run/openvswitch</b>. If <i>directory</i> is not specified, <b>/var/run/openvswitch</b> will be used.</dd> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd>
</dl> <h2>RUNTIME MANAGEMENT COMMANDS</h2>
<p><b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) can send commands to a running <b>ovsdb-server</b> process. The currently supported commands are described below.</p> <h3><b>ovsdb-server</b> Commands</h3>
<p>These commands are specific to <b>ovsdb-server</b>.</p>
<dl> 
<dt><b>exit</b></dt> 
<dd>Causes <b>ovsdb-server</b> to gracefully terminate.</dd> 
<dt><b>ovsdb-server/compact</b> [<i>db</i>]</dt> 
<dd>Compacts database <i>db</i> in-place. If <i>db</i> is not specified, compacts every database in-place. A database is also compacted automatically when a transaction is logged if it is over 2 times as large as its previous compacted size (and at least 10 MB), but not before 100 commits have been added or 10 minutes have elapsed since the last compaction. It will also be compacted automatically after 24 hours since the last compaction if 100 commits were added regardless of its size.</dd> 
<dt><b>ovsdb-server/memory-trim-on-compaction</b> <i>on</i>|<i>off</i></dt> 
<dd>If this option is <i>on</i>, ovsdb-server will try to reclaim all unused heap memory back to the system after each successful database compaction to reduce the memory consumption of the process. <i>off</i> by default.</dd> 
<dt><b>ovsdb-server/reconnect</b></dt> 
<dd>Makes <b>ovsdb-server</b> drop all of the JSON-RPC connections to database clients and reconnect.</dd> 
 
<dd>This command might be useful for debugging issues with database clients.</dd> 
<dt><b>ovsdb-server/add-remote </b><i>remote</i></dt> 
<dd>Adds a remote, as if <b>--remote=</b><i>remote</i> had been specified on the <b>ovsdb-server</b> command line. (If <i>remote</i> is already a remote, this command succeeds without changing the configuration.)</dd> 
 
<dd>Mutually exclusive with the <b>--config-file</b> option.</dd> 
<dt><b>ovsdb-server/remove-remote </b><i>remote</i></dt> 
<dd>Removes the specified <i>remote</i> from the configuration, failing with an error if <i>remote</i> is not configured as a remote. This command only works with remotes that were named on <b>--remote</b> or <b>ovsdb-server/add-remote</b>, that is, it will not remove remotes added indirectly because they were read from the database by configuring a <b>db:</b><i>db</i><b>,</b><i>table</i><b>,</b><i>column</i> remote. (You can remove a database source with <b>ovsdb-server/remove-remote</b> <b></b><b>db:</b><i>db</i><b>,</b><i>table</i><b>,</b><i>column</i>, but not individual remotes found indirectly through the database.)</dd> 
 
<dd>Mutually exclusive with the <b>--config-file</b> option.</dd> 
<dt><b>ovsdb-server/list-remotes</b></dt> 
<dd>Outputs a list of the currently configured remotes named on <b>--remote</b> or <b>ovsdb-server/add-remote</b>, that is, it does not list remotes added indirectly because they were read from the database by configuring a <b>db:</b><i>db</i><b>,</b><i>table</i><b>,</b><i>column</i> remote.</dd> 
<dt><b>ovsdb-server/add-db </b><i>database</i></dt> 
<dd>Adds the <i>database</i> to the running <b>ovsdb-server</b>. <i>database</i> could be a database file or a relay description in the following format: <i>relay:schema_name:remote</i>. The database file must already have been created and initialized using, for example, <b>ovsdb-tool create</b>.</dd> 
 
<dd>Mutually exclusive with the <b>--config-file</b> option.</dd> 
<dt><b>ovsdb-server/remove-db </b><i>database</i></dt> 
<dd>Removes <i>database</i> from the running <b>ovsdb-server</b>. <i>database</i> must be a database name as listed by <b>ovsdb-server/list-dbs</b>.</dd> 
 
<dd>If a remote has been configured that points to the specified <i>database</i> (e.g. <b>--remote=db:</b><i>database</i><b>,</b>... on the command line), then it will be disabled until another database with the same name is added again (with <b>ovsdb-server/add-db</b>).</dd> 
 
<dd>Any public key infrastructure options specified through this database (e.g. <b>--private-key=db:</b><i>database,</i>... on the command line) will be disabled until another database with the same name is added again (with <b>ovsdb-server/add-db</b>).</dd> 
 
<dd>Mutually exclusive with the <b>--config-file</b> option.</dd> 
<dt><b>ovsdb-server/list-dbs</b></dt> 
<dd>Outputs a list of the currently configured databases added either through the command line or through the <b>ovsdb-server/add-db</b> command.</dd> 
<dt><b>ovsdb-server/tlog-set </b><i>database</i>:<i>table</i> <i>on</i>|<i>off</i></dt> 
<dd>Enables or disables logging of all operations executed on the specified database and table. Logs are generated at INFO level and are rate limtied.</dd> 
<dt><b>ovsdb-server/tlog-list</b></dt> 
<dd>Displays the logging state for all currently configured databases and tables.</dd>
</dl> <h3>Active-Backup Commands</h3>
<p>These commands query and update the role of <b>ovsdb-server</b> within an active-backup pair of servers. See <b>Active-Backup Options</b>, above, and <b>Active-Backup Database Service Model</b> in <b>ovsdb</b>(7) for more information.</p>
<p>All <b>Active-Backup Commands</b> that change the state of <b>ovsdb-server</b> are mutually exclusive with the <b>--config-file</b> option.</p>
<dl> 
<dt><b>ovsdb-server/set-active-ovsdb-server </b><i>server</i></dt> 
<dd>Sets the active <i>server</i> from which <b>ovsdb-server</b> connects through <b>ovsdb-server/connect-active-ovsdb-server</b>. This overrides the <b>--sync-from</b> command-line option.</dd> 
<dt><b>ovsdb-server/get-active-ovsdb-server</b></dt> 
<dd>Gets the active server from which <b>ovsdb-server</b> is currently synchronizing its databases.</dd> 
<dt><b>ovsdb-server/connect-active-ovsdb-server</b></dt> 
<dd>Switches the server to a backup role. The server starts synchronizing its databases with the active server specified by <b>ovsdb-server/set-active-ovsdb-server</b> (or the <b>--sync-from</b> command-line option) and closes all existing client connections, which requires clients to reconnect.</dd> 
<dt><b>ovsdb-server/disconnect-active-ovsdb-server</b></dt> 
<dd>Switches the server to an active role. The server stops synchronizing its databases with an active server and closes all existing client connections, which requires clients to reconnect.</dd> 
<dt><b>ovsdb-server/set-active-ovsdb-server-probe-interval </b><i>probe interval</i></dt> 
<dd>Sets the probe interval (in milli seconds) for the connection to active <i>server</i>.</dd> 
<dt><b>ovsdb-server/set-sync-exclude-tables </b><i>db</i><b>:</b><i>table</i>[<b>,</b><i>db</i><b>:</b><i>table</i>]...</dt> 
<dd>Sets the <i>table</i> within <i>db</i> that will be excluded from synchronization. This overrides the <b>--sync-exclude-tables</b> command-line option.</dd> 
<dt><b>ovsdb-server/get-sync-exclude-tables</b></dt> 
<dd>Gets the tables that are currently excluded from synchronization.</dd> 
<dt><b>ovsdb-server/sync-status</b></dt> 
<dd>Prints a summary of replication run time information. The <b>state</b> information is always provided, indicating whether the server is running in the <i>active</i> or the <i>backup</i> mode. For all databases with active-backup service model, replication connection status, which can be either <i>connecting</i>, <i>replicating</i> or <i>error</i>, are shown. When the connection is in <i>replicating</i> state, further output shows the tables that are currently excluded from replication.</dd>
</dl> <h3>Cluster Commands</h3>
<p>These commands support the <b>ovsdb-server</b> clustered service model. They apply only to databases in the format used for clustered databases, which is the database format created by <b>ovsdb-tool create-cluster</b> and <b>ovsdb-tool join-cluster</b>.</p>
<dl> 
<dt><b>cluster/cid </b><i>db</i></dt> 
<dd>Prints the cluster ID for <i>db</i>, which is a UUID that identifies the cluster. If <i>db</i> is a database newly created by <b>ovsdb-tool cluster-join</b> that has not yet successfully joined its cluster, and <b>--cid</b> was not specified on the <b>cluster-join</b> command line, then this command will report an error because the cluster ID is not yet known.</dd> 
<dt><b>cluster/sid </b><i>db</i></dt> 
<dd>Prints the server ID for <i>db</i>, which is a UUID that identifies this server within the cluster.</dd> 
<dt><b>cluster/status </b><i>db</i></dt> 
<dd>Prints this server's status within the cluster and the status of its connections to other servers in the cluster.</dd> 
<dt><b>cluster/leave </b><i>db</i></dt> 
<dd>This command starts the server gracefully removing itself from its cluster. At least one server must remain, and the cluster must be healthy, that is, over half of the cluster's servers must be up.</dd> 
 
<dd>When the server successfully leaves the cluster, it stops serving <i>db</i>, as if <b>ovsdb-server/remove-db </b><i>db</i> had been executed.</dd> 
 
<dd>Use <b>ovsdb-client wait</b> (see <b><a href="/docs/linux/man/1-ovsdb-client/">ovsdb-client</a></b>(1)) to wait until the server has left the cluster.</dd> 
 
<dd>Once a server leaves a cluster, it may never rejoin it. Instead, create a new server and join it to the cluster.</dd> 
 
<dd>Note that removing the server from the cluster alters the total size of the cluster. For example, if you remove two servers from a three server cluster, then the &quot;cluster&quot; becomes a single functioning server. This does not result in a three server cluster that lacks quorum.</dd> 
<dt><b>cluster/kick </b><i>db server</i></dt> 
<dd>Start graceful removal of <i>server</i> from <i>db</i>'s cluster, like <b>cluster/leave</b>, except that it can remove any server, not just this one.</dd> 
 
<dd><i>server</i> may be a server ID, as printed by <b>cluster/sid</b>, or the server's local network address as passed to <b>ovsdb-tool</b>'s <b>create-cluster</b> or <b>join-cluster</b> command. Use <b>cluster/status</b> to see a list of cluster members.</dd> 
<dt><b>cluster/change-election-timer </b><i>db time</i></dt> 
<dd>Change the leader election timeout base value of the cluster, in milliseconds.</dd> 
 
<dd>Leader election will be initiated by a follower if there is no heartbeat received from the leader within this time plus a random time within 1 second.</dd> 
 
<dd>The default value is 1000, if not changed with this command. This command can be used to adjust the value when necessary, according to the expected load and response time of the servers.</dd> 
 
<dd>This command must be executed on the leader. It initiates the change to the cluster. To see if the change takes effect (committed), use <b>cluster/status</b> to show the current setting. Once a change is committed, it persists at server restarts.</dd> 
<dt><b>cluster/set-backlog-threshold </b><i>db</i> <i>n_msgs</i> <i>n_bytes</i></dt> 
<dd>Sets the backlog limits for <i>db</i>'s RAFT connections to a maximum of <i>n_msgs</i> messages or <i>n_bytes</i> bytes. If the backlog on one of the connections reaches the limit, it will be disconnected (and re-established). Values are checked only if the backlog contains more than 50 messages.</dd>
</dl> <h3>VLOG COMMANDS</h3>
<p>These commands manage <b>ovsdb-server</b>'s logging settings.</p>
<dl> 
<dt><b>vlog/set</b> [<i>spec</i>]</dt> 
<dd>Sets logging levels. Without any <i>spec</i>, sets the log level for every module and destination to <b>dbg</b>. Otherwise, <i>spec</i> is a list of words separated by spaces or commas or colons, up to one from each category below:</dd>
</dl> <ul> <li>A valid module name, as displayed by the <b>vlog/list</b> command on <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8), limits the log level change to the specified module.</li> <li><b>syslog</b>, <b>console</b>, or <b>file</b>, to limit the log level change to only to the system log, to the console, or to a file, respectively.</li> <li><b>off</b>, <b>emer</b>, <b>err</b>, <b>warn</b>, <b>info</b>, or <b>dbg</b>, to control the log level. Messages of the given severity or higher will be logged, and messages of lower severity will be filtered out. <b>off</b> filters out all messages. See <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a definition of each log level.</li>
</ul> <div>Case is not significant within <i>spec</i>. 
 
Regardless of the log levels set for <b>file</b>, logging to a file will not take place unless <b>ovsdb-server</b> was invoked with the <b>--log-file</b> option. 
 
For compatibility with older versions of OVS, <b>any</b> is accepted as a word but has no effect.</div><dl> 
<dt><b>vlog/set PATTERN:</b><i>destination</i><b>:</b><i>pattern</i></dt> 
<dd>Sets the log pattern for <i>destination</i> to <i>pattern</i>. Refer to <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a description of the valid syntax for <i>pattern</i>.</dd> 
<dt><b>vlog/list</b></dt> 
<dd>Lists the supported logging modules and their current levels.</dd> 
<dt><b>vlog/list-pattern</b></dt> 
<dd>Lists logging patterns used for each destination.</dd> 
<dt><b>vlog/close</b></dt> 
<dd>Causes <b>ovsdb-server</b> to close its log file, if it is open. (Use <b>vlog/reopen</b> to reopen it later.)</dd> 
<dt><b>vlog/reopen</b></dt> 
<dd>Causes <b>ovsdb-server</b> to close its log file, if it is open, and then reopen it. (This is useful after rotating log files, to cause a new log file to be used.)</dd> 
 
<dd>This has no effect unless <b>ovsdb-server</b> was invoked with the <b>--log-file</b> option.</dd> 
<dt><b>vlog/disable-rate-limit </b>[<i>module</i>]...</dt> 
<dd></dd> 
<dt><b>vlog/enable-rate-limit </b>[<i>module</i>]...</dt> 
<dd>By default, <b>ovsdb-server</b> limits the rate at which certain messages can be logged. When a message would appear more frequently than the limit, it is suppressed. This saves disk space, makes logs easier to read, and speeds up execution, but occasionally troubleshooting requires more detail. Therefore, <b>vlog/disable-rate-limit</b> allows rate limits to be disabled at the level of an individual log module. Specify one or more module names, as displayed by the <b>vlog/list</b> command. Specifying either no module names at all or the keyword <b>any</b> disables rate limits for every log module.</dd> 
 
<dd>The <b>vlog/enable-rate-limit</b> command, whose syntax is the same as <b>vlog/disable-rate-limit</b>, can be used to re-enable a rate limit that was previously disabled.</dd>
</dl> <h3>MEMORY COMMANDS</h3>
<p>These commands report memory usage.</p>
<dl> 
<dt><b>memory/show</b></dt> 
<dd>Displays some basic statistics about <b>ovsdb-server</b>'s memory usage. <b>ovsdb-server</b> also logs this information soon after startup and periodically as its memory consumption grows.</dd>
</dl> <h3>COVERAGE COMMANDS</h3>
<p>These commands manage <b>ovsdb-server</b>'s ``coverage counters,'' which count the number of times particular events occur during a daemon's runtime. In addition to these commands, <b>ovsdb-server</b> automatically logs coverage counter values, at <b>INFO</b> level, when it detects that the daemon's main loop takes unusually long to run.</p>
<p>Coverage counters are useful mainly for performance analysis and debugging.</p>
<dl> 
<dt><b>coverage/show</b></dt> 
<dd>Displays the averaged per-second rates for the last few seconds, the last minute and the last hour, and the total counts of all of the coverage counters.</dd> 
<dt><b>coverage/read-counter</b> <i>counter</i></dt> 
<dd>Displays the total count for the given coverage <i>counter</i>.</dd>
</dl> <h2>BUGS</h2>
<p>In Open vSwitch before version 2.4, when <b>ovsdb-server</b> sent JSON-RPC error responses to some requests, it incorrectly formulated them with the <b>result</b> and <b>error</b> swapped, so that the response appeared to indicate success (with a nonsensical result) rather than an error. The requests that suffered from this problem were:</p>
<dl> 
<dt><b>transact</b></dt> 
<dd></dd> 
<dt><b>get_schema</b></dt> 
<dd>Only if the request names a nonexistent database.</dd> 
<dt><b>monitor</b></dt> 
<dd></dd> 
<dt><b>lock</b></dt> 
<dd></dd> 
<dt><b>unlock</b></dt> 
<dd>In all error cases.</dd>
</dl>
<p>Of these cases, the only error that a well-written application is likely to encounter in practice is <b>monitor</b> of tables or columns that do not exist, in an situation where the application has been upgraded but the old database schema is still temporarily in use. To handle this situation gracefully, we recommend that clients should treat a <b>monitor</b> response with a <b>result</b> that contains an <b>error</b> key-value pair as an error (assuming that the database being monitored does not contain a table named <b>error</b>).</p> <h2>SEE ALSO</h2>
<p><b>ovsdb</b>(7), <b><a href="/docs/linux/man/1-ovsdb-tool/">ovsdb-tool</a></b>(1), <b>ovsdb-server</b>(5), <b>ovsdb-server</b>(7).</p>
