---

title: "sshuttle(1)"
name: "sshuttle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshuttle/"
description: "sshuttle – sshuttle documentation"
---

<p>sshuttle – sshuttle documentation</p> <h2>SYNOPSIS</h2>
<pre><code>sshuttle [options] -r [username@]sshserver[:port] &lt;subnets …&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>sshuttle</b> allows you to create a VPN connection from your machine to any remote server that you can connect to via ssh, as long as that server has a sufficiently new Python installation.</p>
<p>To work, you must have root access on the local machine, but you can have a normal account on the server.</p>
<p>It’s valid to run <b>sshuttle</b> more than once simultaneously on a single client machine, connecting to a different server every time, so you can be on more than one VPN at once.</p>
<p>If run on a router, <b>sshuttle</b> can forward traffic for your entire subnet to the VPN.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>&lt;subnets&gt;</b></dt> 
<dd>A list of subnets to route over the VPN, in the form <b>a.b.c.d[/width][port[-port]]</b>. Valid examples are 1.2.3.4 (a single IP address) and 1.2.3.4/32 (equivalent to 1.2.3.4), 1.2.3.0/24 (a 24-bit subnet, ie. with a 255.255.255.0 netmask). Specify subnets 0/0 to match all IPv4 addresses and ::/0 to match all IPv6 addresses. Any of the previous examples are also valid if you append a port or a port range, so 1.2.3.4:8000 will only tunnel traffic that has as the destination port 8000 of 1.2.3.4 and 1.2.3.0/24:8000-9000 will tunnel traffic going to any port between 8000 and 9000 (inclusive) for all IPs in the 1.2.3.0/24 subnet. A hostname can be provided instead of an IP address. If the hostname resolves to multiple IPs, all of the IPs are included. If a width is provided with a hostname, the width is applied to all of the hostnames IPs (if they are all either IPv4 or IPv6). Widths cannot be supplied to hostnames that resolve to both IPv4 and IPv6. Valid examples are example.com, example.com:8000, example.com/24, example.com/24:8000 and example.com:8000-9000.</dd>
</dl><dl> 
<dt><b>--method &lt;auto|nat|nft|tproxy|pf|ipfw&gt;</b></dt> 
<dd>Which firewall method should sshuttle use? For auto, sshuttle attempts to guess the appropriate method depending on what it can find in PATH. The default value is auto.</dd>
</dl><dl> 
<dt><b>-l &lt;[ip:]port&gt;, --listen=&lt;[ip:]port&gt;</b></dt> 
<dd>Use this ip address and port number as the transparent proxy port. By default <b>sshuttle</b> finds an available port automatically and listens on IP 127.0.0.1 (localhost), so you don’t need to override it, and connections are only proxied from the local machine, not from outside machines. If you want to accept connections from other machines on your network (ie. to run <b>sshuttle</b> on a router) try enabling IP Forwarding in your kernel, then using <b>--listen 0.0.0.0:0</b>. You can use any name resolving to an IP address of the machine running <b>sshuttle</b>, e.g. <b>--listen localhost</b>. <p>For the nft, tproxy and pf methods this can be an IPv6 address. Use this option with comma separated values if required, to provide both IPv4 and IPv6 addresses, e.g. <b>--listen 127.0.0.1:0,[::1]:0</b>.</p> </dd>
</dl><dl> 
<dt><b>-H, --auto-hosts</b></dt> 
<dd>Scan for remote hostnames and update the local /etc/hosts file with matching entries for as long as the VPN is open. This is nicer than changing your system’s DNS (/etc/resolv.conf) settings, for several reasons. First, hostnames are added without domain names attached, so you can <b>ssh thatserver</b> without worrying if your local domain matches the remote one. Second, if you <b>sshuttle</b> into more than one VPN at a time, it’s impossible to use more than one DNS server at once anyway, but <b>sshuttle</b> correctly merges /etc/hosts entries between all running copies. Third, if you’re only routing a few subnets over the VPN, you probably would prefer to keep using your local DNS server for everything else. <p><b>sshuttle</b> tries to store a cache of the hostnames in ~/.sshuttle.hosts on the remote host. Similarly, it tries to read the file when you later reconnect to the host with –auto-hosts enabled to quickly populate the host list. When troubleshooting this feature, try removing this file on the remote host when sshuttle is not running.</p> </dd>
</dl><dl> 
<dt><b>-N, --auto-nets</b></dt> 
<dd>In addition to the subnets provided on the command line, ask the server which subnets it thinks we should route, and route those automatically. The suggestions are taken automatically from the server’s routing table. <p>This feature does not detect IPv6 routes. Specify IPv6 subnets manually. For example, specify the <b>::/0</b> subnet on the command line to route all IPv6 traffic.</p> </dd>
</dl><dl> 
<dt><b>--dns</b></dt> 
<dd>Capture local DNS requests and forward to the remote DNS server. All queries to any of the local system’s DNS servers (/etc/resolv.conf and, if it exists, /run/systemd/resolve/resolv.conf) will be intercepted and resolved on the remote side of the tunnel instead, there using the DNS specified via the <b>--to-ns</b> option, if specified. Only plain DNS traffic sent to these servers on port 53 are captured.</dd>
</dl><dl> 
<dt><b>--ns-hosts=&lt;server1[,server2[,server3[...]]]&gt;</b></dt> 
<dd>Capture local DNS requests to the specified server(s) and forward to the remote DNS server. Contrary to the <b>--dns</b> option, this flag allows to specify the DNS server(s) the queries to which to intercept, instead of intercepting all DNS traffic on the local machine. This can be useful when only certain DNS requests should be resolved on the remote side of the tunnel, e.g. in combination with dnsmasq.</dd>
</dl><dl> 
<dt><b>--to-ns=&lt;server&gt;</b></dt> 
<dd>The DNS to forward requests to when remote DNS resolution is enabled. If not given, sshuttle will simply resolve using the system configured resolver on the remote side (via /etc/resolv.conf on the remote side).</dd>
</dl><dl> 
<dt><b>--python</b></dt> 
<dd>Specify the name/path of the remote python interpreter. The default is to use <b>python3</b> (or <b>python</b>, if <b>python3</b> fails) in the remote system’s PATH.</dd>
</dl><dl> 
<dt><b>-r &lt;[username@]sshserver[:port]&gt;, --remote=&lt;[username@]sshserver[:port]&gt;</b></dt> 
<dd>The remote hostname and optional username and ssh port number to use for connecting to the remote server. For example, example.com, &lt;testuser@example.com&gt;, &lt;testuser@example.com&gt;:2222, or example.com:2244. This hostname is passed to ssh, so it will recognize any aliases and settings you may have configured in ~/.ssh/config.</dd>
</dl><dl> 
<dt><b>-x &lt;subnet&gt;, --exclude=&lt;subnet&gt;</b></dt> 
<dd>Explicitly exclude this subnet from forwarding. The format of this option is the same as the <b>&lt;subnets&gt;</b> option. To exclude more than one subnet, specify the <b>-x</b> option more than once. You can say something like <b>0/0 -x 1.2.3.0/24</b> to forward everything except the local subnet over the VPN, for example.</dd>
</dl><dl> 
<dt><b>-X &lt;file&gt;, --exclude-from=&lt;file&gt;</b></dt> 
<dd>Exclude the subnets specified in a file, one subnet per line. Useful when you have lots of subnets to exclude.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print more information about the session. This option can be used more than once for increased verbosity. By default, <b>sshuttle</b> prints only error messages.</dd>
</dl><dl> 
<dt><b>-e, --ssh-cmd</b></dt> 
<dd>The command to use to connect to the remote server. The default is just <b>ssh</b>. Use this if your ssh client is in a non-standard location or you want to provide extra options to the ssh command, for example, <b>-e 'ssh -v'</b>.</dd>
</dl><dl> 
<dt><b>--remote-shell</b></dt> 
<dd>For Windows targets, specify configured remote shell program alternative to defacto posix shell. It would be either <b>cmd</b> or <b>powershell</b> unless something like git-bash is in use.</dd>
</dl><dl> 
<dt><b>--no-cmd-delimiter</b></dt> 
<dd>Do not add a double dash (–) delimiter before invoking Python on the remote host. This option is useful when the ssh command used to connect is a custom command that does not interpret this delimiter correctly.</dd>
</dl><dl> 
<dt><b>--seed-hosts</b></dt> 
<dd>A comma-separated list of hostnames to use to initialize the <b>--auto-hosts</b> scan algorithm. <b>--auto-hosts</b> does things like poll netstat output for lists of local hostnames, but can speed things up if you use this option to give it a few names to start from. <p>If this option is used <i>without</i> <b>--auto-hosts</b>, then the listed hostnames will be scanned and added, but no further hostnames will be added.</p> </dd>
</dl><dl> 
<dt><b>--no-latency-control</b></dt> 
<dd>Sacrifice latency to improve bandwidth benchmarks. ssh uses really big socket buffers, which can overload the connection if you start doing large file transfers, thus making all your other sessions inside the same tunnel go slowly. Normally, <b>sshuttle</b> tries to avoid this problem using a “fullness check” that allows only a certain amount of outstanding data to be buffered at a time. But on high-bandwidth links, this can leave a lot of your bandwidth underutilized. It also makes <b>sshuttle</b> seem slow in bandwidth benchmarks (benchmarks rarely test ping latency, which is what <b>sshuttle</b> is trying to control). This option disables the latency control feature, maximizing bandwidth usage. Use at your own risk.</dd>
</dl><dl> 
<dt><b>--latency-buffer-size</b></dt> 
<dd>Set the size of the buffer used in latency control. The default is <b>32768</b>. Changing this option allows a compromise to be made between latency and bandwidth without completely disabling latency control (with <b>--no-latency-control</b>).</dd>
</dl><dl> 
<dt><b>-D, --daemon</b></dt> 
<dd>Automatically fork into the background after connecting to the remote server. Implies <b>--syslog</b>.</dd>
</dl><dl> 
<dt><b>-s &lt;file&gt;, --subnets=&lt;file&gt;</b></dt> 
<dd>Include the subnets specified in a file instead of on the command line. One subnet per line.</dd>
</dl><dl> 
<dt><b>--syslog</b></dt> 
<dd>after connecting, send all log messages to the <b><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</b> service instead of stderr. This is implicit if you use <b>--daemon</b>.</dd>
</dl><dl> 
<dt><b>--pidfile=&lt;pidfilename&gt;</b></dt> 
<dd>when using <b>--daemon</b>, save <b>sshuttle</b>’s pid to <i>pidfilename</i>. The default is <b>sshuttle.pid</b> in the current directory.</dd>
</dl><dl> 
<dt><b>--disable-ipv6</b></dt> 
<dd>Disable IPv6 support for methods that support it (nat, nft, tproxy, and pf).</dd>
</dl><dl> 
<dt><b>--firewall</b></dt> 
<dd>(internal use only) run the firewall manager. This is the only part of <b>sshuttle</b> that must run as root. If you start <b>sshuttle</b> as a non-root user, it will automatically run <b>sudo</b> or <b>su</b> to start the firewall manager, but the core of <b>sshuttle</b> still runs as a normal user.</dd>
</dl><dl> 
<dt><b>--hostwatch</b></dt> 
<dd>(internal use only) run the hostwatch daemon. This process runs on the server side and collects hostnames for the <b>--auto-hosts</b> option. Using this option by itself makes it a lot easier to debug and test the <b>--auto-hosts</b> feature.</dd>
</dl><dl> 
<dt><b>--sudoers-no-modify</b></dt> 
<dd>sshuttle prints a configuration to stdout which allows a user to run sshuttle without a password. This option is INSECURE because, with some cleverness, it also allows the user to run any command as root without a password. The output also includes a suggested method for you to install the configuration. <p>Use –sudoers-user to modify the user that it applies to.</p> </dd>
</dl><dl> 
<dt><b>--sudoers-user</b></dt> 
<dd>Set the user name or group with %group_name for passwordless operation. Default is the current user. Set to ALL for all users (NOT RECOMMENDED: See note about security in –sudoers-no-modify documentation above). Only works with the –sudoers-no-modify option.</dd>
</dl><dl> 
<dt><b>-t &lt;mark&gt;, --tmark=&lt;mark&gt;</b></dt> 
<dd>An option used by the tproxy method: Use the specified traffic mark. The mark must be a hexadecimal value. Defaults to 0x01.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print program version.</dd>
</dl><h2>CONFIGURATION FILE</h2>
<p>All the options described above can optionally be specified in a configuration file.</p>
<p>To run <b>sshuttle</b> with options defined in, e.g., <i>/etc/sshuttle.conf</i> just pass the path to the file preceded by the <i>@</i> character, e.g. <i>@/etc/sshuttle.conf</i>.</p>
<p>When running <b>sshuttle</b> with options defined in a configuration file, options can still be passed via the command line in addition to what is defined in the file. If a given option is defined both in the file and in the command line, the value in the command line will take precedence.</p>
<p>Arguments read from a file must be one per line, as shown below:</p> 
<pre>value
--option1
value1
--option2
value2
</pre>
<p>The configuration file supports comments for human-readable annotations. For example:</p> 
<pre># company-internal API
8.8.8.8/32
# home IoT
192.168.63.0/24
</pre>
<h2>ENVIRONMENT VARIABLE</h2>
<p>You can specify command line options with the <i>SSHUTTLE_ARGS</i> environment variable. If a given option is defined in both the environment variable and command line, the value on the command line will take precedence.</p>
<p>For example:</p> 
<pre>SSHUTTLE_ARGS=&quot;-e 'ssh -v' --dns&quot; sshuttle -r example.com 0/0
</pre>
<h2>EXAMPLES</h2>
<p>Use the following command to route all IPv4 TCP traffic through remote (-r) host example.com (and possibly other traffic too, depending on the selected –method). The 0/0 subnet, short for 0.0.0.0/0, matches all IPv4 addresses. The ::/0 subnet, matching all IPv6 addresses could be added to the example. We also exclude (-x) example.com:22 so that we can establish ssh connections from our local machine to the remote host without them being routed through sshuttle. Excluding the remote host may be necessary on some machines for sshuttle to work properly. Press Ctrl+C to exit. To also route DNS queries through sshuttle, try adding –dns. Add or remove -v options to see more or less information:</p> 
<pre>$ sshuttle -r example.com -x example.com:22 0/0
Starting sshuttle proxy (version ...).
[local sudo] Password:
fw: Starting firewall with Python version 3.9.5
fw: ready method name nat.
c : IPv6 disabled since it isn't supported by method nat.
c : Method: nat
c : IPv4: on
c : IPv6: off (not available with nat method)
c : UDP : off (not available with nat method)
c : DNS : off (available)
c : User: off (available)
c : Subnets to forward through remote host (type, IP, cidr mask width, startPort, endPort):
c :   (&lt;AddressFamily.AF_INET: 2&gt;, '0.0.0.0', 0, 0, 0)
c : Subnets to exclude from forwarding:
c :   (&lt;AddressFamily.AF_INET: 2&gt;, '...', 32, 22, 22)
c :   (&lt;AddressFamily.AF_INET: 2&gt;, '127.0.0.1', 32, 0, 0)
c : TCP redirector listening on ('127.0.0.1', 12299).
c : Starting client with Python version 3.9.5
c : Connecting to server...
user@example.com's password:
 s: Starting server with Python version 3.6.8
 s: latency control setting = True
 s: auto-nets:False
