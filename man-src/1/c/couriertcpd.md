---
title: "couriertcpd(1)"
name: "couriertcpd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-couriertcpd/"
description: "couriertcpd – the Courier mail server TCP server daemon"
---

<p>couriertcpd – the Courier mail server TCP server daemon</p> <h2>SYNOPSIS</h2>
<p>couriertcpd [-pid=pidfile] [option...] {list} {program} {arg...}</p><p>couriertcpd {-pid=pidfile} {-stop}</p><p>couriertcpd {-pid=pidfile} {-restart}</p><h2>DESCRIPTION</h2>
<p><b>couriertcpd</b> accepts incoming network connections, and runs <b>program</b> after establishing each network connection. The <b>program</b>'s standard input and output are set to the network connection.</p>
<p><i>list</i> is a comma-separated list of TCP port numbers where incoming connections are created. <b>program</b> is the program to run. If <b>program</b> requires any arguments, they are specified on the command line, after <b>program</b> itself.</p>
<p>Before running <b>program</b>, <b>couriertcpd</b> initializes several environment variables that describe the network connection. The environment inherited by <b>program</b> will be the environment inherited by <b>couriertcpd</b>, plus any additional environment variables initialized by <b>couriertcpd</b>. It is also possible to reject certain network connections. Several options are available to specify which network connections will be rejected.</p> <h2>OPTIONS</h2>
<p>-access=<i>filename</i></p>
<p>Specifies an optional access file. The access file lists the IP addresses from which connections should be accepted or rejected. The access file is also used to initialize environment variables based on the IP address of the connection. <i>filename</i> is a GDBM or DB database file that's usually created by a script from one or more text files. See &quot;ACCESS FILE&quot; below for more information.</p>
<p>-accesslocal</p>
<p>Lookup the local interface IP and port in the access file, in addition to looking up the remote IP. This gives a mechanism for setting environment variables depending on which IP address and/or port the client connected to. In the access file, &quot;1.2.3.4.25&quot; matches connections to IP address 1.2.3.4 port 25; &quot;1.2.3.4&quot; matches connections to IP address 1.2.3.4 on any port; and &quot;*.25&quot; matches connections to port 25 on any IP address.</p>
<p>-address=<i>n.n.n.n</i></p>
<p>Accept network connections only to IP address <i>n.n.n.n</i>. If not specified, <b>couriertcpd</b> accepts connections to any IP address that the system accepts connections on. If the system has multiple network interfaces with separate IP addresses, this option makes <b>couriertcpd</b> accept connections only to one specific IP address. Most systems have multiple network interfaces: the loopback interface, plus the local network interface, so that -address=127.0.0.1 accepts connections only from the local system. When multiple port numbers are specified, it is also possible to selectively bind different network addresses to each port number when <i>list</i> specifies more than one port number. See the section called “MULTIPLE PORT LIST” below for information.</p>
<p>-block=<i>zone</i>[=<i>display_zone</i>][,<i>var</i>[/<i>n.n.n.n</i>][,<i>msg</i>]] or -allow=<i>zone</i>[=<i>display_zone</i>][,<i>var</i>[/<i>n.n.n.n</i>[,]]]</p>
<p>Initialize the environment variable <i>var</i> if both of the following conditions are true: <i>var</i> is not already initialized; the connecting IP address can be found in a DNS-based access list. See DNS ACCESS LISTS, below. Multiple <b>-block</b> and <b>-allow</b> options can be specified.</p><p><b>-block</b> and <b>-allow</b> are very similar, differing only in minor semantics. <b>-block</b>'s semantics are more appropriate for using DNS access list to block access, and <b>-allow</b>'s semantics are more appropriate for using DNS access list to whitelist IP addresses and exempt them even if they appear in other <b>-block</b>ed zones.</p> <p>-denymsg=<i>text</i></p>
<p>Specifies an optional message to be returned to the client if the <i>-access</i> option rejects them. The default is to drop the TCP connection without sending back any messages.</p>
<p>-drop=<i>var</i></p>
<p>If the environment variable <i>var</i> is set to a nonempty value, terminate immediately. Do not run the <b>program</b> to handle the connection. See DNS ACCESS LISTS, below, for more information. <i>var</i> defaults to “BLOCK”, if not specified.</p>
<p>-group=<i>group</i></p>
<p>Set <b>couriertcpd</b>'s its group ID. <i>group</i> may be specified numerically, or by its name. Only the superuser may use <b>-group</b>.</p>
<p>-listen=<i>n</i></p>
<p>Length of the queue which holds pending connections. <i>n</i> is a number. If not specified, the system default is used.</p>
<p>-maxperc=<i>n</i></p>
<p>Maximum number of connections accepted from the same C network block. Using this option is recommended, because connection slots are limited. Without this option, the same C network block can potentially use up all available connection slots.</p>
<p>-maxperip=<i>n</i></p>
<p>Maximum number of connections accepted from the same IP address. Use both the <b>-maxperc</b> and <b>-maxperip</b> options to fine tune connection limits. For example, when <b>couriertcpd</b> is listening on the SMTP port it makes sense to set an upper limit on the number of connections from the same C block. Domains that send a large amount of mail often have multiple servers sending outbound mail from the same C block, so it makes sense to set limits on individual C blocks. On the other hand, if <b>couriertcpd</b> is listening on the POP3 port it makes more sense to set limits on individual IP addresses. If a C block of addresses is assigned to a dialup modem pool, it is certainly possible to have many IP addresses within the same C block have connections to the POP3 server at the same time.</p><p>The <b>-maxperip</b> option can be overridden for a given IP address by setting the <b>MAXCPERIP</b> environment variable, see the section called “Setting environment variables” for more information.</p> <p>-maxprocs=<i>n</i></p>
<p>Maximum number of connection slots, or the maximum number of processes started. This effectively specifies the maximum number of connections accepted at the same time. After the maximum number of connections has been opened, <b>couriertcpd</b> waits for an existing connection to close, before accepting any more connections.</p>
<p>-warn=<i>n</i></p>
<p>Log a <b>LOG_WARNING</b> message to syslog when the number of active processes exceeds <i>n</i>. The default is 90% of <i>maxprocs</i>. <b>couriertcpd</b> logs a <b>LOG_ALERT</b> syslog message when the number of active processes reaches the maximum.</p>
<p>-nodnslookup</p>
<p>Do not look up the hostname associated with connecting IP address and the local addres, do not initialize the <b>TCPREMOTEHOST</b> or <b>TCPLOCALHOST</b> environment variables (see below).</p>
<p>-haproxy<i>=options</i></p>
<p>Enable the HAProxy protocol. See the section called “ENABLING HAPROXY” for more information.</p>
<p>-pid=<i>filename</i></p>
<p>If given, <b>couriertcpd</b> puts itself into the background and saves its process ID in this file, usually somewhere in /var/run.</p><p>This option must also be present when using the <b>-restart</b> and <b>-stop</b> options.</p> <p>-restart</p>
<p>Send a SIGHUP to an existing <b>couriertcpd</b> process. Specify the same <b>-pid</b> argument as the one that was used to start <b>couriertcpd</b>. The process ID is read from the <b>-pid</b> file, and the <b>couriertcpd</b> receives a SIGHUP signal.</p>
<p>-stderr=socket</p>
<p>Set <b>program</b>'s standard error to the network connection, just like its standard input and output.</p>
<p>-stderr=<i>logfile</i></p>
<p>Set <b>program</b>'s standard error to the specified file, logfile. The file is created, if necessary, and is opened in append mode.</p>
<p>-stderrlogger=<i>logprogram</i></p>
<p>Set <b>program</b>'s standard error to a pipe, which is read by <b>logprogram</b>. Only one instance of <i>logger</i> is started, which receives standard error from every instance of <b>program</b>. The specified <i>logger</i> is executed with the output end of the stderr pipe connected as standard input. <i>logprogram</i> is executed with one argument - <b>program</b>'s name.</p>
<p>-stderrloggername=name</p>
<p>Use <i>name</i> as the argument to <i>logprogram</i>, instead of the <b>program</b>'s name.</p>
<p>-stop</p>
<p>Stop (kill) an existing <b>couriertcpd</b> process. Specify the same <b>-pid</b> argument as the one that was used to start <b>couriertcpd</b>. The process ID is read from the <b>-pid</b> file, and the <b>couriertcpd</b> process is killed. All child processes of <b>couriertcpd</b> will receive a SIGTERM signal.</p>
<p>-user=<i>user</i></p>
<p>Set <b>couriertcpd</b>'s user ID. Also, the group ID is set to the user's group ID. Using both <b>-group</b> and <b>-user</b> is not necessary. Only the superuser can specify <b>-user</b>.</p> <h2>MULTIPLE PORT LIST</h2>
<p>The <i>list</i> argument can be a comma-separated list of multiple port numbers. <b>couriertcpd</b> listens for network connections on every listed port. Each port number is optionally specified as “address.port”, for example:</p>
 <pre>couriertcpd -pid=/var/run/smtp.pid 127.0.0.1.25,999 <i>program</i></pre> <p>This instance accepts network connections to either port 25 or port 999, however connections on port 25 are created only on the IP address 127.0.0.1, the loopback interface.</p>
