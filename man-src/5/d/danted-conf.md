---
title: "danted.conf(5)"
name: "danted-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-danted-conf/"
description: "danted.conf – Dante server configuration file syntax"
---

<p>danted.conf – <b>Dante</b> server configuration file syntax</p> <h2>DESCRIPTION</h2>
<p>The configuration file for the <b>Dante</b> server controls both access controls and logging. It is divided into three parts; server settings, rules, and routes.</p>
<p>Note that server settings <b>must</b> come before rules and routes.</p>
<p>A line can be commented out using the standard comment character <b>#</b>.</p>
 <h2>SERVER SETTINGS</h2>
<p>The server settings control the generic behaviour of the server. Each keyword is separated from its value by a <b>':'</b> character.</p>
<p>The following keywords are available:</p>

<dl> 
<dt><b>clientmethod</b></dt> 
<dd>A list of acceptable authentication methods for client-rules, listed in order of preference. These are authentication methods that are to be checked immediately after the SOCKS client has connected to <b>Dante,</b> <b>and </b><b>before</b><b> any socks-negotiation has started.</b> <p>Supported values are <b>pam.address</b>, <b>pam.any</b>, <b>none</b>, and <b>rfc931</b> .</p> <p>For all methods the authentication will be based on solely on the IP-address of the client, possibly in combination with a <b>rfc931</b> (&quot;ident&quot;) lookup towards the host the client is running on.</p> <p>Any credentials provided during this pass will also be available for use in later socks-rules, when the socks-request from the client is evaluated.</p> <p>The default value for this keyword is all methods that may be necessary for the later socks-based authentication methods, as specified as values to the global socksmethod keyword. Normally you should not need to set this keyword, as <b>Dante</b> will set it to the correct value by it self.</p>  </dd> 
<dt><b>compatibility</b></dt> 
<dd>With the <b>sameport</b> keyword, the server attempts to use the same port on the server's external side as the client used on the server's internal side. This is normally the default, but when this option is given it will be done with privileged ports also, meaning if a client connects to <b>Dante</b> from a privileged port, <b>Dante</b> will attempt to connect to the target destination from a privileged port too. There can be security issues involved with this, so normally this option should not be set. <p>The <b>draft-5.05</b> keyword will enable usage of parts of the socks v5-05 draft. The only feature from this draft that <b>Dante</b> supports is the &quot;USECLIENTSPORT&quot; extension. Note that there is a conflicting interpretation of this extension, so enabling it might prevent clients using the conflicting interpretation from working correctly. Only affects UDP.</p>  </dd> 
<dt><b>cpu</b></dt> 
<dd>The CPU settings for the various type of <b>Dante</b> processes. Note that the possibility for configuring these settings depend on the platform <b>Dante</b> is running on. Not all platforms may provide support for these type of CPU settings. <p>There are four process types: <b>mother, negotiate, request</b>, and <b>io</b>.</p> <p>The currently supported options are:</p> <p><b>schedule</b>.&lt;process type&gt;: &lt;scheduling policy&gt;/&lt;priority&gt;.</p> <p>Example: <b>cpu.schedule.mother: SCHED_FIFO/20</b> The above requests that the kernel schedules the mother process(es) using a first-in, first-out policy, at priority 20.</p> <p>The default is to not request any specific scheduling.</p> <p><b>mask</b>.&lt;process type&gt;: &lt;cpu id 1&gt; [cpu id 1 ...]/any.</p> <p>Example: <b>cpu.mask.mother: any</b> Example: <b>cpu.mask.io: 0 1</b></p> <p>The mask gives control over the CPU/cores on which the different process types will run. Specifying the default (<b>all</b>) allows the process type to run on any CPU id. Specifying one or more numeric CPU id limits the process to that set of CPUs.</p> <p>The cpu keywords (<b>schedule</b> and <b>mask</b>) should in most cases not be necessary. If they are to be used, the <b>io</b> processes are where most of the work is done and adjusting the priority or CPU usage is what is likely to have the most significant performance effect client performance and overhead from the server. The other processes are primarily used during connection/session establishment and changes to settings for the non-io process types will primarily affect these operations.</p> <p>The default is to not limit processes to any specific cpu.</p>  </dd> 
<dt><b>debug</b></dt> 
<dd>Print debug info to the logs. The value sets the debug level.</dd> 
<dt><b>errorlog</b></dt> 
<dd>This value can be set to receive only error-related logoutput. Note that this does not include client-specific errors, but only more serious &quot;global&quot; errors. <p>The possible values are the same as for the <b>logoutput</b> keyword mentioned below.</p> <p>The intent is to have a special place that only serious errors are logged so that they can discovered quickly. The default is to not have any special place to log errors.</p>  </dd> 
<dt><b>external</b></dt> 
<dd>The address to be used for outgoing connections. The address given may be either an IP address or an interface name. Can be given multiple times for different addresses.  </dd> 
<dt><b>external.log.&lt;loglevel&gt;.error</b></dt> 
<dd>See <b>internal.log.&lt;loglevel&gt;.error</b>. This option has an identical syntax and semantics, but applies to error related to the external interface side.  </dd> 
<dt><b>external.protocol</b></dt> 
<dd>By default <b>Dante</b> will use the address families specified and available, and there is no need to set this keyword. <p>In some cases the operator may however wish to specify an address in a form that may include more than one address family, yet not wish for Dante to use all the address families available for that address form.</p> <p>This will typically happen if the operator wishes to specify that Dante should use the addresses on a network interface card which has both IPv4 and IPv6 addresses configured, yet the operator wishes Dante to only use one of these two address families. The operator can then specify the address family he wants Dante too look for when expanding the interface name for IP-addresses to use.</p> <p>Valid values for this keyword are: <b>ipv4</b> and <b>ipv6</b>, indicating that Dante should only use the IPv4 address family or only the IPv6 address family, respectively. The default is to use both families, if available.</p> <p>A corresponding keyword exists for the internal side (see <b>internal.protocol</b>).</p>   </dd> 
<dt><b>external.rotation</b></dt> 
<dd>If more than one external address is given, this governs which of the given addresses is selected as the source address for outgoing connections/packets. Note that regardless of which external rotation value is used, all external addresses that are to be used must be listed via the <b>external</b> keyword first. <p>Valid values are <b>none</b> (the default), <b>route</b>, and <b>same-same</b>.</p> <p><b>none</b> indicates the first address on the list of external addresses should be used.</p> <p><b>route</b> indicates the kernels routing table should be consulted to find out what the source address for a given destination will be, and might require you to set <b>user.privileged</b> to <b>root</b>. Note that <b>route</b> might create problems for ftp-clients using active ftp if the <b>Dante</b> bind extension is enabled for the ftp-client.</p> <p><b>same-same</b> indicates the source address for a given destination should be the same address as the <b>Dante</b> server accepted the clients connection on.</p>  </dd> 
<dt><b>internal</b></dt> 
<dd>The internal addresses. Connections will only be accepted on these addresses. The address given may be either an IP address or an interface name.  </dd> 
<dt><b>internal.log.&lt;loglevel&gt;.error</b></dt> 
<dd>Specifies that certain system call failures, listed as symbolic errno values, or certain dns failures, listed as symbolic libresolv failure-codes, should be logged, possibly an extra time, at the log-level <b>log-level</b>. <p>Note that this only applies to errors on the internal interface side only.</p> <p>A corresponding keyword exists for the external side (see <b>external.log</b>).</p> <p>In addition to the standard errno and <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) error symbols, the following special symbols are accepted:</p>  </dd>
</dl> <dl> 
<dt><b>no-route</b></dt> 
<dd>Any error related to no route.</dd> 
<dt><b>dns-any</b></dt> 
<dd>Any error related to DNS/hostname-resolving.</dd> 
<dt><b>system-any</b></dt> 
<dd>Any system error. I.e., any errno value.</dd>
</dl> 
<dl> 
<dt><b>internal.protocol</b></dt> 
<dd>See <b>external.protocol</b>. This option has an identical syntax and semantics, but applies to the internal interface, for addresses to listen to connections from clients on.  </dd> 
<dt><b>libwrap.hosts_access</b></dt> 
<dd>If the server is compiled with libwrap support, determines whether the <b>hosts_access()</b> function should be used for access control. When enabled by setting this value to <b>yes</b>, the libwrap library determines if TCP connections or UDP packets should be immediately dropped or not, typically by consulting <b>/etc/hosts.allow</b> and <b>/etc/hosts.deny</b>. These checks are applied to all traffic, before the rule processing starts. The default value is <b>no</b> (disabled).  </dd> 
<dt><b>logoutput</b></dt> 
<dd>This value controls where the server sends logoutput. It can be set to <b>syslog</b>[/<b>facility</b>], <b>stdout</b>, <b>stderr</b>, a filename, or a combination. The default is nowhere. Note that if <b>errorlog</b> is also set, there will be a overlap between what is logged there (errors only), and what will be logged here (errors, and everything else).  </dd> 
<dt><b>socksmethod</b></dt> 
<dd>A list of acceptable authentication methods for socks-rules, listed in order of preference. It is thus important that you specify these in the desired order, normally with the more secure methods first. <p>Supported values are <b>bsdauth</b>, <b>gssapi</b>, <b>none</b>, <b>pam.any</b>, <b>pam.address</b>, <b>pam.username</b>, <b>rfc931</b>, and <b>username</b>,</p> <p>If a method is not set in this list it will never be selected. The default is no methods, which means all socks-requests will be blocked.</p> <p>See the section on <b>AUTHENTICATION METHODS</b> for an explanation of the different methods and their meaning.</p>  </dd> 
<dt><b>srchost</b></dt> 
<dd>This keyword allows you to configure a few options that relate to the srchost, i.e., the host the <b>Dante</b> server accepts the connections from. <p>With the <b>nodnsmismatch</b> keyword, the server will not accept connections from addresses having a mismatch between DNS IP address and hostname. Default is to accept them.</p> <p>With the <b>nodnsunknown</b> keyword, the server will not accept connections from addresses without a DNS record. Default is to accept them.</p> <p>With the <b>checkreplyauth</b> keyword, the server will check that the authentication on bind-replies and udp-replies matches that which is set in the rule and global socksmethod. Normally, authentication is not desired on replies, as they are replies sent to the socks-clients from non-socks clients, and thus only a limited set of authentication methods are possible.</p> <p>The methods possible for TCP are the methods not involving the socks protocol in any way, and are listed in the <b>clientmethod</b> section previously mentioned. For UDP-replies, no methods can be used.</p> <p>Default is not to check the authentication on replies.</p>  </dd> 
<dt><b>timeout.connect</b></dt> 
<dd>The number of seconds the server will wait for a connect initiated on behalf of the socks-client to complete. The default is 30. Setting it to 0 will use the systems default.</dd> 
<dt><b>timeout.io</b></dt> 
<dd>The number of seconds an established connection can be idle. The default is 0, meaning forever. See also the &quot;-n&quot; option in the danted(8) manpage. <p>Individual timeouts can be set for TCP and UDP by suffixing io with &quot;.&lt;protocolname&gt;&quot;, i.e. <b>timeout.io.tcp</b> or <b>timeout.io.udp</b>.</p> <p>Individual timeouts can also be set within rules, using the same syntax. The timeout set in the rule will then override the default timeouts for clients matching the rule.</p> </dd> 
<dt><b>timeout.negotiate</b></dt> 
<dd>The number of seconds a client can spend negotiating with the <b>Dante</b> server for a socks session before <b>Dante</b> will close the connection to the client. The default is 30. Set it to 0 for forever, though that is strongly discouraged.</dd> 
<dt><b>timeout.tcp_fin_wait</b></dt> 
<dd>The timeout for the equivalent of TCP's FIN-WAIT-2. The default is 0, which means use the systems default (normally, no timeout).</dd> 
<dt><b>udp.connectdst</b></dt> 
<dd>Enables or disables whether the server should attempt connecting UDP sockets to the destination. Valid values are <b>yes</b> and <b>no</b>. <p>The default is <b>yes</b>, which improves UDP performance, but may not be compatible with some UDP-based application protocols as it means the server can only receive packets from the destination address.</p> <p>The socket will only remain connected as long as the client only sends UDP packets to one destination address. If packets are sent to multiple destinations the socket will no longer remain connected and replies can be received from any destination.</p>  </dd> 
<dt><b>Userids</b></dt> 
<dd>On platforms providing a privilege-model supported by <b>Dante</b>, the <b>Dante</b> server does not use userid-switching via the <a href="/docs/linux/man/2-seteuid/">seteuid</a>(2) system call. On other platforms, it is prudent to set the userid to be used by the <b>Dante</b> server to appropriate values. The <b>Dante</b> server can use two different userids, or three if compiled with libwrap support. They are as follows:</dd> 
<dt><b>user.privileged</b></dt> 
<dd>Username which will be used for doing privileged operations. If you need special privileges to read the danted.conf file or to write the danted.pid file (you can create it manually before starting danted), have anything in your configuration that requires binding privileged TCP/UDP ports (ports below 1024), or use some sort of password-based authentication, this probably needs to be set to root. <p>If not, you can probably set it to the same value as <b>user.unprivileged</b>.</p> </dd> 
<dt><b>user.unprivileged</b></dt> 
<dd>User which the server runs as most of the time. This should be an id with as little privileges as possible. It is recommended that a separate userid is created for this purpose.</dd> 
<dt><b>user.libwrap</b></dt> 
<dd>User used to execute libwrap commands. Normally this should be the same as <b>user.unprivileged</b>  </dd>
</dl> <h2>MODULES</h2>
<p>The following modules are supported by <b>Dante</b>. Modules are purchased separately from Inferno Nettverk A/S and may add extra functionality that is not needed by most users. See the <b>Dante</b> homepage for more information.</p>