c : Connected to server.
fw: setting up.
fw: iptables -w -t nat -N sshuttle-12299
fw: iptables -w -t nat -F sshuttle-12299
...
Accept: 192.168.42.121:60554 -&gt; 77.141.99.22:22.
^C
c : Keyboard interrupt: exiting.
c : SW'unknown':Mux#1: deleting (1 remain)
c : SW#7:192.168.42.121:60554: deleting (0 remain)
</pre>
<p>Connect to a remote server, with automatic hostname and subnet guessing:</p> 
<pre>$ sshuttle -vNHr example.com -x example.com:22
Starting sshuttle proxy (version ...).
[local sudo] Password:
fw: Starting firewall with Python version 3.9.5
fw: ready method name nat.
c : IPv6 disabled since it isn't supported by method nat.
c : Method: nat
c : IPv4: on
c : IPv6: off (not available with nat method)
c : UDP : off (not available with nat method)
c : DNS : off (available)
c : User: off (available)
c : Subnets to forward through remote host (type, IP, cidr mask width, startPort, endPort):
c : NOTE: Additional subnets to forward may be added below by --auto-nets.
c : Subnets to exclude from forwarding:
c :   (&lt;AddressFamily.AF_INET: 2&gt;, '...', 32, 22, 22)
c :   (&lt;AddressFamily.AF_INET: 2&gt;, '127.0.0.1', 32, 0, 0)
c : TCP redirector listening on ('127.0.0.1', 12300).
c : Starting client with Python version 3.9.5
c : Connecting to server...
user@example.com's password:
 s: Starting server with Python version 3.6.8
 s: latency control setting = True
 s: auto-nets:True