<p>Whenever an IP address is not specified, network connections are accepted to any IP address (called &quot;wildcarding&quot;). On IPv6-capable systems, <b>couriertcpd</b> will attempt to create two incoming network connection ports, if an IP address is not specified. After creating the first port as an IPv6 wildcard port, couriertcpd will then attept to create an IPv4 wildcard port, with the same port number. Some BSD-derived systems must use separate IPv6 and IPv4 wildcard ports to create incoming network connections. Most other systems only need an IPv6 port to create both IPv6 and IPv4 incoming network connections. <b>couriertcpd</b> quietly ignores a failure to create an IPv4 wildcard port, as long as an IPv6 wildcard was succesfully created.</p>
<p>The <b>-address</b> option can be used to default a specific IP address for every listed port number. For example:</p>
 <pre>couriertcpd -pid=/var/run/smtp.pid 127.0.0.1.25,127.0.0.1.999 <i>program</i></pre> <p>and</p>
 <pre>couriertcpd -pid=/var/run/smtp.pid -address=127.0.0.1 25,999 <i>program</i></pre> <p>will create network connections on ports 25 and 999 of the IP address 127.0.0.1.</p> <h2>ACCESS FILE</h2>
<p>The access file lists IP addresses that <b>couriertcpd</b> will accept or reject connections from. An access file is optional. Without an access file <b>couriertcpd</b> accepts a connection from any IP address.</p>
<p>Both IPv4 and IPv6 addresses can be specified, if IPv6 support is available. A slightly non-standard syntax is used to specify IPv6 addresses.</p>
<p>The access file is a binary database file that's usually created by a script, such as <b></b><b>makesmtpaccess</b>(8)[1], or <b></b><b>makeimapaccess</b>(8)[2], from one or more plain text files. Blank lines in the text file are ignored. Lines that start with the # character are also ignored.</p> <h3>Rejecting and accepting connections by IP address</h3>
<p>The following line instructs <b>couriertcpd</b> to reject all connections from an IP address range:</p>
 <pre>netblock&lt;tab&gt;deny</pre> <p><i>netblock</i> is an IP address, such as 192.168.0.2. &lt;tab&gt; is the ASCII tab character. There MUST be exactly one tab character after the IP address and the word &quot;deny&quot;.</p>