<dl> 
<dt><b>bandwidth</b></dt> 
<dd>The <b>bandwidth</b> module gives control over how much bandwidth the <b>Dante</b> server uses on behalf of different clients or to different targets.  </dd> 
<dt><b>redirect</b></dt> 
<dd>The <b>redirect</b> module gives you control over what addresses the server will use on behalf of the clients, as well as allowing you to redirect client requests to a different addresses.  </dd>
</dl> <h2>SOCKET OPTIONS</h2>
<p>The server has support for setting a large number of low-level socket options on both incoming and outgoing traffic. <i>Most users will not need to set any of these options, but some might want</i> <i>to do it, to enable special network features, or to perform various</i> <i>experiments.</i></p>
<p>Options can be set globally as defaults for all traffic, or be set in the access control rules to only affect clients and targets matching the given rule.</p>
<p>The socket options that are available vary between platforms, so during configuration and building of the server the options that are available will be determined. Currently, the following options should be detected, when available, for the specified protocol levels:</p>
 <dl> 
<dt><b>SOCKET</b></dt> 
<dd>so_bindany, so_broadcast, so_debug, so_dontroute, so_jumbo, so_keepalive, so_oobinline, so_priority, so_rcvbuf, so_rcvbufforce, so_rcvlowat, so_sndbuf, so_sndbufforce, so_sndlowat, so_useloopback</dd>
</dl>  <dl> 
<dt><b>TCP</b></dt> 
<dd>tcp_cork, tcp_cwnd, tcp_init_cwnd, tcp_keepcnt, tcp_keepidle, tcp_keepintvl, tcp_linger2, tcp_maxrt, tcp_maxseg, tcp_md5sig, tcp_nodelay, tcp_noopt, tcp_nopush, tcp_sack_enable, tcp_stdurg, tcp_syncnt, tcp_window_clamp</dd>
</dl>  <dl> 
<dt><b>UDP</b></dt> 
<dd>udp_cork</dd>
</dl>  <dl> 
<dt><b>IP</b></dt> 
<dd>ip_auth_level, ip_dontfrag, ip_esp_network_level, ip_esp_trans_level, ip_freebind, ip_ipcomp_level, ip_minttl, ip_mtu_discover, ip_portrange, ip_recvtos, ip_tos, ip_ttl</dd>
</dl> <p>The syntax for setting socket options is as follows:</p>
<p>&lt;direction&gt;.&lt;level&gt;.&lt;option&gt;: &lt;value&gt;</p>
<p>The <b>value</b> field corresponds to the value that the socket option should be set to. For many socket options this is an integer value. The <b>level</b> and <b>option</b> values correspond to the socket names and protocol levels listed above. Both should be in lower-case.</p>
<p>The <b>direction</b> keywords is used to specify whether the socket option should be set for traffic on the internal or the external interface and can have the values <b>internal</b> and <b>external</b>. For example, to set the IP_TOS socket option on outgoing traffic, the following syntax can be used:</p>
<p>external.ip.ip_tos: 0x10</p>
<p>In this example, the argument value (0x10) is specified as a hex value. For some of the socket options the value can also be set symbolically. Currently this is possible for the following options, with the listed values:</p>
 <dl> 
