---
title: "ovn-controller(8)"
name: "ovn-controller"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-controller/"
description: "ovn-controller – Open Virtual Network local controller"
---

<p>ovn-controller – Open Virtual Network local controller</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-controller [options] [ovs-database]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovn-controller</b> is the local controller daemon for OVN, the Open Virtual Network. It connects up to the OVN Southbound database (see <b>ovn-sb</b>(5)) over the OVSDB protocol, and down to the Open vSwitch database (see <b><a href="/docs/linux/man/5-ovs-vswitchd-conf-db/">ovs-vswitchd.conf.db</a></b>(5)) over the OVSDB protocol and to <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a></b>(8) via OpenFlow. Each hypervisor and software gateway in an OVN deployment runs its own independent copy of <b>ovn-controller</b>; thus, <b>ovn-controller</b>’s downward connections are machine-local and do not run over a physical network.</p> <h2>ACL LOGGING</h2>
<p>ACL log messages are logged through <b>ovn-controller</b>’s logging mechanism. ACL log entries have the module <b>acl_log</b> at log level <b>info</b>. Configuring logging is described below in the <b>Logging Options</b> section.</p> <h2>OPTIONS</h2> <h3>Daemon Options</h3>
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
</dl> <dl> 
<dt><b>--bootstrap-ca-cert=</b><i>cacert.pem</i></dt> 
<dd>When <i>cacert.pem</i> exists, this option has the same effect as <b>-C</b> or <b>--ca-cert</b>. If it does not exist, then the executable will attempt to obtain the CA certificate from the SSL/TLS peer on its first SSL/TLS connection and save it to the named PEM file. If it is successful, it will immediately drop the connection and reconnect, and from then on all SSL/TLS connections must be authenticated by a certificate signed by the CA certificate thus obtained.</dd>
<dd>This option exposes the SSL/TLS connection to a man-in-the-middle attack obtaining the initial CA certificate, but it may be useful for bootstrapping.</dd> 
 
<dd>This option is only useful if the SSL/TLS peer sends its CA certificate as part of the SSL/TLS certificate chain. SSL/TLS protocols do not require the server to send the CA certificate.</dd> 
 