<p>You can also block connections from an entire network C block:</p>
 <pre>192.168.0&lt;tab&gt;deny</pre> <p>This blocks connections from IP addresses 192.168.0.0 through 192.168.0.255. Blocking connections from an entire B or A network block works the same way.</p>
<p>Use the word &quot;allow&quot; instead of &quot;deny&quot; to explicitly allow connections from that IP address or netblock. For example:</p>
 <pre>192.168.0&lt;tab&gt;deny
192.168.0.10&lt;tab&gt;allow</pre> <p>This blocks all connections from 192.168.0.0 to 192.168.0.255 except for 192.168.0.10. These two lines can occur in any order. <b>couriertcpd</b> always uses the line with the most specific IP address.</p>
<p>If the IP address of the connection is not found in the access file the connection is accepted by default. The following line causes unlisted connections to be rejected:</p>
 <pre>*&lt;tab&gt;deny</pre> <h3>IPv6 addresses</h3>
<p>The access file can also specify IPv6 addresses, if IPv6 support is available. The existing IPv4 address format is used for IPv6-mapped IPv4 addresses, and no changes are required. For all other IPv6 addresses use the following format:</p>
 <pre>:hhhh:hhhh:hhhh:hhhh:hhhh:hhhh:hhhh:hhhh&lt;tab&gt;<i>action</i></pre> <p>The IPv6 address must begin with :. The initial : character is not really a part of the IPv6 address, it is only used to designate this record as an IPv6 address, allowing an access file to contain a mixture of IPv4 and IPv6 addresses. The IPv6 address follows the initial : character, and it must be spelled out <i>using zero-padded lowercase hexadecimal digits</i>. For example:</p>
 <pre>:0000:0000:0000:0000:0000:f643:00a2:9354&lt;tab&gt;deny</pre> <p>Netblocks must be specified using even-word boundaries only:</p>
 <pre>:3ffe&lt;tab&gt;deny</pre> <p>This will deny entire 3ffe::/16 (6bone network, which is phased out).</p>
 <pre>:2002:c0a8&lt;tab&gt;deny</pre> <p>This will deny 2002:c0a8::/32 (6to4 addresses derived from private address space).</p> <h3>Setting environment variables</h3>