<dt><b>ip_portrange</b></dt> 
<dd>ip_portrange_default, ip_portrange_low, ip_portrange_high</dd>
</dl> <p>The IP_TOS socket option also supports this, but handling this option is somewhat complicated by the same bits having different meanings in different RFCs. Handling this is done with a subfield that indicates the type of argument that should be used. The following subfields are defined and should be added to the name of the socket option as specified below:</p>
 <dl> 
<dt><b>ip_tos.dscp</b></dt> 
<dd>af11 af12 af13 af21 af22 af23 af31 af32 af33 af41 af42 af43 cs0 cs1 cs2 cs3 cs4 cs5 cs6 cs7 ef</dd>
</dl>  <dl> 
<dt><b>ip_tos.prec</b></dt> 
<dd>netcontrol internetcontrol critic_ecp flashoverride flash immediate priority routine</dd>
</dl>  <dl> 
<dt><b>ip_tos.tos</b></dt> 
<dd>lowdelay throughput reliability</dd>
</dl> <p>When numerical arguments are given to subfields, the values are shifted to apply only to the subfield bit range. The following example shows the different ways of setting IP_TOS to <b>lowdelay</b> on external traffic:</p>

<pre>external.ip.ip_tos:     0x10       #base value, numerically
external.ip.ip_tos.tos: 0x08       #subfield, numerically
external.ip.ip_tos.tos: lowdelay   #subfield, symbolically</pre>
<p>The first value sets the value directly, the second sets only the TOS bits, which are shifted relative to the base value. The final line sets the TOS value symbolically.</p>
<p>This functionality gives a large amount of control over socket options, but it should not be used without some understanding of how the kernel allows the socket option to be set, and the limitations that apply when the socket options are set as either defaults or in rules.</p>
<p>Setting a socket option in a client pass or socks-rules will cause any defaults to be overridden. Global options are set before bind() is called on internal sockets, or before connect() is called on external sockets. Options set in client rules are also applied before bind() is called on the internal socket, but cannot be set for the external socket. For socks-rules, both external and internal options can be set, but because the socks-request must be interpreted before the rules can be evaluated, socket options can only be set on internal sockets after the connection has been received.</p>
<p>Some socket options must be set before a connection has been established, while others can only be set after a connection has been established. Others can be set at any time.</p>
<p>Socket options that are not listed above can also be set by specifying the socket option name numerically, for example:</p>
<p>external.ip.10: 0x12</p>
<p>In this example the socket option corresponding to the value 10 will be set. These numbers are platform dependent but can typically be determined by looking at the appropriate system header files. Specifying options numerically might result in some warnings, but allows any socket option to be specified, as long as it takes a numerical argument. This is not the recommended approach for setting socket options, but represents a simple way of setting socket options that are not directly supported by the server, such as local kernel extensions.</p>
 <h2>AUTHENTICATION METHODS</h2>
