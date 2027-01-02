---
title: "ippl.conf(5)"
name: "ippl-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ippl-conf/"
description: "ippl.conf – IP Protocols Logger configuration file"
---

<p>ippl.conf – IP Protocols Logger configuration file</p>
 <h2>DESCRIPTION</h2>
<p>The <i>ippl.conf</i> file is the only configuration file for the <b>ippl</b> logger. It defines what protocols to log, and the kind of packets to log.</p>
<p>A hash mark (``#'') indicates that the end of the line is a comment and it will therefore not be read.</p>
 <h2>USER RUNNING THREADS</h2>
<p><b>ippl</b> does not run (unless specified) the protocol logging threads as root for security reasons. You can specify which user should be use with the <i>runas</i> keyword.</p>
<p><b>Syntax:</b> runas [user]</p>
<p><i>user</i> is a user defined in /etc/passwd. By default, the nobody user is used.</p>
 <h2>PROTOCOLS</h2>
<p>Each protocol is run by an different thread. To run a thread, use the:</p>
<p><b>Syntax:</b> run [protocol] [protocol] ...</p>
<p><i>protocol</i> can be:</p>
<p><i>icmp</i> to specify that the thread logging ICMP messages should be run.</p>
<p><i>tcp</i> to specify that the thread logging TCP connections should be run.</p>
<p><i>udp</i> to specify that the thread logging UDP datagrams should be run.</p>
<p><i>all</i> to log all the protocols.</p>
 <h2>ADDRESS RESOLUTION</h2>
<p>You can enable or disable IP address resolution on a protocol basis. To enable address resolution, use:</p>
<p><b>Syntax:</b> resolve [protocol] [protocol] ...</p>
<p><i>protocol</i> is the same as in the protocols section.</p>
<p>To disable address resolution, use:</p>
<p><b>Syntax:</b> noresolve [protocol] [protocol] ...</p>
<p><i>protocol</i> is the same as before.</p>
<p>By default, IP address resolution is disabled for all the protocols.</p>
<p>Ippl by default resolves tcp/udp port numbers to their respective service names. If you pass a protocol to the noportresolve option, ippl logs the port number instead. This is a Debian specific extension.</p>
<p>By default service resolving is enabled, since this is the behaviour of the upstream program.</p>
 <h2>LOGGING FORMAT</h2>
<p><b>ippl</b> can log IP protocols in a more or less detailed format. By default, it only shows the source address and the type or the destination port. A more detailed version can be used. There is also a shortest version.</p>
<p><b>Syntax:</b> logformat [format] [protocol] [protocol] ...</p>
<p><i>format</i> can be:</p>
<p><i>short</i> to use a short format for logging.</p>
<p><i>normal</i> to use the normal format. This is the default.</p>
<p><i>detailed</i> to log more information. This option displays the source and destination ports and addresses.</p>

<p><i>protocol</i> is the same as in the protocols section.</p>
 <h2>IDENT MECHANISM</h2>
<p>To enable the IDENT remote username resolution, use the <i>ident</i> keyword. To disable it, use the <i>noident</i> keyword. Note that the information returned is *NOT* reliable in general since it is returned by the remote host. By default, the ident resolution is off.</p>
 <h2>TCP CONNECTION TERMINATION</h2>
<p><b>ippl</b> can detect when a TCP connection is closed. To enable this feature, use the <i>logclosing</i> keyword. To disable it, use the <i>nologclosing</i> keyword. By default, TCP connection terminations are ignored.</p>
 <h2>LOGGING MECHANISM</h2>
<p><b>ippl</b> can log messages using syslog (using the LOG_DAEMON facility) or it can write directly into a file. This is specified using <i>log-in</i> keyword.</p>
<p><b>Syntax:</b> log-in [protocol] [filename]</p>
<p><i>protocol</i> is the same as in the protocols section. <i>filename</i> is an absolute path to a file. Note that the file cannot be in the root directory; it has to be in a directory.</p>
<p>NOTE: when the logs are rotated, <b>ippl</b> opens new files when it is sent the SIGHUP signal.</p>
 <h2>RULES</h2>
<p>When a thread is run, it will catch all the packets using the protocol logged. The user may want to ignore certain packets. This is done with Apache-like rules.</p>
<p>There are two different types of rules. The first one describes what packets to log, and the second one describes the packets that should be ignored. The syntax of a rule is as follows:</p>
<p><b>Syntax:</b> [log|ignore] {option [option],[option],...} [protocol] [description]</p>
<p><i>log</i> means that the packets described should be logged and <i>ignore</i> is used if the user does not want to log a certain type of packets.</p>
 <h3>Option</h3>
<p>The <i>option</i> keyword will permit one to override the default values for this rule only. <i>options</i> is also recognized.</p>
<p>Valid options are:</p>
<p><i>resolve</i> enable IP address resolution.</p>
<p><i>noresolve</i> disable IP address resolution.</p>
<p><i>portresolve</i> enable IP service resolution.</p>
<p><i>noportresolve</i> disable IP service resolution.</p>
<p><i>ident</i> use ident logging (only for TCP).</p>
<p><i>noident</i> disable ident logging (only for TCP).</p>
<p><i>logclosing</i> log connection termination (only for TCP).</p>
<p><i>nologclosing</i> do not log connection termination (only for TCP).</p>
<p><i>short</i> use the short logging format.</p>
<p><i>normal</i> use the normal logging format.</p>
<p><i>detailed</i> use the detailed logging format.</p>
 <h3>Protocol</h3>
<p>protocol is one of the supported protocols (see the protocols section), except the <i>all</i> keyword, which is not supported.</p>
 <h3>Description</h3>
<p><i>description</i> holds the type of packet and the hosts to which the rule applies.</p>
<p><i>Type of packet:</i></p>
<p> <br/> type &lt;number&gt; Specify an ICMP message type. <br/> port &lt;number&gt; Specify a destination TCP or UDP port number. <br/> port &lt;name&gt; Specify a destination TCP or UDP port name. <br/> srcport &lt;number&gt; Specify a source TCP or UDP port number. <br/> srcport &lt;name&gt; Specify a source TCP or UDP port name.</p>
<p>number is specified like this: <br/> n Number n. <br/> n-- Every number m &gt;= n. <br/> --n Every number m &lt;= n. <br/> l--k Every number m, with l &lt;= m &lt;= k. <br/> string If a string is specified, it is <br/> either the name of a service <br/> (see /etc/services) or an <br/> ICMP message. <br/> Keywords for ICMP messages are: <br/> echo_reply 0 <br/> dest_unreach 3 <br/> src_quench 4 <br/> redirect 5 <br/> echo_req 8 <br/> router_advert 9 <br/> router_solicit 10 <br/> time_exceeded 11 <br/> param_problem 12 <br/> ts_req 13 <br/> ts_reply 14 <br/> info_req 15 <br/> info_reply 16 <br/> addr_mask_req 17 <br/> addr_mask_reply 18</p>
<p><i>Source of the packets:</i></p>
<p> <br/> from &lt;host&gt;</p>
<p>where host is specified as follows: <br/> x.x.x.x IP address of a host <br/> x.x.x.x/x.x.x.x IP address, followed by a network mask to specify a subnet <br/> x.x.x.x/n IP address, followed by the number of 1's at the left side of the network mask <br/> host.net.domain host name (wildcards accepted)</p>
<p><i>Destination of the packets:</i></p>
<p> <br/> to &lt;host&gt;</p>
<p>where host is specified as follows: <br/> x.x.x.x IP address of the local interface <br/> host.net.domain host name of the local interface (*no* wildcards accepted)</p>
<p>This rule is useful only if you have multiple interfaces connected to your box, or if you use IP aliasing. This can also be useful if you want to log or ignore broadcasts. To do so, just use your broadcast address as destination IP address.</p>
<p>Please note that rules using IP addresses are faster to check than rules using host names.</p>
<p>If you log UDP, it is *strongly* recommended to ignore the broadcasts! (until we implement an option for that).</p>
 <h2>EXPIRATION OF DNS CACHE</h2>
<p>The time for which <b>ippl</b> holds cached DNS data without performing any queries can be changed.</p>
<p><b>Syntax:</b> expire &lt;time&gt;</p>
<p>defines how often the DNS data expires. <i>time</i> is specified in seconds (default is 3600).</p>
 <h2>FILES</h2><p> /etc/ippl.conf - configuration file <br/> /usr/share/doc/ippl/* - files worth reading if you still have a question</p>
 <h2>SEE ALSO</h2>
<p>ippl(8)</p>
 <h2>AUTHORS</h2>
<p>Hugo Haas (hugo@larve.net) Etienne Bernard (eb@via.ecp.fr)</p>
