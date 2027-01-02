---
title: "ovn-northd(8)"
name: "ovn-northd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-northd/"
description: "ovn-northd – Open Virtual Network central control daemon"
---

<p>ovn-northd – Open Virtual Network central control daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-northd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovn-northd</b> is a centralized daemon responsible for translating the high-level OVN configuration into logical configuration consumable by daemons such as <b>ovn-controller</b>. It translates the logical network configuration in terms of conventional network concepts, taken from the OVN Northbound Database (see <b>ovn-nb</b>(5)), into logical datapath flows in the OVN Southbound Database (see <b>ovn-sb</b>(5)) below it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ovnnb-db=</b><i>database</i><b></b></dt> 
<dd>The OVSDB database containing the OVN Northbound Database. If the <b>OVN_NB_DB</b> environment variable is set, its value is used as the default. Otherwise, the default is <b>unix:/ovnnb_db.sock</b>.</dd> 
<dt><b>--ovnsb-db=</b><i>database</i><b></b></dt> 
<dd>The OVSDB database containing the OVN Southbound Database. If the <b>OVN_SB_DB</b> environment variable is set, its value is used as the default. Otherwise, the default is <b>unix:/ovnsb_db.sock</b>.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Causes <b>ovn-northd</b> to start paused. In the paused state, <b>ovn-northd</b> does not apply any changes to the databases, although it continues to monitor them. For more information, see the <b>pause</b> command, under <b>Runtime Management</b> <b>Commands</b> below.</dd> 
<dt><b>--n-threads=</b><i>N</i><b></b></dt> 
<dd>In certain situations, it may be desirable to enable parallelization on a system to decrease latency (at the potential cost of increasing CPU usage).</dd>
<dd>This option will cause ovn-northd to use N threads when building logical flows, when N is within [2-256]. If N is 1, parallelization is disabled (default behavior). If N is less than 1, then N is set to 1, parallelization is disabled and a warning is logged. If N is more than 256, then N is set to 256, parallelization is enabled (with 256 threads) and a warning is logged.</dd></dl>
<dl> 
<dt><b>--dump-inc-proc-graph</b>[<b>=</b><i>node</i><b></b>]</dt> 
<dd>Dump the incremental processing engine graph representation in DOT format to stdout at startup and then exit. If <i>node</i> is specified, only the subgraph rooted at that engine node is printed.</dd>
</dl>
<p><i>database</i> in the above options must be an OVSDB active or passive connection method, as described in <b><a href="/docs/linux/man/7-ovsdb/">ovsdb</a></b>(7).</p> <h3>Daemon Options</h3>
<dl> 
<dt><b>--pidfile</b>[<b>=</b><i>pidfile</i>]</dt> 
<dd>Causes a file (by default, <b></b><i>program</i><b>.pid</b>) to be created indicating the PID of the running process. If the <i>pidfile</i> argument is not specified, or if it does not begin with <b>/</b>, then it is created in <b></b>.</dd>
<dd>If <b>--pidfile</b> is not specified, no pidfile is created.</dd></dl>
<dl> 
<dt><b>--overwrite-pidfile</b></dt> 
<dd>By default, when <b>--pidfile</b> is specified and the specified pidfile already exists and is locked by a running process, the daemon refuses to start. Specify <b>--overwrite-pidfile</b> to cause it to instead overwrite the pidfile.</dd>
<dd>When <b>--pidfile</b> is not specified, this option has no effect.</dd></dl>
<dl> 
<dt><b>--detach</b></dt> 
<dd>Runs this program as a background process. The process forks, and in the child it starts a new session, closes the standard file descriptors (which has the side effect of disabling logging to the console), and changes its current directory to the root (unless <b>--no-chdir</b> is specified). After the child completes its initialization, the parent exits.</dd> 
<dt><b>--monitor</b></dt> 
<dd>Creates an additional process to monitor this program. If it dies due to a signal that indicates a programming error (<b>SIGABRT</b>, <b>SIGALRM</b>, <b>SIGBUS</b>, <b>SIGFPE</b>, <b>SIGILL</b>, <b>SIGPIPE</b>, <b>SIGSEGV</b>, <b>SIGXCPU</b>, or <b>SIGXFSZ</b>) then the monitor process starts a new copy of it. If the daemon dies or exits for another reason, the monitor process exits.</dd>
<dd>This option is normally used with <b>--detach</b>, but it also functions without it.</dd></dl>
<dl> 
<dt><b>--no-chdir</b></dt> 
<dd>By default, when <b>--detach</b> is specified, the daemon changes its current working directory to the root directory after it detaches. Otherwise, invoking the daemon from a carelessly chosen directory would prevent the administrator from unmounting the file system that holds that directory.</dd>
<dd>Specifying <b>--no-chdir</b> suppresses this behavior, preventing the daemon from changing its current working directory. This may be useful for collecting core files, since it is common behavior to write core dumps into the current working directory and the root directory is not a good directory to use.</dd> 
 