c : Connected to server.
c : seed_hosts: []
 s: available routes:
 s:   77.141.99.0/24
fw: setting up.
fw: iptables -w -t nat -N sshuttle-12300
fw: iptables -w -t nat -F sshuttle-12300
...
c : Accept: 192.168.42.121:60554 -&gt; 77.141.99.22:22.
^C
c : Keyboard interrupt: exiting.
c : SW'unknown':Mux#1: deleting (1 remain)
c : SW#7:192.168.42.121:60554: deleting (0 remain)
</pre>
<p>Run <b>sshuttle</b> with a <i>/etc/sshuttle.conf</i> configuration file:</p> 
<pre>$ sshuttle @/etc/sshuttle.conf
</pre>
<p>Use the options defined in <i>/etc/sshuttle.conf</i> but be more verbose:</p> 
<pre>$ sshuttle @/etc/sshuttle.conf -vvv
</pre>
<p>Override the remote server defined in <i>/etc/sshuttle.conf</i>:</p> 
<pre>$ sshuttle @/etc/sshuttle.conf -r otheruser@test.example.com
</pre>
<p>Example configuration file:</p> 
<pre>192.168.0.0/16
--remote
user@example.com
</pre>
<h2>DISCUSSION</h2>
<p>When it starts, <b>sshuttle</b> creates an ssh session to the server specified by the <b>-r</b> option.</p>
<p>After connecting to the remote server, <b>sshuttle</b> uploads its (python) source code to the remote end and executes it there. Thus, you don’t need to install <b>sshuttle</b> on the remote server, and there are never <b>sshuttle</b> version conflicts between client and server.</p>
<p>Unlike most VPNs, <b>sshuttle</b> forwards sessions, not packets. That is, it uses kernel transparent proxying (<i>iptables</i> <i>REDIRECT</i> rules on Linux) to capture outgoing TCP sessions, then creates entirely separate TCP sessions out to the original destination at the other end of the tunnel.</p>
<p>Packet-level forwarding (eg. using the tun/tap devices on Linux) seems elegant at first, but it results in several problems, notably the ‘tcp over tcp’ problem. The tcp protocol depends fundamentally on packets being dropped in order to implement its congestion control algorithm; if you pass tcp packets through a tcp-based tunnel (such as ssh), the inner tcp packets will never be dropped, and so the inner tcp stream’s congestion control will be completely broken, and performance will be terrible. Thus, packet-based VPNs (such as IPsec and openvpn) cannot use tcp-based encrypted streams like ssh or ssl, and have to implement their own encryption from scratch, which is very complex and error prone.</p>
<p><b>sshuttle</b>’s simplicity comes from the fact that it can safely use the existing ssh encrypted tunnel without incurring a performance penalty. It does this by letting the client-side kernel manage the incoming tcp stream, and the server-side kernel manage the outgoing tcp stream; there is no need for congestion control to be shared between the two separate streams, so a tcp-based tunnel is fine.</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/1-ssh/">ssh</a>(1)</b>, <b><a href="/docs/linux/man/1-python/">python</a>(1)</b></p><h2>Author</h2>
<p>Brian May</p> <h2>Copyright</h2>
<p>2016, Brian May</p>