<p>The <b>Dante</b> server supports the following authentication methods. Some installations of <b>Dante</b> may support only a subset of these, depending on platform support.</p>

<dl> 
<dt><b>none</b></dt> 
<dd>This method requires no form of authentication.</dd> 
<dt><b>username</b></dt> 
<dd>This method requires the client to provide a username and password. This information must match the username and password given in the system password file.</dd> 
<dt><b>gssapi</b></dt> 
<dd>This method requires the setup of a Kerberos environment and can provide strong encryption and authentication, depending on the gssapi settings you choose.</dd> 
<dt><b>rfc931</b></dt> 
<dd>This method requires the host the socks client runs on to provide a rfc931 (&quot;ident&quot;) username for the client. This username match a username given in the system password file.</dd> 
<dt><b>pam.address</b></dt> 
<dd>IP-based (rhosts) PAM authentication.</dd> 
<dt><b>pam.any</b></dt> 
<dd>Will try to match against any type of PAM authentication, depending on the information that is currently available. Normally of limited use, and you should instead set the pam-based method(s) you actually want.</dd> 
<dt><b>pam.username</b></dt> 
<dd>Username/password-based PAM authentication. Similar to the method <b>username</b>, but the information is passed to the PAM subsystem for authentication, rather than <b>Dante</b> using the system password file directly. When using PAM, be wary of memory leakages and other bugs in the external PAM library <b>Dante</b> will have to use on your platform.</dd> 
<dt><b>bsdauth</b></dt> 
<dd>This method requires the available client data to be verified by the BSD Authentication system. Similar to the method <b>username</b>, but passed to the BSD authentication system instead.  </dd>
</dl> <h2>ADDRESSES</h2>
<p>Each address field can consist of an IP address (and where required, a netmask, separated from the IP address by a '<b>/</b>' sign), a hostname, a domainname (designated so by the leading '<b>.</b>'), or an interface name.</p>
<p>An IP address can be given on on IPv4 form, IPv6 form, or as the special value <b>0/0</b>, which matches all IP addresses, be they IPv4 or IPv6. The latter is intended for use in <b>rules</b> that should match both IPv4 and IPv6 clients or targets.</p>
<p>Each address, except the <b>external</b> address, can include an optional <b>port</b> specifier.</p>
 <h2>RULES</h2>