<p>allow can be optionally followed by a list of environment variable assignments, separated by commas. The environment variables are set before executing <b>program</b> or checking access lists (see below). For example:</p>
 <pre>192.168.0&lt;tab&gt;allow,RELAYCLIENT
192.168.0.10&lt;tab&gt;allow,RELAYCLIENT,SIZELIMIT=1000000</pre> <p>This sets <b>RELAYCLIENT</b> environment variable for connections from the 192.168.0 block. In addition to that, the <b>SIZELIMIT</b> environment variable is set to 1000000 if the connection comes from the IP address 192.168.0.10.</p>
<p>Note that <b>RELAYCLIENT</b> must be explicitly specified for the IP address 192.168.0.10. The first line is NOT used for connections from this IP address. <b>couriertcpd</b> only reads one entry from the access file, the entry for the most specific IP address.</p>
 <pre>192.168.0.10&lt;tab&gt;allow,MAXCPERIP=100</pre> <p><b>couriertcpd</b> itself implements the <b>MAXCPERIP</b> environment variable setting in the access file, as an override to the <b>-maxperip</b> parameter, which specifies the maximum number of connections from the same IP address. If specified in the access file for an IP address, or an IP address range, the value given by <b>MAXCPERIP</b> overrides it.</p> <h3>DNS ACCESS LISTS</h3>
<p>An alternative to listing banned IP addresses in access files is to use an external DNS-based IP access list.</p>
<p><b>couriertcpd</b>'s default configuration does not automatically reject connections from banned IP address unless the <b>-drop</b> option is present. Instead, <b>couriertcpd</b> sets an environment variable if the connecting address has a hit in the DNS access list. The Courier mail server rejects all mail if the connection's environment has the environment variable <b>BLOCK</b> set to a non-empty string, and it just so happens that <b>-block</b> and <b>-allow</b> set the <b>BLOCK</b> environment variable by default.</p>
 <pre>-allow=dnswl.example.com -block=dnsbl.example.com</pre> <p><b>-allow</b> and <b>-block</b>'s parameter gives the DNS zone where the access list query gets performed. In this example, <b>couriertcpd</b> makes a DNS query for “d.c.b.a.dnswl.example.com”, then, if necessary, for “d.c.b.a.dnsbl.example.com”, for a connection from the IPv4 address <i>a.b.c.d</i>.</p>