<dd>This option is mutually exclusive with <b>-C</b> and <b>--ca-cert</b>.</dd></dl> <dl> 
<dt><b>--peer-ca-cert=</b><i>peer-cacert.pem</i></dt> 
<dd>Specifies a PEM file that contains one or more additional certificates to send to SSL/TLS peers. <i>peer-cacert.pem</i> should be the CA certificate used to sign the program’s own certificate, that is, the certificate specified on <b>-c</b> or <b>--certificate</b>. If the program’s certificate is self-signed, then <b>--certificate</b> and <b>--peer-ca-cert</b> should specify the same file.</dd>
<dd>This option is not useful in normal operation, because the SSL/TLS peer must already have the CA certificate for the peer to have any confidence in the program’s identity. However, this offers a way for a new installation to bootstrap the CA certificate on its first SSL/TLS connection.</dd></dl> <h3>Other Options</h3>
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
</dl> <h2>CONFIGURATION</h2>
<p><b>ovn-controller</b> retrieves most of its configuration information from the local Open vSwitch’s ovsdb-server instance. The default location is <b>db.sock</b> in the local Open vSwitch’s &quot;run&quot; directory. It may be overridden by specifying the <i>ovs-database</i> argument as an OVSDB active or passive connection method, as described in <b><a href="/docs/linux/man/7-ovsdb/">ovsdb</a></b>(7).</p>
<p><b>ovn-controller</b> assumes it gets configuration information from the following keys in the <b>Open_vSwitch</b> table of the local OVS instance:</p> <dl> 
<dt><b>external_ids:system-id</b></dt> 
<dd>The chassis name to use in the Chassis table. Changing the <b>system-id</b> while <b>ovn-controller</b> is running is not directly supported. Users have two options: either first gracefully stop <b>ovn-controller</b> or manually delete the stale <b>Chassis</b> and <b>Chassis_Private</b> records after changing the <b>system-id</b>. Note that the chassis name can also be provided via the <b>system-id-override</b> file in the local OVN &quot;etc&quot; directory or via the <b>-n</b> command-line option. The following precedence is used: first, the command-line option is read; if not present, the <b>system-id-override</b> file is read; if not present, then the name configured in the database is used.</dd> 
<dt><b>external_ids:hostname</b></dt> 
<dd>The hostname to use in the Chassis table.</dd> 
<dt><b>external_ids:ovn-bridge</b></dt> 
<dd>The integration bridge to which logical ports are attached. The default is <b>br-int</b>. If this bridge does not exist when ovn-controller starts, it will be created automatically with the default configuration suggested in <b>ovn-architecture</b>(7). When more than one controllers are running on the same host, <b>external_ids:ovn-bridge-CHASSIS_NAME</b> should be set for each of them, pointing to a unique bridge. This is required to avoid controllers stepping on each others’ feet.</dd> 
<dt><b>external_ids:ovn-bridge-datapath-type</b></dt> 
<dd>This configuration is optional. If set, then the datapath type of the integration bridge will be set to the configured value. If this option is not set, then <b>ovn-controller</b> will not modify the existing <b>datapath-type</b> of the integration bridge.</dd> 
<dt><b>external_ids:ovn-remote</b></dt> 
<dd>The OVN database that this system should connect to for its configuration, in one of the same forms documented above for the <i>ovs-database</i>.</dd> 
<dt><b>external_ids:ovn-monitor-all</b></dt> 
<dd>A boolean value that tells if <b>ovn-controller</b> should monitor all records of tables in the <b>OVN_Southbound</b>. If this option is set to <b>false</b>, ovn-controller will conditionally monitor only the records that are needed for the local chassis.</dd>
<dd>It is more efficient to set it to <b>true</b> in use cases where the chassis would anyway need to monitor most of the records in the <b>OVN_Southbound</b> database, which would save the overhead of conditions processing, especially for server side. Typically, set it to <b>true</b> for environments where all workloads need to be reachable from each other.</dd> 
 
<dd>NOTE: for efficiency and scalability in common scenarios <b>ovn-controller</b> unconditionally monitors all sub-ports (ports with <b>parent_port</b> set) regardless of the <b>ovn-monitor-all</b> value.</dd> 
 
<dd>Default value is <i>false</i>.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-remote-probe-interval</b></dt> 
<dd>The inactivity probe interval of the connection to the OVN database, in milliseconds. If the value is zero, it disables the connection keepalive feature.</dd>
<dd>If the value is nonzero, then it will be forced to a value of at least 1000 ms.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-encap-type</b></dt> 
<dd>The encapsulation type that a chassis should use to connect to this node. Multiple encapsulation types may be specified with a comma-separated list. Each listed encapsulation type will be paired with <b>ovn-encap-ip</b>.</dd>
<dd>Supported tunnel types for connecting hypervisors and gateways are <b>geneve</b> and <b>vxlan</b>.</dd> 
 