<p>There are two sets of rules and they work at different levels. Rules prefixed with <b>client</b> are checked first and are used to see if the client is allowed to connect to the <b>Dante</b> server. We call them &quot;client-rules&quot;. These rules will start with <b>client pass</b> for a rule that allows the client, or <b>client block</b> for a rule that blocks the client.</p>
<p>It is recommended that the client-rules do not use hostnames but only IP-addresses, both for security and performance reasons. These rules operate at the TCP level.</p>
<p>The other rules, which we call &quot;socks-rules&quot;, are prefixed with <b>socks</b> and operate at the socks protocol level.</p>
<p>These rules will start with <b>socks pass</b> for a rule that allows the client, or <b>socks block</b> for a rule that blocks the client.</p>
<p>These rules are only checked if the client connection has been allowed by the client-rules. The socks-rules are used to evaluate the socks request that the client sends.</p>
<p>While it is less important that these rules use only IP-addresses, provided the client-rules have been configured to only allow access from a pre-defined range of client IP-addresses, it is still recommended.</p>
<p>Both set of rules include a <b>pass</b> or <b>deny</b> keyword. The <b>pass</b>/<b>deny</b> keyword determines whether connections matching the rule are to be passed through or be blocked.</p>
<p>Both the client-rules and the socks-rules also specify a <b>from</b>/<b>to</b> address pair which gives the addresses the rule will match.</p>
<p>In both contexts, <b>from</b> refers to the clients address, i.e., the address the client is connecting to the <b>Dante</b> server from. The <b>to</b> address however refers to different things depending on whether it is used in a client-rule or in a socks-rule.</p>
<p>In the client-rule context, <b>to</b> means the address the request is accepted on, i.e., a address the <b>Dante</b> server listens on.</p>
<p>In the socks-rule context, <b>to</b> means the client's destination address, as expressed in the client's socks request. I.e., the address the <b>Dante</b> server should connect to (for TCP sessions) or send packets to (for UDP session) on behalf of the client.</p>
<p>Both set of rules are evaluated on a &quot;first match is best match&quot; basis. That means, the first rule matched for a particular client or socks request is the rule that will be used.</p>
<p>In addition to the addresses there is a set of optional keywords which can be given. There are two forms of keywords; conditions and actions. For each rule, all conditions are checked and if they match the request, all actions are executed.</p>
<p>The list of condition keywords is: <b>clientcompatibility</b>, <b>clientmethod</b>, <b>command</b>, <b>from</b>, <b>group</b>, <b>socksmethod</b>, <b>protocol</b>, <b>proxyprotocol</b>, <b>to</b>, <b>user</b>.</p>
<p>The list of action keywords is: <b>bandwidth</b>, <b>libwrap</b>, <b>log</b>, <b>session</b>, <b>redirect</b>, <b>timeout.connect</b>, <b>timeout.negotiate</b>, <b>timeout.io</b>, <b>timeout.tcp_fin_wait</b>, and <b>udp.portrange</b>.</p>
<p>The format and content of the keyword as used in client-rules or socks-rules is identical, but client-rules can contain only a subset of the keyword that socks-rules may contain.</p>

<dl> 
 
<dd>The contents of a <b>client-rule</b> can be:</dd> 
<dt><b>bandwidth</b></dt> 
<dd>The clients matching this rule will all share the given amount of bandwidth, measured in bytes per second. Requires the bandwidth module.</dd> 
<dt><b>clientcompatibility</b></dt> 
<dd>Enables certain options for compatibility with broken clients. Valid values are: <b>necgssapi</b>, for compatibility with clients implementing GSSAPI the NEC socks way.</dd> 
<dt><b>from</b></dt> 
<dd>The rule applies to requests coming from the specified address.  </dd> 
<dt><b>group</b></dt> 
<dd>The user must belong to one of the groups given as value. <p>Note that if gssapi-based authentication is used, the username as provided to the <b>Dante</b> server normally includes the Kerberos domain. The name must be listed on the same form here and in the system groupfile (usually /etc/passwd) if it is to be used.</p>  </dd> 
<dt><b>gssapi.enctype</b></dt> 
<dd>Which encryption to enforce for GSSAPI-authenticated communication. Possible values are <b>clear</b>, <b>integrity</b>, or <b>confidentiality</b>. The default is to accept whatever the client offers except <b>clear</b>, as <b>clear</b> is not part of the SOCKS GSSAPI standard.</dd> 
<dt><b>gssapi.keytab</b></dt> 
<dd>Value for keytab to use. The default is &quot;FILE:/etc/danted.keytab&quot;.</dd> 
<dt><b>gssapi.servicename</b></dt> 
<dd>Which servicename to use when involving GSSAPI. Default is &quot;rcmd&quot;.  </dd> 
<dt><b>libwrap</b></dt> 
<dd>The server will pass the specified parameter line to libwrap for execution.</dd> 
<dt><b>log</b></dt> 
<dd>Used to control logging. Accepted keywords are <b>connect</b>, <b>disconnect</b>, <b>data</b>, <b>error</b>, <b>ioop</b>, and <b>tcpinfo</b>. The default is no logging.</dd> 
<dt><b>session</b></dt> 
<dd>Control the max number of sessions or session establishment rate. See below for details.</dd> 
<dt><b>clientmethod</b></dt> 
<dd>Require that the connection be &quot;authenticated&quot; using one of the given clientmethods.</dd> 
<dt><b>pam.servicename</b></dt> 
<dd>Which servicename to use when involving pam. Default is &quot;danted&quot;.</dd> 
<dt><b>port</b></dt> 
<dd>Parameter to <b>from</b>, <b>to</b> and <b>via</b>. Accepts the keywords <b>eq/=, neq/!=, ge/&gt;=, le/&lt;=, gt/&gt;, lt/&lt;</b> followed by a number. A port range can also be given as &quot;port &lt;start #&gt; - &lt;end #&gt;&quot;, which will match all port numbers within the range &lt;start #&gt; and &lt;end #&gt;. <p>The default is to match all ports.</p>  </dd> 
<dt><b>redirect</b></dt> 
<dd>The source and/or destination can be redirected using the <b>redirect</b> statement. Requires the redirect module. <p>The syntax of the redirect statement is as follows:</p>  </dd> 
 
