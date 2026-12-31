---
title: "snmpd(8)"
name: "snmpd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snmpd/"
description: "snmpd – daemon to respond to SNMP request packets."
---

<p>snmpd – daemon to respond to SNMP request packets.</p> <h2>SYNOPSIS</h2>
<pre><code>snmpd [OPTIONS] [LISTENING ADDRESSES]</code></pre><h2>DESCRIPTION</h2>
<p><b>snmpd</b> is an SNMP agent which binds to a port and awaits requests from SNMP management software. Upon receiving a request, it processes the request(s), collects the requested information and/or performs the requested operation(s) and returns the information to the sender.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Log the source addresses of incoming requests.</dd> 
<dt><b>-A</b></dt> 
<dd>Append to the log file rather than truncating it.</dd> 
<dt><b>-c <i>FILE</i></b></dt> 
<dd>Read <i>FILE</i> as a configuration file (or a comma-separated list of configuration files). Note that the loaded file will only understand snmpd.conf tokens, unless the configuration type is specified in the file as described in the snmp_config man page under SWITCHING CONFIGURATION TYPES IN MID-FILE.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not read any configuration files except the ones optionally specified by the <b>-c</b> option. Note that this behaviour also covers the persistent configuration files. This may result in dynamically-assigned values being reset following an agent restart, unless the relevant persistent config files are explicitly loaded using the <b>-c</b> option.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump (in hexadecimal) the sent and received SNMP packets.</dd> 
<dt><b>-D<i>[TOKEN[,...]]</i></b></dt> 
<dd>Turn on debugging output for the given <i>TOKEN</i>(s). Without any tokens specified, it defaults to printing all the tokens (which is equivalent to the keyword &quot;ALL&quot;). You might want to try <i>ALL</i> for extremely verbose output. Note: You can not put a space between the -D flag and the listed TOKENs.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not fork() from the calling shell.</dd> 
<dt><b>-g <i>GID</i></b></dt> 
<dd>Change the group ID of the snmpd process into <i>GID</i> after opening listening sockets. This overrides the <i>agentgroup</i> configuration file parameter.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a brief usage message and then exit.</dd> 
<dt><b>-H</b></dt> 
<dd>Display a list of configuration file directives understood by the agent and then exit.</dd> 
<dt><b>-I <i>[-]INITLIST</i></b></dt> 
<dd>Specifies which modules should (or should not) be initialized when the agent starts up. If the comma-separated <i>INITLIST</i> is preceded with a '-', it is the list of modules that should <i>not</i> be started. Otherwise this is the list of the <i>only</i> modules that should be started. <p>To get a list of compiled modules, run the agent with the arguments <i>-Dmib_init -H</i> (assuming debugging support has been compiled in).</p> </dd> 
<dt><b>-L[eEfFoOsSnN]</b></dt> 
<dd>Specify where logging output should be directed (standard error or output, to a file or via syslog). See LOGGING OPTIONS in <a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1) for details.</dd> 
<dt><b>-m</b> <i>MIBLIST</i></dt> 
<dd>Specifies a colon separated list of MIB modules to load for this application. This overrides the environment variable MIBS. See <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for details.</dd> 
<dt><b>-M</b> <i>DIRLIST</i></dt> 
<dd>Specifies a colon separated list of directories to search for MIBs. This overrides the environment variable MIBDIRS. See <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for details.</dd> 
<dt><b>-n <i>NAME</i></b></dt> 
<dd>Set an alternative application name (which will affect the configuration files loaded). By default this will be <i>snmpd</i>, regardless of the name of the actual binary.</dd> 
<dt><b>-p <i>FILE</i></b></dt> 
<dd>Save the process ID of the daemon in <i>FILE</i>.</dd> 
<dt><b>-q</b></dt> 
<dd>Print simpler output for easier automated parsing.</dd> 
<dt><b>-r</b></dt> 
<dd>Do not require root access to run the daemon. Specifically, do not exit if files only accessible to root (such as /dev/kmem etc.) cannot be opened.</dd> 
<dt><b>-u <i>UID</i></b></dt> 
<dd>Change the user ID of the snmpd process into <i>UID</i> (which can be given in numerical or textual form) after opening listening sockets. This overrides the <i>agentuser</i> configuration file parameter.</dd> 
<dt><b>-U</b></dt> 
<dd>Instructs the agent to not remove its pid file (see the <b>-p</b> option) on shutdown. Overrides the leave_pidfile token in the <i>snmpd.conf</i> file, see <i><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a>(5).</i></dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information for the agent and then exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Symbolically dump SNMP transactions.</dd> 
<dt><b>-x <i>ADDRESS</i></b></dt> 
<dd>Listens for AgentX connections on the specified address rather than the default &quot;/var/agentx/master&quot;. The address can either be a Unix domain socket path, or the address of a network interface. The format is the same as the format of listening addresses described below.</dd> 
<dt><b>-X</b></dt> 
<dd>Run as an AgentX subagent rather than as an SNMP master agent.</dd> 
<dt><b>--</b><i>name</i><b>=&quot;value&quot;</b></dt> 
<dd>Allows one to specify any token (&quot;name&quot;) supported in the <i>snmpd.conf</i> file and sets its value to &quot;value&quot;. Overrides the corresponding token in the <i>snmpd.conf</i> file. See <i><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a>(5)</i> for the full list of tokens.</dd>
</dl> <h2>LISTENING ADDRESSES</h2>
<p>By default, <b>snmpd</b> listens for incoming SNMP requests on UDP port 161 on all IPv4 interfaces. However, it is possible to modify this behaviour by specifying one or more listening addresses as arguments to <b>snmpd</b>. A listening address takes the form:</p>
<dl> 
 