<p>An optional “=<i>display_zone</i>” follows the DNS zone. This sets the contents of <i>BLOCK_ZONE</i> DNS access list variable (see below), which defaults to the DNS zone name. This is only useful with <b>-allow</b>, since <b>-block</b> rejects the message, so nothing gets set anyway.</p>
<p>For IPv6 addresses, the DNS query consists of individual hexadecimal nybbles (in reverse order, like the IPv4 query).</p>
<p>If the DNS query succeeds (more details below), <b>-allow</b> sets the environment variable to an empty string, and <b>-block</b> sets the environment variable from the TXT record in the DNS response, if one was requested (see below), or to a default message for regular DNS queries for A records. It should be possible to use <b>couriertcpd</b> with DNS access lists that use either A or TXT records.</p>
<p>The DNS zone parameter to <b>-allow</b> and <b>-block</b> has up to three additional components, which must be given in the following order, if more than one optional component gets specified:</p>
 <pre>-allow=dnswl.example.com,BLOCK2</pre> <p>The environment variable that gets set by the DNS access list query can be changed from the default of <b>BLOCK</b> to something else, <b>BLOCK2</b> in this example. The Courier mail server pays attention only to <b>BLOCK</b>, this is for the benefit of local or custom hacks, which want to leverage <b>couriertcpd</b>'s DNS access list lookup facilities, but want it for other purposes.</p>
 <pre>-block=dnsbl.example.com/127.0.0.2</pre> <p><b>couriertcpd</b>'s DNS access list lookup normally ignores the contents of the actual A record in the DNS access list, however some DNS access lists may use different A record to indicate different kinds of records. Given an explicit IP address to <b>couriertcpd</b> results in the environment variable getting set only if the lookup returned the matching A record. An A record must exist in the DNS access list, in addition to any TXT record. If an explicit IP address is not given, any A or TXT record sets <b>-allow</b> and <b>-block</b>'s environment variable.</p>
 <pre>-block=dnsbl.example.com,BLOCK,Go away</pre> <p>The last component specifies a custom message that overrides the default rejection message. Note that this is a single parameter to couriertcpd, so the parameter must be quoted if it contains any spaces or special shell metacharacters. A message that's specified as “*” results in a TXT query to the DNS access list instead of the regular A query. This is for DNS access lists that provide TXT records, that gets copied into the <i>BLOCK</i> variable (or the custom variable). The “*” must also be quoted, since it's also a shell metacharacter, and it cannot be used together with an explicit A address query, described above.</p>
<p>The custom message parameter gets specified for the <b>-block</b>, option. <b>-allow</b> also allows takes this parameter, but it has a different meaning. If its set, even if it's an empty string, <b>couriertcpd</b> looks for TXT records in the DNS access list that's used as a whitelist, in addition to the A records (using the “any” query):</p>
 <pre>-allow=dnswl.example.com,BLOCK,</pre> <p>Without this parameter <b>couriertcpd</b> queries for A records only.</p>
<p>Finally, a literal IP address, if given, must always follow the variable name:</p>
 <pre>-block=dnsbl.example.com,BLOCK/127.0.0.2,Go away</pre> <p><b>-block</b> normally searches the DNS access list for either A or TXT records using the “any” DNS query. Sometimes this can cause problems, or not work at all, with older DNS servers. Specifying a custom message results in <b>-block</b> executing an ordinary A DNS query. <b>-allow</b> always uses an A query.</p> <h3>MULTIPLE DNS LISTS</h3>