<dd><b>redirect</b> from: <b>ADDRESS</b>    <p>See the redirect manual for detailed information.</p>  </dd> 
<dt><b>socksmethod</b></dt> 
<dd>If the client offers more than one authentication method, <b>Dante</b> will select the method to use based on the order the methods are listed here. Valid values are the same as in the global <b>socksmethod</b> line. Normally there will be no need to set this keyword in a client-rule, but if it is set and the client offers none of the methods listed, the client will be blocked at this stage.  </dd> 
<dt><b>timeout.negotiate</b></dt> 
<dd>See the global <b>timeout.negotiate</b> option.</dd> 
<dt><b>to</b></dt> 
<dd>The rule applies to requests going to the address given as value.</dd> 
<dt><b>user</b></dt> 
<dd>The user must match one of the names given as value. If no <b>user</b> value is given for a rule requiring usernames, the effect will be the same as listing every user in the password file. <p>Note that if gssapi-based authentication is used, the username as provided to the <b>Dante</b> server normally includes the Kerberos domain. The name must be listed on the same form here if it is to be used.</p>  </dd> 
 
<dd>The contents of a <b>socks-rule</b> can be:</dd> 
<dt><b>bandwidth</b></dt> 
<dd>The clients matching this rule will all share the given amount of bandwidth, measured in bytes per second. Requires the bandwidth module.</dd> 
<dt><b>bsdauth.stylename</b></dt> 
<dd>The name of the BSD authentication style to use. The default is to not specify a value, causing the default system style to be used.</dd> 
<dt><b>command</b></dt> 
<dd>The rule applies to the given commands. Valid commands are <b>bind</b>, <b>bindreply</b>, <b>connect</b>, <b>udpassociate</b> and <b>udpreply</b>. Can be used instead of, or to complement, <b>protocol</b>. The default is all commands valid for the protocols allowed by the rule.</dd> 
<dt><b>from</b></dt> 
<dd>The rule applies to requests coming from the address given as value.</dd> 
<dt><b>group</b></dt> 
<dd>The user must belong to one of the groups given as value.</dd> 
<dt><b>libwrap</b></dt> 
<dd>The server will pass the line to libwrap for execution.</dd> 
<dt><b>log</b></dt> 
<dd>Used to control logging. Accepted keywords are <b>connect</b>, <b>disconnect</b>, <b>data</b>, <b>ioop</b>, and <b>tcpinfo</b>.</dd> 
<dt><b>session</b></dt> 
<dd>Control the max number of sessions or session establishment rate. See</dd> 
<dt><b>socksmethod</b></dt> 
<dd>Require that the connection be established using one of the given authentication methods. A <b>method</b> normally refers to the socks client part of the rule, and thus authenticates the client, and not the target destination (see <b>checkreplyauth</b> for information about authentication the target destination). Valid values are the same as in the global <b>socksmethod</b> line.</dd> 
<dt><b>pam.servicename</b></dt> 
<dd>What servicename to use when involving pam. Default is &quot;danted&quot;.  </dd> 
<dt><b>port</b></dt> 
<dd>Parameter to <b>from</b>, <b>to</b> and <b>via</b>. Accepts the keywords <b>eq/=, neq/!=, ge/&gt;=, le/&lt;=, gt/&gt;, lt/&lt;</b> followed by a number. A portrange can also be given as &quot;port &lt;start #&gt; - &lt;end #&gt;&quot;, which will match all port numbers within the range &lt;start #&gt; and &lt;end #&gt;. <p>The default is all ports.</p>  </dd> 
<dt><b>protocol</b></dt> 
<dd>The rule applies to the given protocols. Valid values are <b>tcp</b> and <b>udp</b>. The default is all supported protocols that can apply to the given <b>commands</b>.</dd> 
<dt><b>proxyprotocol</b></dt> 
<dd>The rule applies to requests using the given proxy protocol. Valid proxy protocols are <b>socks_v4</b> and <b>socks_v5</b>. The default is all supported proxy protocols.</dd> 
<dt><b>redirect</b></dt> 
<dd>The source and/or destination can be redirected using the <b>redirect</b> statement. Requires the redirect module. <p>The syntax of the redirect statement is as follows:</p>  </dd> 
 
<dd><b>redirect</b> from: <b>ADDRESS</b>  </dd> 
 
