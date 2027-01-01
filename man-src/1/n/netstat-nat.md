---

title: "netstat-nat(1)"
name: "netstat-nat"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netstat-nat/"
description: "netstat-nat – extract and filter NAT/firewall connection data"
---

<p><code>netstat-nat</code> – extract and filter NAT/firewall connection data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>netstat-nat</code></td> <td>[<code>-no</code>] [<code>-x</code>|<code>-X</code>[<var>width</var>]] {[<code>-G</code>] [<code>-S</code>|<code>-D</code>]}|[<code>-L</code>|<code>-R</code>] [<code>-s</code> <var>ource</var>]… [<code>-d</code> <var>estination</var>]… [<code>-g</code> <var>ateway</var>]… [<code>-p</code> <var>rotocol</var>]… [<code>-r</code> {<code>src</code>,<code>dst</code>,<code>gate</code>}{,<code>-port</code>}|<code>state</code>] [<var>nf_conntrack</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>All network-enabled hosts track ongoing network connections, but this is especially true of stateful firewalls and gateways (routers) which perform network address translation. Under Linux, this information is accounted by the netfilter framework, tracking connectionless protocols (like <a href="/docs/linux/man/7-udp/">udp</a>(7), <a href="/docs/linux/man/7-icmp/">icmp</a>(7)) in addition to the connection-based ones (like <a href="/docs/linux/man/7-tcp/">tcp</a>(7)).</p>
<p><code>netstat-nat</code> parses <var>nf_conntrack</var> (/proc/net/nf_conntrack by default, or the standard input stream if &quot;<b>-</b>&quot;), filters it so it only has NAT connections (by default, cf. <code>-LR</code>), looks up the canonical names for the hosts and ports (unless <code>-n</code>), and presents it in a table:</p> <pre>Proto NATed Address                  Destination Address            State
icmp  10.179.163.88                  tarta.nabijaczleweli.xyz
icmp  10.200.233.12                  tarta.nabijaczleweli.xyz
tcp   10.32.144.39.host.securi:63770 tarta.nabijaczleweli.xyz:https TIME_WAIT
tcp   10.32.144.39.host.securi:64361 tarta.nabijaczleweli.xyz:http  TIME_WAIT
tcp   10.72.217.111:33864            tarta.nabijaczleweli.xyz:5900  TIME_WAIT
tcp   10.72.217.111:39074            tarta.nabijaczleweli.xyz:5900  TIME_WAIT
tcp   nabijaczleweli.nabijaczl:20985 lb-10-268-216-78-iad.git:https ESTABLISHED
tcp   nabijaczleweli.nabijaczl:21047 waw07s05-in-f4.1e100.net:http  TIME_WAIT
tcp   nabijaczleweli.nabijaczl:20751 waw07s05-in-f14.1e100.ne:https ESTABLISHED
tcp   nabijaczleweli.nabijaczl:17906 101010.pl:https                ESTABLISHED
tcp   192.168.1.136:38216            lt-in-f188.1e100.net:5228      ESTABLISHED
tcp   192.168.1.136:38330            lt-in-f188.1e100.net:5228      ESTABLISHED
tcp   192.168.1.136:39972            lt-in-f188.1e100.net:5228      ESTABLISHED
tcp   192.168.1.136:40092            lt-in-f188.1e100.net:5228      ESTABLISHED
udp   rozbian.nabijaczleweli.x:46115 10.158.103.58:https            ASSURED
udp   rozbian.nabijaczleweli.x:42560 10.69.17.108:https             ASSURED
udp   rozbian.nabijaczleweli.x:44786 10.140.3.34:https              ASSURED
udp   rozbian.nabijaczleweli.x:47079 10.140.3.34:https              UNREPLIED
udp   192.168.1.185:3076             ec2-10-213-30-29.eu-cent:https ASSURED
udp   tarta.nabijaczleweli.xyz:39517 ns-153.awsdns-19.com:domain
udp   tarta.nabijaczleweli.xyz:16829 ns-1007.awsdns-61.net:domain
udp   tarta.nabijaczleweli.xyz:46874 ns-1411.awsdns-48.org:domain</pre><p>herein we can see: two ongoing incoming ICMP queries (no state available); many remote hosts are calling <i>tarta</i> (and it is the one to hang up); local hosts <i>nabijaczleweli</i> and <i>192.168.1.136</i> are generally calling google; that the HTTP/3 revolution is real; and that <i>tarta</i> is querying some DNS servers (they didn't reply yet).</p><p>The state column can be any of</p>
<dl> 
<dt><b>ESTABLISHED</b></dt> 
<dd>a functional ongoing connection</dd> 
<dt><b>ASSURED</b></dt> 
<dd>similar, but for connectionless protocols</dd> 
<dt>(blank)</dt> 
<dd>either no connection state is tracked (like in ICMP), or waiting for remote reply (like in UDP)</dd> 
<dt><b>UNREPLIED</b></dt> 
<dd>remote didn't reply for longer than the expected time-out  </dd> 
<dt><b>TIME_WAIT</b></dt> 
<dd>the local side of the connection was closed, delayed remote packets are being collected before recycling</dd> 
<dt><b>FIN_WAIT</b></dt> 
<dd>the remote side of the connection was closed, waiting for acknowledgement (→FIN, ACK→, waiting for →FIN)</dd> 
<dt><b>SYN_RECV</b></dt> 
<dd>a remote client started opening a connection, but didn't acknowledge the local response (→SYN, SYN,ACK→, waiting for →ACK)</dd> 
<dt><b>SYN_SENT</b></dt> 
<dd>a local client started opening a connection, but remote didn't yet accept it (SYN→, waiting for →SYN,ACK)</dd> 
<dt><b>CLOSE</b></dt> 
<dd><b>TIME_WAIT</b> because connection was closed forcibly (→RST)</dd>
</dl><p>the last 5 only really apply to TCP-like protocols.</p><p>With <code>-L</code> or (R) on <i>tarta</i> the table looks very similar (<code>-nX</code><var>21</var> added as well), but loopback connections also appear:</p> <pre>Proto Source Address        Destination Address   State
tcp   [::1]:49118           [::1]:9928            TIME_WAIT
tcp   [::1]:50624           [::1]:80              ESTABLISHED
tcp   10.221.132.191:35862  192.168.1.250:5900    TIME_WAIT
tcp   127.0.0.1:34030       127.0.0.1:8213        TIME_WAIT
tcp   127.0.0.1:52476       127.0.1.1:3493        ESTABLISHED
tcp   10.176.163.40:51167   192.168.1.250:443     TIME_WAIT
tcp   10.62.134.22:23178    192.168.1.250:80      SYN_RECV
tcp   10.62.134.22:47444    192.168.1.250:80      SYN_RECV
udp   127.0.0.1:42738       127.0.0.1:323
udp   127.0.0.1:44850       127.0.0.1:5353
udp   127.0.0.1:46444       127.0.0.1:53          ASSURED
udp   192.168.1.144:20407   192.168.1.250:53
udp   192.168.1.146:59266   192.168.1.250:53
udp   192.168.1.204:35989   192.168.1.250:53
udp   192.168.1.250:23225   10.46.8.231:53
udp   192.168.1.250:11300   10.11.28.69:53
udp   192.168.1.250:51413   10.116.123.52:6881    ASSURED</pre><p>(Public addresses were anonymised as 10/8 in both tables; both tables heavily abridged.)</p><h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code></dt> 
<dd>Don't try to resolve IP addresses to hostnames nor port numbers to service names (<a href="/docs/linux/man/5-hosts/">hosts</a>(5), <a href="/docs/linux/man/5-services/">services</a>(5)) — just normalise them.</dd> 
<dt><code>-o</code></dt> 
<dd>Don't output the table header line.</dd> 
<dt><code>-x</code></dt> 
<dd>Widen the table: addresses are <b>40</b> instead of <b>30</b> columns wide.</dd> 
<dt><code>-X</code></dt> 
<dd>Widen the table: address columns are the width of a fully-specified <a href="/docs/linux/man/7-ipv6/">ipv6</a>(7) address + port (like <code>[fc00:e355:e73f:b463:a28e:529d:7838:65be]:34012</code>).</dd> 
<dt><code>-X</code><var>width</var></dt> 
<dd>Widen the table: address columns use the given <var>width</var>.  </dd> 
<dt><code>-G</code> (also <code>-N</code>)</dt> 
<dd>Add a <i>Gateway Address</i> column between the source and destination columns — this is the outside-facing address of the node performing NAT.  </dd> 
<dt><code>-S</code></dt> 
<dd>Only show connections this node facilitates <i>from</i> its local network <i>to</i> the outside world (SNAT — source NAT). Overrides <code>-D</code>.</dd> 
<dt><code>-D</code></dt> 
<dd>Only show connections this node facilitates <i>to</i> its local network <i>from</i> the outside world (DNAT — destination NAT). Overrides <code>-S</code>.</dd> 
<dt>By default, the table is filtered as-if <code>-S</code> and <code>-D</code> were used additively instead of subtractively.</dt> <dd style="width: auto;"> </dd> 
<dt><code>-L</code></dt> 
<dd>Only show direct connections made by this node (and any of its configured addresses). This still includes hosts outside the local network. Disables <code>-SDG</code>. Overrides <code>-R</code>.</dd> 
<dt><code>-R</code></dt> 
<dd>Only show non-NAT connections that don't involve this node('s addresses) at all (This is most likely because their destinations are broadcast addresses.) Disables <code>-SDG</code>. Overrides <code>-L</code>.  </dd> 
<dt><code>-s</code> <var>source</var><code>,</code>…</dt> 
<dd>Hide connections that don't originate from <var>source</var>s (parsed as an address or looked up in DNS (<a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)); comma- or whitespace-separated, or specify multiple times).</dd> 
<dt><code>-d</code> <var>destination</var><code>,</code>…</dt> 
<dd>Hide connections that aren't targeting <var>destination</var>s (likewise).</dd> 
<dt><code>-g</code> <var>gateway</var><code>,</code>…</dt> 
<dd>Hide connections that aren't going through <var>gateway</var>s (likewise).</dd> 
<dt><code>-p</code> <var>protocol</var><code>,</code>…</dt> 
<dd>Hide connections that aren't formed by these layer 4 protocols (like UDP, TCP, or ICMP) (case-insensitive; likewise).  </dd> 
<dt><code>-r</code> {<code>src</code>,<code>dst</code>,<code>gate</code>}{,<code>-port</code>}|<code>state</code></dt> 
<dd>Sort the output by the given column (after partitioning by L4 protocol): <dl> 
<dt><code>src</code></dt> 
<dd>source address (this is the default)</dd> 
<dt><code>dst</code></dt> 
<dd>destination address</dd> 
<dt><code>src-port</code></dt> 
<dd>source port</dd> 
<dt><code>dst-port</code></dt> 
<dd>destination port</dd> 
<dt><code>state</code></dt> 
<dd>connection state</dd> 
<dt><code>gate</code></dt> 
<dd>gateway address</dd> 
<dt><code>gate-port</code></dt> 
<dd>gateway port</dd> </dl> ties are then broken in this order. Everything is sorted lexicographically (as a string), before address/port→name lookup (unless disabled by <code>-n</code>).</dd>
</dl> <h2>FILES</h2>
<p>/proc/net/nf_conntrack: Contains the current netfilter connections. This is usually only readable by root.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><code>NETSTAT_NAT_LOCAL_ADDRS</code>: If set, contains a comma- or whitespace-separated list of addresses to be considered local. This supersedes any real sysem state (for use with nf_conntrack backups).</p> <h2>EXIT STATUS</h2>
<p><b>1</b> if <var>nf_conntrack</var> couldn't be opened or a <var>source</var>, <var>destination</var>, or <var>gateway</var> didn't exist.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-conntrack/">conntrack</a>(8) provides a read-write interface to this table.</p>
<p><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3), <a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a>(3), <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3), <a href="/docs/linux/man/5-hosts/">hosts</a>(5), <a href="/docs/linux/man/5-services/">services</a>(5)</p>