<dd>This option has no effect when <b>--detach</b> is not specified.</dd></dl>
<dl> 
<dt><b>--no-self-confinement</b></dt> 
<dd>By default this daemon will try to self-confine itself to work with files under well-known directories determined at build time. It is better to stick with this default behavior and not to use this flag unless some other Access Control is used to confine daemon. Note that in contrast to other access control implementations that are typically enforced from kernel-space (e.g. DAC or MAC), self-confinement is imposed from the user-space daemon itself and hence should not be considered as a full confinement strategy, but instead should be viewed as an additional layer of security.</dd> 
<dt><b>--user=</b><i>user</i><b>:</b><i>group</i></dt> 
<dd>Causes this program to run as a different user specified in <i>user</i><b>:</b><i>group</i>, thus dropping most of the root privileges. Short forms <i>user</i> and <b>:</b><i>group</i> are also allowed, with current user or group assumed, respectively. Only daemons started by the root user accepts this argument.</dd>
<dd>On Linux, daemons will be granted <b>CAP_IPC_LOCK</b> and <b>CAP_NET_BIND_SERVICES</b> before dropping root privileges. Daemons that interact with a datapath, such as <b>ovs-vswitchd</b>, will be granted three additional capabilities, namely <b>CAP_NET_ADMIN</b>, <b>CAP_NET_BROADCAST</b> and <b>CAP_NET_RAW</b>. The capability change will apply even if the new user is root.</dd></dl> <h3>Logging Options</h3>
<dl> 
<dt><b>-v</b>[<i>spec</i>]</dt> 
<dd></dd> 
<dt><b>--verbose=</b>[<i>spec</i>]</dt> 
<dd>Sets logging levels. Without any <i>spec</i>, sets the log level for every module and destination to <b>dbg</b>. Otherwise, <i>spec</i> is a list of words separated by spaces or commas or colons, up to one from each category below:</dd>
</dl> <ul> <li>A valid module name, as displayed by the <b>vlog/list</b> command on <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8), limits the log level change to the specified module.</li> <li><b>syslog</b>, <b>console</b>, or <b>file</b>, to limit the log level change to only to the system log, to the console, or to a file, respectively. (If <b>--detach</b> is specified, the daemon closes its standard file descriptors, so logging to the console will have no effect.)</li> <li><b>off</b>, <b>emer</b>, <b>err</b>, <b>warn</b>, <b>info</b>, or <b>dbg</b>, to control the log level. Messages of the given severity or higher will be logged, and messages of lower severity will be filtered out. <b>off</b> filters out all messages. See <b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a></b>(8) for a definition of each log level.</li>
</ul> <dl> 
 
<dd>Case is not significant within <i>spec</i>.</dd> 
 
<dd>Regardless of the log levels set for <b>file</b>, logging to a file will not take place unless <b>--log-file</b> is also specified (see below).</dd> 
 