<dd><b>redirect</b> to: <b>ADDRESS</b> <p>The semantics of <b>from</b> and <b>to</b> vary according to <b>command</b>. See the redirect manual for detailed information.</p>  </dd> 
<dt><b>timeout.connect</b></dt> 
<dd>See the global <b>timeout.connect</b> option.</dd> 
<dt><b>timeout.io</b></dt> 
<dd>See the global <b>timeout.io</b> option.</dd> 
<dt><b>timeout.tcp_fin_wait</b></dt> 
<dd>See the global <b>timeout.tcp_fin_wait</b> option.  </dd> 
<dt><b>to</b></dt> 
<dd>The rule applies to requests going to or using the address given as value. Note that the meaning of this address is affected by <b>command</b>.  </dd> 
<dt><b>udp.portrange</b></dt> 
<dd>The argument to this keyword is two port numbers, separated by a dash ('-'). They specify the UDP port-range that will be used between the <b>socks-client</b> and the <b>Dante-server for UDP</b> <b>packets. Note that this has no relation to the UDP port-range</b> <b>used between the </b><b>Dante-server and external, non-socks, clients/servers.</b></dd> 
<dt><b>user</b></dt> 
<dd>The user must match one of the names given as value. If no <b>user</b> value is given for a rule requiring usernames, the effect will be the same as listing every user in the password file.</dd>
</dl> <h2>SESSION</h2>
<p>The <b>session</b> keyword can be used any any rule to limit the number of active sessions and the rate at which they are established. There are two main commands for this; <b>session.max</b>, that controls the max number of sessions that can be matched, and <b>session.throttle</b>, that controls the connection rate. These commands can be applied both for the total limit for all matching clients and can be set as global defaults or in any of the rule types. The <b>session.max</b> keyword takes a number corresponding to the highest number of allowed simultaneous connections as an argument. The <b>session.throttle</b> keyword takes two number separated by a slash character, with the first representing the number of connections and the latter a time duration in seconds. If more than the specified number of connections are received in the specified number of seconds, additional connections will be dropped.</p>
<p>Stateful session tracking on a per IP-address basis is also supported. For stateful tracking, the limits apply to each connection with a matching IP-address, with the <b>session.state.key</b> keyword is used to control how the IP-address is determined. Currently two values are supported, <b>from</b> and <b>hostid</b>. The former causes the limit to be applied to all hosts with the same source IP-address and the latter to all TCP connections with the same hostid value. If a hostid value is used, the <b>session.state.key.hostindex</b> keyword can be used to choose which of the to hostid values are used, with the first value being the default.</p>
<p>Limits are evaluated first for client rules, then for hostid rules, and finally for socks rules. By default, a limit set in a matching client rule will be used also any subsequent matching hostid or socks rules, unless either of these rules also have session limit keywords. This session inheritance can be disabled in client and hostid rules, causing them to only apply in the rule in which they appear. This is done by setting the <b>session.inheritable</b> to <b>no</b>.</p>
<p>The session keywords must be set in a rule (either client, hostid, or socks), setting them globally is not supported.</p>
 <h2>TRAFFIC MONITORING</h2>
<p>The Dante server can be configured to monitor the traffic passing through it, and trigger alarms based on the observed network traffic.</p>
<p>The alarms are specified in so-called monitors. These objects have the same general format as the rules Dante uses for access control and enable perform passive monitoring of network traffic, or the lack of network traffic.</p>
<p>The following example shows the general monitor syntax, specifying a monitor without any monitoring operations:</p>

<p><br/> monitor {
<br/> from: 0.0.0.0/0 to: www.example.org port = 80
<br/> protocol: tcp
<br/> }</p>
<p>A monitor can include many of the same keywords that are available in the Dante ACL rules. The following subset is currently supported:</p>
 <dl> 
<dt><b>from</b></dt> 
<dd>Normally specifies what SOCKS client addresses/networks to monitor.</dd> 
<dt><b>to</b></dt> 
<dd>Normally specifies what target addresses/networks to monitor.</dd> 
<dt><b>protocol</b></dt> 
<dd>Can be used to restrict monitoring to a certain protocol (TCP, UDP or both). Note: only TCP should be used for now.</dd> 
<dt><b>hostid</b></dt> 
<dd>Can be used to restrict monitoring to only clients with a specific hostid value set.</dd> 
<dt><b>hostindex</b></dt> 
<dd>Used along with the hostid keyword to control which of the two possible hostid values will be used when matching.</dd>
</dl> <p>NOTE: It is currently recommended that the protocol keyword is always specified and set to tcp because there is currently only limited support for monitoring of UDP traffic, and testing of UDP traffic monitoring has not been done.</p>
<p>The main function of monitors is to provide a container for one or more alarms, which are specified using a new set of keywords not available for other rules. Alarms specify a condition that will cause Dante to log a warning if the condition is triggered.</p>
<p>Active TCP sessions will at most match one monitor, but multiple alarms can be specified in a single monitor. This makes it possible to specify multiple sets of conditions for the same TCP sessions, depending on what network interface the traffic is transferred on and whether the traffic is being received or transmitted.</p>
<p>Alarms can trigger as a result of periods of no or little data being transmitted, or a large numbers of TCP connections disconnecting during a short period of time, or for other reasons. See below for a complete list of what conditions alarms can be enabled for.</p>
 <h3><b>Data</b> <b>alarms</b></h3>
<p>Adding an alarm.data keyword to a monitor will result in warnings being logged if there are periods with too little network traffic.</p>
<p>Dante has four network paths and data alarms can be configured independently for each of them:</p>
 <dl> 