<dd>Due to the limited amount of metadata in <b>vxlan</b>, the capabilities and performance of connected gateways and hypervisors will be reduced versus other tunnel formats.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-encap-ip</b></dt> 
<dd>The IP address that a chassis should use to connect to this node using encapsulation types specified by <b>external_ids:ovn-encap-type</b>. Multiple encapsulation IPs may be specified with a comma-separated list.</dd>
<dd>In scenarios where multiple encapsulation IPs are present, distinct tunnels are established for each remote chassis. These tunnels are differentiated by setting unique <b>options:local_ip</b> and <b>options:remote_ip</b> values in the tunnel interface. When transmitting a packet to a remote chassis, the selection of local_ip is guided by the <b>Interface:external_ids:encap-ip</b> from the local OVSDB, corresponding to the VIF originating the packet, if specified. The <b>Interface:external_ids:encap-ip</b> setting of the VIF is also populated to the <b>Port_Binding</b> table in the OVN SB database via the <b>encap</b> column. Consequently, when a remote chassis needs to send a packet to a port-binding associated with this VIF, it utilizes the tunnel with the appropriate <b>options:remote_ip</b> that matches the <b>ip</b> in <b>Port_Binding:encap</b>. This mechanism is particularly beneficial for chassis with multiple physical interfaces designated for tunneling, where each interface is optimized for handling specific traffic associated with particular VIFs.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-encap-ip-default</b></dt> 
<dd>When <b>ovn-encap-ip</b> contains multiple IPs, this field indicates the default one.</dd> 
<dt><b>external_ids:ovn-encap-df_default</b></dt> 
<dd>indicates the DF flag handling of the encapulation. Set to <b>true</b> to set the DF flag for new data paths or <b>false</b> to clear the DF flag.</dd> 
<dt><b>external_ids:ovn-enable-flow-based-tunnels</b></dt> 
<dd>The boolean flag indicates if <b>ovn-controller</b> should use flow-based tunnels instead of port-based tunnels for overlay network connectivity. Default value is <b>false</b>.</dd>
<dd><b>Port-based tunnels</b> (default mode) create a dedicated tunnel port for each combination of remote chassis and local encap IP, while <b>Flow-based tunnels</b> create a single shared tunnel port for each tunnel type, and use OpenFlow <b>set_field</b> actions to dynamically set tunnel source and destination IP addresses per packet.</dd> 
 