<p>Multiple <b>-block</b> and <b>-allow</b> options can be given. The connecting IP address gets looked up in multiple access lists. This is implemented as follows.</p>
<p><b>couriertcpd</b> processes all <b>-block</b> and <b>-allow</b> options in list order. If each option's environment variable (<b>BLOCK</b> or something else) is already set, <b>couriertcpd</b> skips the DNS access list lookup. Therefore, when multiple options use the same environment variable, the first DNS access list it exists in will set the environment variable, and the remaining ones get ignored, but any remaining <b>-block</b>s and <b>-allow</b>s for different environment variables still get processed.</p>
<p>It follows that, in general, <b>-allow</b> options should always be listed first, before any <b>-block</b>s; but it's also possible to implement a complicated policy with some <b>-allow</b>s, then some <b>-block</b>s, then more <b>-allow</b>s and <b>-block</b>s.</p> <h3>ADDITIONAL DNS ACCESS LIST VARIABLES</h3>
<p>Three additional environment variables may get set in conjunction with a successful DNS access list lookup:</p>
<p>BLOCK_IP</p> <p>The contents of the A record in the DNS access list, if one exists (this is not set for DNS access lists that use TXT record).</p> <p>BLOCK_TXT</p> <p>The contents of the TXT record in the DNS access list, if one exists. This will generally be the same as <b>BLOCK</b> for <b>-block</b>s, but will also provide the contents of the TXT record for <b>-allow</b>s (if it has a dummy custom message portion) which always set <b>BLOCK</b> to an empty string.</p> <p>BLOCK_ZONE</p> <p>The DNS zone of the succesfull access list lookup, like “dnsbl.example.com”, or an explicit display zone name.</p> <p><b>-block</b> and <b>-allow</b> options that specify a custom environment variable name follow the same naming convention, of appending “_IP”, “_TXT”, and “_ZONE” suffix to the name of the custom environment variable.</p> <h3>USING DNS WHITELISTS WITH SPF</h3>
<p>Including “allowok” keyword in an SPF setting automatically passes the SPF check for senders whose IP address is found in an <b>-allow</b>-ed access list. See <b></b><b>courier</b>(8)[3].</p> <h3>Using CIDR notation for IPv4 and IPv6 addresses</h3>
<p><b></b><b>makesmtpaccess</b>(8)[1] and <b></b><b>makeimapaccess</b>(8)[2] scripts check if the Perl Net::CIDR module is installed. This allows netblocks in the access files to use the CIDR notation:</p>
 <pre>192.168.0.0/22&lt;tab&gt;allow,RELAYCLIENT</pre> <p>The scripts internally duplicate this access file entry for “192.168.0”, “192.168.1”, “192.168.2”, and “192.168.3”.</p> <h2>ENABLING HAPROXY</h2>
<p>The <b>-haproxy</b> option enables support for HAProxy version 1.</p>
 <pre>-haproxy</pre> <p>The default value of this option makes all connections, on all ports (see the section called “MULTIPLE PORT LIST”) use the <b>HAProxy protocol</b>[4] (see below on additional settings for controlling this). The <b>-haproxy</b> option has the following requirements:</p>

<p>•A firewall is required to blocks all connections except the ones from HAProxy server's IP address (to ports that use the HAProxy protocol), this is something that must be done separately. Do not use <b>-haproxy</b> without a firewall that blocks all other connections (to the listening port).</p>

<p>•The network connection between the HAProxy server and <b>couriertcpd</b> must be a high availability, and a high quality connection. After accepting each client connection <b>couriertcpd</b> waits to read the HAProxy protocol header <i>before accepting any more connections</i>.</p>
 <pre>-haproxy=5</pre> <p>An optional <b>-haproxy</b> value sets a failsafe timeout in seconds (defaults to 15 seconds). <b>couriertcpd</b> closes the socket if the HAProxy protocol header is not received in the set timeout.</p>
<p>The default 15 second timeout setting should be sufficiently conservative. Additionally:</p>

<p>•With a high quality, reliable network, and</p>

<p>•A robust HAProxy server that sends the protocol header instantly, without delay:</p>
<p>It should not be a problem to use a short timeout of four or five seconds in order to minimize the impact of rare, momentary, network hiccups.</p>

<p><br/>
<b>Note</b>
</p><p>Enabling TCP Fast Open (TFO) with HAProxy effectively guarantees an immediate receipt of the protocol header for most connections. It is recommended that TFO is enabled on the the HAProxy (the TFO client) and <b>couriertcpd</b> (the TFO server).</p>
 <p>Additional settings follow the timeout value, each setting is prefixed with a “/”:</p>
 <pre>-haproxy=5/port=143