<dd>For compatibility with older versions of OVS, <b>any</b> is accepted as a word but has no effect.</dd>
</dl>
<dl> 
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
<dt><b>--log-file</b>[<b>=</b><i>file</i>]</dt> 
<dd>Enables logging to a file. If <i>file</i> is specified, then it is used as the exact name for the log file. The default log file name used if <i>file</i> is omitted is <b>/var/log/ovn/</b><i>program</i><b>.log</b>.</dd> 
<dt><b>--syslog-target=</b><i>host</i><b>:</b><i>port</i></dt> 
<dd>Send syslog messages to UDP <i>port</i> on <i>host</i>, in addition to the system syslog. The <i>host</i> must be a numerical IP address, not a hostname.</dd> 
<dt><b>--syslog-method=</b><i>method</i></dt> 
<dd>Specify <i>method</i> as how syslog messages should be sent to syslog daemon. The following forms are supported:</dd>
</dl> <ul> <li><b>libc</b>, to use the libc <b>syslog()</b> function. Downside of using this options is that libc adds fixed prefix to every message before it is actually sent to the syslog daemon over <b>/dev/log</b> UNIX domain socket.</li> <li><b>unix:</b><i>file</i><b></b>, to use a UNIX domain socket directly. It is possible to specify arbitrary message format with this option. However, <b>rsyslogd 8.9</b> and older versions use hard coded parser function anyway that limits UNIX domain socket use. If you want to use arbitrary message format with older <b>rsyslogd</b> versions, then use UDP socket to localhost IP address instead.</li> <li><b>udp:</b><i>ip</i><b>:</b><i>port</i><b></b>, to use a UDP socket. With this method it is possible to use arbitrary message format also with older <b>rsyslogd</b>. When sending syslog messages over UDP socket extra precaution needs to be taken into account, for example, syslog daemon needs to be configured to listen on the specified UDP port, accidental iptables rules could be interfering with local syslog traffic and there are some security considerations that apply to UDP sockets, but do not apply to UNIX domain sockets.</li> <li><b>null</b>, to discard all messages logged to syslog.</li>
</ul> <dl> 
 
<dd>The default is taken from the <b>OVS_SYSLOG_METHOD</b> environment variable; if it is unset, the default is <b>libc</b>.</dd>
</dl> <h3>PKI Options</h3>
<p>PKI configuration is required in order to use SSL/TLS for the connections to the Northbound and Southbound databases.</p> <dl> 
<dt><b>-p</b> <i>privkey.pem</i></dt> 
<dd></dd> 
<dt><b>--private-key=</b><i>privkey.pem</i></dt> 
<dd>Specifies a PEM file containing the private key used as identity for outgoing SSL/TLS connections.</dd> 
<dt><b>-c</b> <i>cert.pem</i></dt> 
<dd></dd> 
<dt><b>--certificate=</b><i>cert.pem</i></dt> 
<dd>Specifies a PEM file containing a certificate that certifies the private key specified on <b>-p</b> or <b>--private-key</b> to be trustworthy. The certificate must be signed by the certificate authority (CA) that the peer in SSL/TLS connections will use to verify it.</dd> 
<dt><b>-C</b> <i>cacert.pem</i></dt> 
<dd></dd> 
<dt><b>--ca-cert=</b><i>cacert.pem</i></dt> 
<dd>Specifies a PEM file containing the CA certificate for verifying certificates presented to this program by SSL/TLS peers. (This may be the same certificate that SSL/TLS peers use to verify the certificate specified on <b>-c</b> or <b>--certificate</b>, or it may be a different one, depending on the PKI design in use.)</dd> 
<dt><b>-C none</b></dt> 
<dd></dd> 
<dt><b>--ca-cert=none</b></dt> 
<dd>Disables verification of certificates presented by SSL/TLS peers. This introduces a security risk, because it means that certificates cannot be verified to be those of known trusted hosts.</dd> 
<dt><b>--ssl-server-name=</b><i>servername</i></dt> 
<dd>Specifies the server name to use for TLS Server Name Indication (SNI). By default, the hostname from the connection string is used for SNI. This option allows overriding the SNI hostname, which is useful when connecting through proxies or service meshes where the connection endpoint differs from the intended server name.</dd>
</dl> <h3>Other Options</h3>
<dl> 
<dt><b>--unixctl=</b><i>socket</i><b></b></dt> 
<dd>Sets the name of the control socket on which <b></b><i>program</i><b></b> listens for runtime management commands (see <i>RUNTIME MANAGEMENT COMMANDS,</i> below). If <i>socket</i> does not begin with <b>/</b>, it is interpreted as relative to <b></b>. If <b>--unixctl</b> is not used at all, the default socket is <b>/</b><i>program</i><b>.</b><i>pid</i><b>.ctl</b>, where <i>pid</i> is <b></b><i>program</i><b></b>’s process ID.</dd>
<dd>Specifying <b>none</b> for <i>socket</i> disables the control socket feature.</dd></dl>