<dd>This feature is experimental and is disabled by default. There are some known limitations to the feature:</dd></dl> <ul> <li>IPSec is not supported.</li> <li>BFD between tunnel endpoints is not supported, thus HA chassis (e.g. for Distributed Gateway Port redundancy) is not supported.</li>
</ul> <dl> 
<dt><b>external_ids:ovn-bridge-mappings</b></dt> 
<dd>A list of key-value pairs that map a physical network name to a local ovs bridge that provides connectivity to that network. An example value mapping two physical network names to two ovs bridges would be: <b>physnet1:br-eth0,physnet2:br-eth1</b>.</dd> 
<dt><b>external_ids:ovn-encap-csum</b></dt> 
<dd><b>ovn-encap-csum</b> indicates that encapsulation checksums can be transmitted and received with reasonable performance. It is a hint to senders transmitting data to this chassis that they should use checksums to protect OVN metadata. Set to <b>true</b> to enable or <b>false</b> to disable. Depending on the capabilities of the network interface card, enabling encapsulation checksum may incur performance loss. In such cases, encapsulation checksums can be disabled.</dd> 
<dt><b>external_ids:ovn-encap-tos</b></dt> 
<dd><b>ovn-encap-tos</b> indicates the value to be applied to OVN tunnel interface’s option:tos as specified in the Open_vSwitch database Interface table. Please refer to Open VSwitch Manual for details.</dd> 
<dt><b>external_ids:ovn-cms-options</b></dt> 
<dd>A list of options that will be consumed by the CMS Plugin and which specific to this particular chassis. An example would be: <b>cms_option1,cms_option2:foo</b>.</dd> 
<dt><b>external_ids:ovn-transport-zones</b></dt> 
<dd>The transport zone(s) that this chassis belongs to. Transport zones is a way to group different chassis so that tunnels are only formed between members of the same group(s). Multiple transport zones may be specified with a comma-separated list. For example: tz1,tz2,tz3.</dd>
<dd>If not set, the Chassis will be considered part of a default transport zone.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-chassis-mac-mappings</b></dt> 
<dd>A list of key-value pairs that map a chassis specific mac to a physical network name. An example value mapping two chassis macs to two physical network names would be: <b>physnet1:aa:bb:cc:dd:ee:ff,physnet2:a1:b2:c3:d4:e5:f6</b>. These are the macs that ovn-controller will replace a router port mac with, if packet is going from a distributed router port on vlan type logical switch.</dd> 
<dt><b>external_ids:ovn-is-interconn</b></dt> 
<dd>The boolean flag indicates if the chassis is used as an interconnection gateway.</dd> 
<dt><b>external_ids:ovn-match-northd-version</b></dt> 
<dd>The boolean flag indicates if <b>ovn-controller</b> needs to check <b>ovn-northd</b> version. If this flag is set to true and the <b>ovn-northd’s</b> version (reported in the Southbound database) doesn’t match with the <b>ovn-controller’s</b> internal version, then it will stop processing the southbound and local Open vSwitch database changes. The default value is considered false if this option is not defined.</dd> 
<dt><b>external_ids:ovn-enable-lflow-cache</b></dt> 
<dd>The boolean flag indicates if <b>ovn-controller</b> should enable/disable the logical flow in-memory cache it uses when processing Southbound database logical flow changes. By default caching is enabled.</dd> 
<dt><b>external_ids:ovn-limit-lflow-cache</b></dt> 
<dd>When used, this configuration value determines the maximum number of logical flow cache entries <b>ovn-controller</b> may create when the logical flow cache is enabled. By default the size of the cache is unlimited.</dd> 
<dt><b>external_ids:ovn-memlimit-lflow-cache-kb</b></dt> 
<dd>When used, this configuration value determines the maximum size of the logical flow cache (in KB) <b>ovn-controller</b> may create when the logical flow cache is enabled. By default the size of the cache is unlimited.</dd> 
<dt><b>external_ids:ovn-trim-limit-lflow-cache</b></dt> 
<dd>When used, this configuration value sets the minimum number of entries in the logical flow cache starting with which automatic memory trimming is performed. By default this is set to 10000 entries.</dd> 
<dt><b>external_ids:ovn-trim-wmark-perc-lflow-cache</b></dt> 
<dd>When used, this configuration value sets the percentage from the high watermark number of entries in the logical flow cache under which automatic memory trimming is performed. E.g., if the trim watermark percentage is set to 50%, automatic memory trimming happens only when the number of entries in the logical flow cache gets reduced to less than half of the last measured high watermark. By default this is set to 50.</dd> 
<dt><b>external_ids:ovn-trim-timeout-ms</b></dt> 
<dd>When used, this configuration value specifies the time, in milliseconds, since the last logical flow cache operation after which <b>ovn-controller</b> performs memory trimming regardless of how many entries there are in the cache. By default this is set to 30000 (30 seconds).</dd> 
<dt><b>external_ids:garp-max-timeout-sec</b></dt> 
<dd>When used, this configuration value specifies the maximum timeout (in seconds) between two consecutive GARP packets sent by <b>ovn-controller</b>. <b>ovn-controller</b> by default sends just 4 GARP packets with an exponential backoff timeout. Setting <b>external_ids:garp-max-timeout-sec</b> allows to cap for the exponential backoff used by <b>ovn-controller</b> to send GARPs packets.</dd> 
<dt><b>external_ids:arp-nd-max-timeout-sec</b></dt> 
<dd>When used, this configuration value specifies the maximum timeout (in seconds) between two consecutive ARP/ND packets sent by <b>ovn-controller</b> to resolve ECMP nexthop mac address. <b>ovn-controller</b> by default continuously sends ARP/ND packets. Setting <b>external_ids:arp-nd-max-timeout-sec</b> allows to cap for the exponential backoff used by <b>ovn-controller</b> <b></b> to send ARPs/NDs packets.</dd> 
<dt><b>external_ids:ovn-bridge-remote</b></dt> 
<dd>Connection to the OVN management bridge in OvS. It defaults to <b>unix:</b><i>br-int</i><b>.mgmt</b> when not specified.</dd> 
<dt><b>external_ids:ovn-bridge-remote-probe-interval</b></dt> 
<dd>The inactivity probe interval of the connection to the OVN management bridge, in milliseconds. It defaults to zero. If the value is zero, it disables the inactivity probe.</dd> 
<dt><b>external_ids:dynamic-routing-port-mapping</b></dt> 
<dd>This setting works together with the Northbound dynamic-routing-port-name option on Logical_Router_Ports. See the <b>ovn-nb</b>(5) for more details.</dd>
<dd>Note: When using the <b>routing-protocol-redirect</b> option with veth pairs on Linux systems, this mapping may not be necessary as <b>ovn-controller</b> can automatically discover the veth peer interface name. See the <b>routing-protocol-redirect</b> option documentation in <b>ovn-nb</b>(5) for details.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-cleanup-on-exit</b></dt> 
<dd>The boolean flag indicates if ovn-controller should perform cleanup on exit. In order to keep backward compatibility the <b>--restart</b> exit flag has priority over this flag.</dd> 
<dt><b>external_ids:ovn-evpn-vxlan-ports</b></dt> 
<dd>Comma separated list of UDP ports used as a destination port for the EVPN tunnels created by this ovn-controller.</dd> 
<dt><b>external_ids:ovn-evpn-local-ip</b></dt> 
<dd>IP address list used as a source addresses for the EVPN traffic leaving this OVN setup. The <b>ovn-evpn-local-ip</b> can be specified by the CMS according to the following syntax: <b>external_ids:ovn-evpn-local-ip=vni0-IPv4,vni1-IPv4,</b> <b>vni1-IPv6,IPv4,IPv6</b>, where if no VNI value is specified, OVN will use the provided IP as default IP.</dd>
</dl> <p>Most of configuration options listed above can also be set for a particular chassis name (see <b>external_ids:system-id </b> for more information). This can be achieved by setting <b>external_ids:option-[chassis]</b> instead of <b>external_ids:option</b>. For example, set <b>external_ids:ovn-encap-ip-otherhv</b> to use a particular IP address for the controller instance named <b>otherhv</b>. Name specific configuration options always override any global options set in the database.</p>
<p>Chassis-specific configuration options in the database plus the ability to configure the chassis name to use via the <b>system-id-override</b> file or command line allows to run multiple <b>ovn-controller</b> instances with unique chassis names on the same host using the same <b>vswitchd</b> instance. This may be useful when running a hybrid setup with more than one CMS managing ports on the host, or to use different datapath types on the same host. In order to support stateful features (ACLs, LBs, NAT) in multiple OVN deployments co-hosted on the same chassis, CMS also need to separate conntrack zone ranges between the co-hosted ovn-controllers through the <b>external_ids:ct-zone-range</b> configuration described in upcoming sections.</p>
<p><b>ovn-controller</b> reads the following values from the <b>Open_vSwitch</b> database of the local OVS instance:</p> <dl> 
<dt><b>datapath-type</b> from <b>Bridge</b> table</dt> 
<dd>This value is read from local OVS integration bridge row of <b>Bridge</b> table and populated in <b>other_config:datapath-type</b> of the <b>Chassis</b> table in the OVN_Southbound database.</dd> 
<dt><b>iface-types</b> from <b>Open_vSwitch</b> table</dt> 
<dd>This value is populated in <b>external_ids:iface-types</b> of the <b>Chassis</b> table in the OVN_Southbound database.</dd> 
<dt><b>private_key</b>, <b>certificate</b>, <b>ca_cert</b>, and <b>bootstrap_ca_cert</b> from <b>SSL</b> table</dt> 
<dd>These values provide the SSL/TLS configuration used for connecting to the OVN southbound database server when an SSL/TLS connection type is configured via <b>external_ids:ovn-remote</b>. Note that this SSL/TLS configuration can also be provided via command-line options, the configuration in the database takes precedence if both are present.</dd>
</dl> <h2>OPEN VSWITCH DATABASE USAGE</h2>
<p><b>ovn-controller</b> uses a number of <b>external_ids</b> keys in the Open vSwitch database to keep track of ports and interfaces. For proper operation, users should not change or clear these keys:</p> <dl> 
<dt><b>external_ids:ovn-chassis-id</b> in the <b>Port</b> table</dt> 
<dd>The presence of this key identifies a tunnel port within the integration bridge as one created by <b>ovn-controller</b> to reach a remote chassis. Its value is the chassis ID of the remote chassis.</dd> 
<dt><b>external_ids:ct-zone-range</b> in the <b>Open_vSwitch</b> table</dt> 
<dd>The presence of this key identifies a minimum and maximum values for ct-zone ids dynamically selected by ovn-controller (boundaries are included in the range). Minimum value is 1 while maximum value is 65535.</dd> 
<dt><b>external_ids:ct-zone-*</b> in the <b>Bridge</b> table</dt> 
<dd>Logical ports and gateway routers are assigned a connection tracking zone by <b>ovn-controller</b> for stateful services. To keep state across restarts of <b>ovn-controller</b>, these keys are stored in the integration bridge’s Bridge table. The name contains a prefix of <b>ct-zone-</b> followed by the name of the logical port or gateway router’s zone key. The value for this key identifies the zone used for this port.</dd> 
<dt><b>external_ids:ovn-localnet-port</b> in the <b>Port</b> table</dt> 
<dd>The presence of this key identifies a patch port as one created by <b>ovn-controller</b> to connect the integration bridge and another bridge to implement a <b>localnet</b> logical port. Its value is the name of the logical port with <b>type</b> set to <b>localnet</b> that the port implements. See <b>external_ids:ovn-bridge-mappings</b>, above, for more information.</dd>
<dd>Each <b>localnet</b> logical port is implemented as a pair of patch ports, one in the integration bridge, one in a different bridge, with the same <b>external_ids:ovn-localnet-port</b> value.</dd></dl>
<dl> 
<dt><b>external_ids:ovn-l2gateway-port</b> in the <b>Port</b> table</dt> 
<dd>The presence of this key identifies a patch port as one created by <b>ovn-controller</b> to connect the integration bridge and another bridge to implement a <b>l2gateway</b> logical port. Its value is the name of the logical port with <b>type</b> set to <b>l2gateway</b> that the port implements. See <b>external_ids:ovn-bridge-mappings</b>, above, for more information.</dd>
<dd>Each <b>l2gateway</b> logical port is implemented as a pair of patch ports, one in the integration bridge, one in a different bridge, with the same <b>external_ids:ovn-l2gateway-port</b> value.</dd></dl>
<dl> 
<dt><b>external-ids:ovn-l3gateway-port</b> in the <b>Port</b> table</dt> 
<dd>This key identifies a patch port as one created by <b>ovn-controller</b> to implement a <b>l3gateway</b> logical port. Its value is the name of the logical port with type set to <b>l3gateway</b>. This patch port is similar to the OVN logical patch port, except that <b>l3gateway</b> port can only be bound to a particular chassis.</dd> 
<dt><b>external-ids:ovn-logical-patch-port</b> in the <b>Port</b> table</dt> 
<dd>This key identifies a patch port as one created by <b>ovn-controller</b> to implement an OVN logical patch port within the integration bridge. Its value is the name of the OVN logical patch port that it implements.</dd> 
<dt><b>external-ids:ovn-startup-ts</b> in the <b>Bridge</b> table</dt> 
<dd>This key represents the timestamp (in milliseconds) at which <b>ovn-controller</b> process was started.</dd> 
<dt><b>external-ids:ovn-nb-cfg</b> in the <b>Bridge</b> table</dt> 
<dd>This key represents the last known <b>OVN_Southbound.SB_Global.nb_cfg</b> value for which all flows have been successfully installed in OVS.</dd> 
<dt><b>external-ids:ovn-nb-cfg-ts</b> in the <b>Bridge</b> table</dt> 
<dd>This key represents the timestamp (in milliseconds) of the last known <b>OVN_Southbound.SB_Global.nb_cfg</b> value for which all flows have been successfully installed in OVS.</dd> 
<dt><b>external-ids:ovn-nb-cfg-sb-ts</b> in the <b>Bridge</b> table</dt> 
<dd>This key records the value of <b>OVN_Southbound.SB_Global.nb_cfg_timestamp</b> that corresponded to the <b>ovn-nb-cfg</b> generation for which all flows have been successfully installed in OVS. It is the wall-clock time (in milliseconds since the Unix epoch) at which <b>ovn-northd</b> wrote that <b>nb_cfg</b> value to the Southbound database. The difference between this timestamp and <b>ovn-nb-cfg-ts</b> gives the per-chassis end-to-end propagation latency for that configuration generation. The key is absent when no timestamp is available (e.g. when <b>NB_Global.options:enable_chassis_nb_cfg_update</b> is <b>false</b>).</dd> 
<dt><b>external_ids:ovn-installed</b> and <b>external_ids:ovn-installed-ts</b> in the <b>Interface</b> table</dt> 
<dd>This key is set after all openflow operations corresponding to the OVS interface have been processed by ovs-vswitchd. At the same time a timestamp, in milliseconds since the epoch, is stored in <b>external_ids:ovn-installed-ts</b>.</dd> 
<dt><b>external_ids:ovn-evpn-tunnel</b> in the <b>Port</b> and <b>Interface</b> table</dt> 
<dd>Presence of this key indicates that the <b>Port/Interface</b> was created by ovn-controller to be used as tunnel port for EVPN traffic.</dd>
</dl> <h2>OVN SOUTHBOUND DATABASE USAGE</h2>
<p><b>ovn-controller</b> reads from much of the <b>OVN_Southbound</b> database to guide its operation. <b>ovn-controller</b> also writes to the following tables:</p> <dl> 
<dt><b>Chassis</b></dt> 
<dd>Upon startup, <b>ovn-controller</b> creates a row in this table to represent its own chassis. Upon graceful termination, e.g. with <b>ovn-appctl -t ovn-controller exit</b> (but not <b>SIGTERM</b>), <b>ovn-controller</b> removes its row.</dd> 
<dt><b>Encap</b></dt> 
<dd>Upon startup, <b>ovn-controller</b> creates a row or rows in this table that represent the tunnel encapsulations by which its chassis can be reached, and points its <b>Chassis</b> row to them. Upon graceful termination, <b>ovn-controller</b> removes these rows.</dd> 
<dt><b>Port_Binding</b></dt> 
<dd>At runtime, <b>ovn-controller</b> sets the <b>chassis</b> columns of ports that are resident on its chassis to point to its <b>Chassis</b> row, and, conversely, clears the <b>chassis</b> column of ports that point to its <b>Chassis</b> row but are no longer resident on its chassis. The <b>chassis</b> column has a weak reference type, so when <b>ovn-controller</b> gracefully exits and removes its <b>Chassis</b> row, the database server automatically clears any remaining references to that row.</dd> 
<dt><b>MAC_Binding</b></dt> 
<dd>At runtime, <b>ovn-controller</b> updates the <b>MAC_Binding</b> table as instructed by <b>put_arp</b> and <b>put_nd</b> logical actions. These changes persist beyond the lifetime of <b>ovn-controller</b>.</dd>
</dl> <h2>RUNTIME MANAGEMENT COMMANDS</h2>
<p><b>ovn-appctl</b> can send commands to a running <b>ovn-controller</b> process. The currently supported commands are described below.</p> <dl> 
<dt><b>exit</b></dt> 
<dd>Causes <b>ovn-controller</b> to gracefully terminate.</dd> 
<dt><b>ct-zone-list</b></dt> 
<dd>Lists each local logical port and its connection tracking zone.</dd> 
<dt><b>meter-table-list</b></dt> 
<dd>Lists each meter table entry and its local meter id.</dd> 
<dt><b>group-table-list</b></dt> 
<dd>Lists each group table entry and its local group id.</dd> 
<dt><b>inject-pkt</b> <i>microflow</i></dt> 
<dd>Injects <i>microflow</i> into the connected Open vSwitch instance. <i>microflow</i> must contain an ingress logical port (<b>inport</b> argument) that is present on the Open vSwitch instance.</dd>
<dd>The <i>microflow</i> argument describes the packet whose forwarding is to be simulated, in the syntax of an OVN logical expression, as described in <b>ovn-sb</b>(5), to express constraints. The parser understands prerequisites; for example, if the expression refers to <b>ip4.src</b>, there is no need to explicitly state <b>ip4</b> or <b>eth.type ==</b> <b>0x800</b>.</dd></dl>
<dl> 
<dt><b>connection-status</b></dt> 
<dd>Show OVN SBDB connection status for the chassis.</dd> 
<dt><b>recompute</b></dt> 
<dd>Trigger a full compute iteration in <b>ovn-controller</b> based on the contents of the Southbound database and local OVS database.</dd>
<dd>This command is intended to use only in the event of a bug in the incremental processing engine in <b>ovn-controller</b> to avoid inconsistent states. It should therefore be used with care as full recomputes are cpu intensive.</dd></dl>
<dl> 
<dt><b>sb-cluster-state-reset</b></dt> 
<dd>Reset southbound database cluster status when databases are destroyed and rebuilt.</dd>
<dd>If all databases in a clustered southbound database are removed from disk, then the stored index of all databases will be reset to zero. This will cause ovn-controller to be unable to read or write to the southbound database, because it will always detect the data as stale. In such a case, run this command so that ovn-controller will reset its local index so that it can interact with the southbound database again.</dd></dl>
<dl> 
<dt><b>debug/delay-nb-cfg-report</b> <i>seconds</i></dt> 
<dd>This command is used to delay ovn-controller updating the <b>nb_cfg</b> back to <b>OVN_Southbound</b> database. This is useful when <b>ovn-nbctl --wait=hv</b> is used to measure end-to-end latency in a large scale environment. See <b>ovn-nbctl</b>(8) for more details.</dd> 
<dt><b>lflow-cache/flush</b></dt> 
<dd>Flushes the <b>ovn-controller</b> logical flow cache.</dd> 
<dt><b>lflow-cache/show-stats</b></dt> 
<dd>Displays logical flow cache statistics: enabled/disabled, per cache type entry counts.</dd> 
<dt><b>inc-engine/show-stats</b></dt> 
<dd>Display <b>ovn-controller</b> engine counters. For each engine node the following counters have been added:</dd>
</dl> <ul> <li><b>recompute</b></li> <li><b>compute</b></li> <li><b>cancel</b></li>
</ul> <dl> 
<dt><b>inc-engine/show-stats </b><i>engine_node_name</i><b> </b><i>counter_name</i><b></b></dt> 
<dd>Display the <b>ovn-controller</b> engine counter(s) for the specified <i>engine_node_name</i>. <i>counter_name</i> is optional and can be one of <b>recompute</b>, <b>compute</b> or <b>cancel</b>.</dd> 
<dt><b>inc-engine/clear-stats</b></dt> 
<dd>Reset <b>ovn-controller</b> engine counters.</dd> 
<dt><b>inc-engine/enable-stopwatch</b> [<i>node</i>]</dt> 
<dd>Enables the per-node and per-handler stopwatches in the incremental processing engine. If <i>node</i> is specified, only that node’s stopwatches are enabled; otherwise all nodes are affected. While enabled, every engine node recompute and change handler invocation is timed and the results can be viewed with the <b>stopwatch/show</b> command. Stopwatches are disabled by default because they add measurable CPU overhead.</dd> 
<dt><b>inc-engine/disable-stopwatch</b> [<i>node</i>]</dt> 
<dd>Disables the per-node and per-handler stopwatches in the incremental processing engine. If <i>node</i> is specified, only that node’s stopwatches are disabled; otherwise all nodes are affected. This is the default state.</dd>
</dl>