-haproxy=/port=143</pre> <p>The “/” is still required when the default timeout value is ommited. One setting is available:</p>
<p>/port=<i>n</i></p>
<p>Enable HAProxy support only for connections to this port (this is when when <b>couriertcpd</b> accepts connections on multiple ports, see the section called “MULTIPLE PORT LIST”). <i>n</i> is one of the ports that <b>couriertcpd</b> listens for connection (no error is reported if <i>n</i> is not, and this gets ignored). Connections to any other port, that <b>couriertcpd</b> listens on, will not have HAProxy support enabled.</p>
<p>/port=<i>ip</i>.<i>n</i></p>
<p>A port number is optionally specified as “address.port”, for example:</p> <pre>-haproxy=/port=192.168.0.1.8000</pre>
<p>This enables HAProxy for connections to port 8000 with IP address 192.168.0.1 (presumably this machine's IP address). Connections to port 8000 via the loopback interface (localhost) will not use HAProxy.</p>
<p><b>-haproxy</b> option's value is actually a comma-separated list:</p>
 <pre>-haproxy=/port=25,/port=587</pre> <p>This is logically equivalent to using two <b>-haproxy</b> options, one for each value (but only one <b>-haproxy</b> option is allowed as a command-line argument, so this is the only way to specify multiple proxy endpoints).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>couriertcpd</b> also initializes the following environment variables prior to running <b>program</b>:</p>
<p>TCPLOCALHOST</p>
<p>The name of the host on the local end of the network connection, looked up in DNS. <b>TCPLOCALHOST</b> will not be set if the IP address of the network connection's local end cannot be found in DNS, or if <b>-nodnslookup</b> option is specified. <b>TCPLOCALHOST</b> will be set to the string <b>softdnserr</b> if the DNS lookup fails with a temporary error (so you cannot tell if the IP address has a valid host name associated with it), or if the reverse and forward DNS lookups do not match. <b>TCPLOCALHOST</b> will not be set if the reverse DNS lookup fails completely.</p>
<p>TCPLOCALIP</p>
<p>The IP address of the local end of the network connection.</p>
<p><br/>
<b>Note</b>
<br/>
With the <b>-haproxy</b> option this is the local end of the connection on the HAProxy server.</p> <p>TCPLOCALPORT</p>
<p>The number of the port of the local end of the network connection.</p>
<p><br/>
<b>Note</b>
<br/>
With the <b>-haproxy</b> option this is the local end of the connection on the HAProxy server.</p> <p>TCPREMOTEHOST</p>
<p>The hostname of the connecting host. Like <b>TCPLOCALHOST</b>, but for the connecting IP address.</p>
<p>TCPREMOTEINFO</p>
<p>This is set only when the <b>-haproxy</b> option is used, and contains brief text that repeats the contents of <b>TCPLOCALIP</b> and <b>TCPLOCALPORT</b>. Courier adds this text to the Received: header.</p>
<p>TCPREMOTEIP</p>
<p>Connecting IP address.</p>
<p><br/>
<b>Note</b>
<br/>
With the <b>-haproxy</b> option this is the remote end of the connection on the HAProxy server.</p> <p>TCPREMOTEPORT</p>
<p>TCP port of the remote end of the network connection.</p>
<p><br/>
<b>Note</b>
<br/>
With the <b>-haproxy</b> option this is the remote end of the connection on the HAProxy server.</p> <h2>SEE ALSO</h2>
<p><b></b><b>courier</b>(8)[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>makesmtpaccess</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/makesmtpaccess.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>makeimapaccess</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/makeimapaccess.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>courier</b>(8) 	</dd>
</dl>
<p>http://www.courier-mta.org/courier.html</p>
<dl> 
<dt> 4.</dt> 
<dd>HAProxy protocol</dd>
</dl>
<p>https://www.haproxy.org</p>