<p><i>
</i></p>
<dl> 
<dt><b>-h</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message to the console.</dd> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Prints version information to the console.</dd>
</dl> <h2>RUNTIME MANAGEMENT COMMANDS</h2>
<p><b>ovn-appctl</b> can send commands to a running <b>ovn-northd</b> process. The currently supported commands are described below.</p> <dl> 
<dt><b>exit</b></dt> 
<dd>Causes <b>ovn-northd</b> to gracefully terminate.</dd> 
<dt><b>pause</b></dt> 
<dd>Pauses <b>ovn-northd</b>. When it is paused, <b>ovn-northd</b> receives changes from the Northbound and Southbound database changes as usual, but it does not send any updates. A paused <b>ovn-northd</b> also drops database locks, which allows any other non-paused instance of <b>ovn-northd</b> to take over.</dd> 
<dt><b>resume</b></dt> 
<dd>Resumes the ovn-northd operation to process Northbound and Southbound database contents and generate logical flows. This will also instruct ovn-northd to aspire for the lock on SB DB.</dd> 
<dt><b>is-paused</b></dt> 
<dd>Returns &quot;true&quot; if ovn-northd is currently paused, &quot;false&quot; otherwise.</dd> 
<dt><b>status</b></dt> 
<dd>Prints this server’s status. Status will be &quot;active&quot; if ovn-northd has acquired OVSDB lock on SB DB, &quot;standby&quot; if it has not or &quot;paused&quot; if this instance is paused.</dd> 
<dt><b>sb-cluster-state-reset</b></dt> 
<dd>Reset southbound database cluster status when databases are destroyed and rebuilt.</dd>
<dd>If all databases in a clustered southbound database are removed from disk, then the stored index of all databases will be reset to zero. This will cause ovn-northd to be unable to read or write to the southbound database, because it will always detect the data as stale. In such a case, run this command so that ovn-northd will reset its local index so that it can interact with the southbound database again.</dd></dl>
<dl> 
<dt><b>nb-cluster-state-reset</b></dt> 
<dd>Reset northbound database cluster status when databases are destroyed and rebuilt.</dd>
<dd>This performs the same task as <b>sb-cluster-state-reset</b> except for the northbound database client.</dd></dl>
<dl> 
<dt><b>parallel-build/set-n-threads</b> <i>N</i></dt> 
<dd>Set the number of threads used for building logical flows. When N is within [2-256], parallelization is enabled. When N is 1 parallelization is disabled. When N is less than 1 or more than 256, an error is returned. If ovn-northd fails to start parallelization (e.g. fails to setup semaphores), parallelization is disabled and an error is returned.</dd> 
<dt><b>parallel-build/get-n-threads</b></dt> 
<dd>Return the number of threads used for building logical flows.</dd> 
<dt><b>nb-connection-status</b></dt> 
<dd>Prints whether the connection to the OVN Northbound database is currently connected or not.</dd> 
<dt><b>sb-connection-status</b></dt> 
<dd>Prints whether the connection to the OVN Southbound database is currently connected or not.</dd> 
<dt><b>debug/chassis-features-list</b></dt> 
<dd>Lists the chassis feature flags and their current values as determined by <b>ovn-northd</b>. These features reflect the capabilities reported by the connected chassis.</dd> 
<dt><b>inc-engine/show-stats</b></dt> 
<dd>Display <b>ovn-northd</b> engine counters. For each engine node the following counters have been added:</dd>
</dl> <ul> <li><b>recompute</b></li> <li><b>compute</b></li> <li><b>abort</b></li>
</ul> <dl> 
<dt><b>inc-engine/show-stats</b> <i>engine_node_name</i> [<i>counter_name</i>]</dt> 
<dd>Display the <b>ovn-northd</b> engine counter(s) for the specified <i>engine_node_name</i>. <i>counter_name</i> is optional and can be one of <b>recompute</b>, <b>compute</b> or <b>abort</b>.</dd> 
<dt><b>inc-engine/clear-stats</b></dt> 
<dd>Reset <b>ovn-northd</b> engine counters.</dd> 
<dt><b>inc-engine/recompute</b></dt> 
<dd>Triggers a full recompute of the incremental processing engine on the next iteration.</dd> 
<dt><b>inc-engine/compute-log-timeout</b> <i>msecs</i></dt> 
<dd>Sets the timeout in milliseconds for logging engine compute events.</dd> 
<dt><b>inc-engine/list-stopwatches</b> [<i>node</i>]</dt> 
<dd>Lists the engine nodes and their change handler names. If <i>node</i> is specified, only the handlers for that engine node are listed.</dd> 
<dt><b>inc-engine/enable-stopwatch</b> [<i>node</i>]</dt> 
<dd>Enables the per-node and per-handler stopwatches in the incremental processing engine. If <i>node</i> is specified, only that node’s stopwatches are enabled; otherwise all nodes are affected. While enabled, every engine node recompute and change handler invocation is timed and the results can be viewed with the <b>stopwatch/show</b> command. Stopwatches are disabled by default because they add measurable CPU overhead.</dd> 
<dt><b>inc-engine/disable-stopwatch</b> [<i>node</i>]</dt> 
<dd>Disables the per-node and per-handler stopwatches in the incremental processing engine. If <i>node</i> is specified, only that node’s stopwatches are disabled; otherwise all nodes are affected. This is the default state.</dd>
</dl> <h2>ACTIVE-STANDBY FOR HIGH AVAILABILITY</h2>
<p>You may run <b>ovn-northd</b> more than once in an OVN deployment. When connected to a standalone or clustered DB setup, OVN will automatically ensure that only one of them is active at a time. If multiple instances of <b>ovn-northd</b> are running and the active <b>ovn-northd</b> fails, one of the hot standby instances of <b>ovn-northd</b> will automatically take over.</p> <h3>Active-Standby with multiple OVN DB servers</h3>
<p>You may run multiple OVN DB servers in an OVN deployment with:</p> <ul> <li>OVN DB servers deployed in active/passive mode with one active and multiple passive ovsdb-servers.</li> <li><b>ovn-northd</b> also deployed on all these nodes, using unix ctl sockets to connect to the local OVN DB servers.</li>
</ul> <p>In such deployments, the ovn-northds on the passive nodes will process the DB changes and compute logical flows to be thrown out later, because write transactions are not allowed by the passive ovsdb-servers. It results in unnecessary CPU usage.</p>
<p>With the help of runtime management command <b>pause</b>, you can pause <b>ovn-northd</b> on these nodes. When a passive node becomes master, you can use the runtime management command <b>resume</b> to resume the <b>ovn-northd</b> to process the DB changes.</p> <h2>LOGICAL FLOW TABLE STRUCTURE</h2>
<p>For a detailed description of the logical flow tables that <b>ovn-northd</b> populates in the <b>OVN_Southbound</b> database, including logical switch and router datapath pipelines and drop sampling behavior, see <b>ovn-logical-flows</b>(7).</p>