<dt><b>internal.alarm.data.recv</b></dt> 
<dd>Data received on Dante's internal interface (data sent from the SOCKS clients to Dante).</dd> 
<dt><b>internal.alarm.data.send</b></dt> 
<dd>Data sent out on Dante's internal interface (data sent from Dante to the SOCKS clients).</dd> 
<dt><b>external.alarm.data.recv</b></dt> 
<dd>Data received on Dante's external interface (data sent from the target servers to Dante).</dd> 
<dt><b>external.alarm.data.send</b></dt> 
<dd>Data sent out on Dante's external interface (data sent from Dante to the target servers).</dd>
</dl> <p>The data.alarm keyword takes two parameters: a byte count and a duration in seconds. The alarm will trigger if the specified number of seconds pass with only the specified number of bytes (or less) being transmitted.</p>
<p>The syntax is as follows:</p>
<p><b>internal.alarm.data.recv: DATALIMIT in INTERVAL</b></p>
<p>The DATALIMIT is a number that specifies the byte limit. The INTERVAL is a number that specifies the duration. If only DATALIMIT bytes (or less) have been transferred during a period of INTERVAL seconds, an alarm will trigger in Dante.</p>
<p>Data alarms trigger when a period of data idleness has been detected. Once a data alarm has triggered it will remain active until it is cleared. A warning will be logged when the alarm triggers and than again when the alarm condition is cleared. In between these two points no warnings related to this alarm will be logged. This avoids repeating the same alarm/warning multiple times during network problems that last for an extended amount of time. When the alarm is cleared, Dante will also include information about how long the alarm condition lasted.</p>
<p>A data alarm can be cleared in two ways; automatically, once enough data has been transferred in a short enough amount of time, or manually, by sending the Dante server a SIGHUP signal. A SIGHUP will cause all active alarms to be cleared. No log messages indicating that the alarms have cleared will be logged when alarms are cleared in this way.</p>
<p>Once an alarm has been cleared, it can trigger again if enough data is not being transferred.</p>
<p>Note that data alarms will trigger regardless of whether there are active sessions matching the monitor or not; if enough data is not being transmitted or received, a data alarm will trigger. Alarms will trigger also shortly after server startup, if the Dante server does not receive sufficient traffic to prevent the alarms from triggering.</p>
<p>Note that the message indicating that an alarm has cleared is not logged if the alarm was cleared due to a SIGHUP signal being received.</p>
 <h3>Disconnect alarms</h3>
<p>The disconnect alarms are related to connection disconnects and by using the alarm.disconnect keyword the Dante server can log warnings based on the number and rate of terminated connections.</p>
<p>There are two variants of the alarm keyword, one for the internal network interface, between the SOCKS clients and Dante, and one for the external interface, between the Dante server and the target servers:</p>
 <dl> 
<dt><b>internal.alarm.disconnect</b></dt> 
<dd>Connections between SOCKS clients and the Dante server.</dd> 
<dt><b>external.alarm.disconnect</b></dt> 
<dd>Connections between the Dante server and target servers.</dd>
</dl> <p>Each alarm keyword takes three parameters, a minimum count, a ratio value, and a time interval. The following format is used:</p>
<p>internal.alarm.disconnect: MINCOUNT/RATIO in INTERVAL</p>
<p>The MINCOUNT is the minimum number of connections that must be disconnected for the alarm to trigger. The RATIO is used together with the MINCOUNT to express the number of connections, relative to the total number of connections that have existed in the time period, that must be disconnected for the alarm to trigger. The INTERVAL is the time in seconds within which the disconnects must occur for the alarm to trigger.</p>
<p>To set values that are useful, some knowledge about the expected amount of network traffic and number of sessions is required. If the rate of disconnects, as a percentage, is lower than the ratio specified, an alarm will not trigger. Conversely, if the MINCOUNT is set too low, alarms might trigger too frequently because only a small number of disconnects might be sufficient to achieve the required number of disconnects and disconnect ratio at times when there are only a few active sessions.</p>
<p>Only connections that are terminated on the specified interface are counted, i.e., an external.alarm.disconnect alarm will only trigger for connections that are terminated on the network interface between the Dante server and the target server, either by the target server closing the connection to Dante or by Dante receiving a fatal network error from that side of the connection (e.g., a TCP RST packet).</p>
<p>Connections that are closed on the internal interface (by the SOCKS clients) will not count towards a disconnect alarm on the external side. Likewise, connections closed by target servers will not count towards a disconnect alarm on the internal side.</p>
<p>A practical consequence of this is that if a large number of connections are simultaneously closed by both the client and the target server, each connection will only be counted as a disconnect on one of the sides; either the external side or the internal side, depending on which side closes the connection first.</p>
<p>Alarms trigger each time a sufficient number disconnects occur. Each sufficiently large burst of disconnects will result in an alarm, but normally at most one warning per alarm will be logged during each time interval, though this might change in a later version of Dante.</p>
<p>Separate alarms are produced for each distinct alarm keyword when multiple alarms are specified in a monitor rule.</p>
 <h2>ROUTES</h2>
<p>The routes are specified with a <b>route</b> keyword. Inside a pair of curly braces ({}) a set of keywords control the behavior of the route. See dante.conf(5) for a description. This is used to perform so-called &quot;server-chaining&quot;, where one socks-server connects to another socks-server further upstream.</p>
<p>The syntax for these routes is the same as the routes used by the client. Please see dante.conf(5) for information about the route syntax.</p>
<p>There are however some special things one need to be aware of regarding serverchaining and routes specified for the server:</p>
<dl> 
 
<dd>At present serverchaining is only supported for the <b>tcp connect</b> command.</dd> 
 
<dd>If the route specifies that a username/password-method should be offered to the upstream proxy, <b>Dante</b> will forward the username/password received from its own client to the foreign upstream proxy, meaning the upstream proxy will receive the user's username and password in cleartext from <b>Dante.</b></dd> 
 
<dd>At present serverchaining does not scale well in <b>Dante</b> and should not be used for anything but minimal client loads.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>See the example/ directory in the distribution.</p> <h2>FILES</h2>
<pre>/etc/danted.conf   <b>Dante</b> server configuration file.
/etc/passwd       systemfile used when doing standard username/password
                  authentication.</pre> <h2>AUTHORS</h2>
<p>For inferno Nettverk A/S: <br/> Michael Shuldman <br/> Karl-Andre' Skevik</p> <h2>SEE ALSO</h2>
<p>danted(8), dante.conf(5), <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5)</p>

<p>Information about new releases and other related issues can be found on the <b>Dante</b> WWW home page: http://www.inet.no/dante/</p>
<p>Information about commercial support can be found on the <b>Dante</b> WWW support page: http://www.inet.no/dante/support.html</p>