<dd>[&lt;transport-specifier&gt;:]&lt;transport-address&gt;</dd>
</dl>
<p>At its simplest, a listening address may consist only of a port number, in which case <b>snmpd</b> listens on that UDP port on all IPv4 interfaces. Otherwise, the &lt;transport-address&gt; part of the specification is parsed according to the following table:</p> <dl> 
<dt><b>&lt;transport-specifier&gt;</b></dt> 
<dd><b>&lt;transport-address&gt; format</b></dd>
</dl>
<dl> 
<dt>udp <i>(default)</i></dt> 
<dd>hostname[:port] <i>or</i> IPv4-address[:port]</dd> 
<dt>tcp</dt> 
<dd>hostname[:port] <i>or</i> IPv4-address[:port]</dd> 
<dt>unix</dt> 
<dd>pathname</dd> 
<dt>ipx</dt> 
<dd>[network]:node[/port]</dd>
</dl>
<dl> 
<dt><i></i>aal5pvc <i>or</i> pvc</dt> 
<dd>[interface.][VPI.]VCI</dd> 
<dt><i></i>udp6 <i>or</i> udpv6 <i>or</i> udpipv6</dt> 
<dd>hostname[:port] <i>or</i> IPv6-address[:port]</dd> 
<dt><i></i>tcp6 <i>or</i> tcpv6 <i>or</i> tcpipv6</dt> 
<dd>hostname[:port] <i>or</i> IPv6-address[:port]</dd> 
<dt><i></i>ssh</dt> 
<dd>hostname:port</dd> 
<dt><i></i>dtlsudp</dt> 
<dd>hostname:port</dd>
</dl> <p>Note that &lt;transport-specifier&gt; strings are case-insensitive so that, for example, &quot;tcp&quot; and &quot;TCP&quot; are equivalent. Here are some examples, along with their interpretation:</p>
<dl> 
<dt><i>127.0.0.1:161</i></dt> 
<dd>listen on UDP port 161, but only on the loopback interface. This prevents <b>snmpd</b> being queried remotely. The port specification &quot;:161&quot; is not strictly necessary since that is the default SNMP port.</dd> 
<dt><i>TCP:1161</i></dt> 
<dd>listen on TCP port 1161 on all IPv4 interfaces.</dd> 
<dt><i>ipx:/40000</i></dt> 
<dd>listen on IPX port 40000 on all IPX interfaces.</dd> 
<dt><i>unix:/tmp/local-agent</i></dt> 
<dd>listen on the Unix domain socket <i>/tmp/local-agent</i>.</dd> 
<dt><i>/tmp/local-agent</i></dt> 
<dd>is identical to the previous specification, since the Unix domain is assumed if the first character of the &lt;transport-address&gt; is '/'.</dd> 
<dt><i>PVC:161</i></dt> 
<dd>listen on the AAL5 permanent virtual circuit with VPI=0 and VCI=161 (decimal) on the first ATM adapter in the machine.</dd> 
<dt><i>udp6:10161</i></dt> 
<dd>listen on port 10161 on all IPv6 interfaces.</dd> 
<dt><i>ssh:127.0.0.1:22</i></dt> 
<dd>Allows connections from the snmp subsystem on the ssh server on port 22. The details of using SNMP over SSH are defined below.</dd> 
<dt><i>dtlsudp:127.0.0.1:9161</i></dt> 
<dd>Listen for connections over DTLS on UDP port 9161. The snmp.conf file must have the <i>serverCert,</i> configuration tokens defined.</dd>
</dl>
<p>Note that not all the transport domains listed above will always be available; for instance, hosts with no IPv6 support will not be able to use udp6 transport addresses, and attempts to do so will result in the error &quot;Error opening specified endpoint&quot;. Likewise, since AAL5 PVC support is only currently available on Linux, it will fail with the same error on other platforms.</p> <h2>Transport Specific Notes</h2> <dl> 
<dt>ssh</dt> 
<dd>The SSH transport, on the server side, is actually just a unix named pipe that can be connected to via a ssh subsystem configured in the main ssh server. The pipe location (configurable with the sshtosnmpsocket token in snmp.conf) is <i>/var/lib/snmp/sshdomainsocket.</i> Packets should be submitted to it via the sshtosnmp application, which also sends the user ID as well when starting the connection. The TSM security model should be used when packets should process it.</dd>
<dd>The <i>sshtosnmp</i> command knows how to connect to this pipe and talk to it. It should be configured in the <i>OpenSSH sshd</i> configuration file (which is normally <i>/etc/ssh/sshd_config</i> using the following configuration line:</dd> 
 
<dd>Subsystem snmp /usr/local/bin/sshtosnmp /var/lib/snmp/sshdomainsocket</dd> 
 
<dd>The <i>sshtosnmp</i> command will need read/write access to the <i>/var/lib/snmp/sshdomainsocket</i> pipe. Although it should be fairly safe to grant access to the average user since it still requires modifications to the ACM settings before the user can perform operations, paranoid administrators may want to make the /var/lib/snmp directory accessible only by users in a particular group. Use the <i>sshtosnmpsocketperms</i> snmp.conf configure option to set the permissions, owner and group of the created socket.</dd> 
 
<dd>Access control can be granted to the user &quot;foo&quot; using the following style of simple snmpd.conf settings:</dd> 
 
<dd>rouser -s tsm foo authpriv</dd> 
 
<dd>Note that &quot;authpriv&quot; is acceptable assuming as SSH protects everything that way (assuming you have a non-insane setup). snmpd has no notion of how SSH has actually protected a packet and thus the snmp agent assumes all packets passed through the SSH transport have been protected at the authpriv level.</dd></dl>
<dl> 
<dt>dtlsudp</dt> 
<dd>The DTLS protocol, which is based off of TLS, requires both client and server certificates to establish the connection and authenticate both sides. In order to do this, the client will need to configure the snmp.conf file with the <i>clientCert</i> configuration tokens. The server will need to configure the snmp.conf file with the <i>serverCert</i> configuration tokens defined.</dd>
<dd>Access control setup is similar to the ssh transport as the TSM security model should be used to protect the packet.</dd></dl> <h2>CONFIGURATION FILES</h2>
<p><b>snmpd</b> checks for the existence of and parses the following files:</p>
<dl> 
<dt><b>/etc/snmp/snmp.conf</b></dt> 
<dd>Common configuration for the agent and applications. See <i><a href="/docs/linux/man/5-snmp-conf/">snmp.conf</a>(5)</i> for details.</dd> 
<dt><b>/etc/snmp/snmpd.conf</b></dt> 
 
<dt><b>/etc/snmp/snmpd.local.conf</b></dt> 
<dd>Agent-specific configuration. See <i><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a>(5)</i> for details. These files are optional and may be used to configure access control, trap generation, subagent protocols and much else besides.</dd>
<dd>In addition to these two configuration files in /etc/snmp, the agent will read any files with the names <i>snmpd.conf</i> and <i>snmpd.local.conf</i> in a colon separated path specified in the SNMPCONFPATH environment variable.</dd></dl>
<dl> 
<dt><b>/usr/share/snmp/mibs/</b></dt> 
<dd>The agent will also load all files in this directory as MIBs. It will not, however, load any file that begins with a '.' or descend into subdirectories.</dd>
</dl> <h2>SEE ALSO</h2>
<p>(in recommended reading order)</p>
<p><a href="/docs/linux/man/5-snmp_config/">snmp_config</a>(5), <a href="/docs/linux/man/5-snmp-conf/">snmp.conf</a>(5), <a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a>(5)</p>
