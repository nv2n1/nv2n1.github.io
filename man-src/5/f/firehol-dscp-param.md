---
title: "firehol-dscp-param(5)"
name: "firehol-dscp-param"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-dscp-param/"
description: "firehol-params – optional rule parameters"
---

<p>firehol-params – optional rule parameters</p> <h2>SYNOPSIS</h2>
<p>Common</p><p>{ src | src4 | src6 } [not] host</p><p>{ dst | dst4 | dst6 } [not] host</p><p>srctype [not] type</p><p>dsttype [not] type</p><p>proto [not] protocol</p><p>mac [not] macaddr</p><p>dscp [not] value class classid</p><p>mark [not] id</p><p>connmark [not] id</p><p>custommark [not] name id</p><p>rawmark [not] id</p><p>tos [not] id</p><p>custom “iptables-options...”</p><p>custom-in “iptables-options...”</p><p>custom-out “iptables-options...”</p><p>Router Only</p><p>inface [not] interface</p><p>outface [not] interface</p><p>physin [not] interface</p><p>physout [not] interface</p><p>Interface Only</p><p>uid [not] user</p><p>gid [not] group</p><p>Logging</p><p>connlog “log text”</p><p>log “log text” [level loglevel]</p><p>loglimit “log text” [level loglevel]</p><p>Helpers Only</p><p>sport port</p><p>dport port</p><p>state state</p><p>ipset [not] name flags [no-counters] [bytes-lt|bytes-eq|bytes-gt|bytes-not-eq number] [packets-lt|packets-eq|packets-gt|packets-not-eq number] [options custom-ipset-options]</p><p>limit limit burst</p><p>connlimit upto|above limit [mask mask] [saddr|daddr]</p><p>hashlimit name upto|above amount/period [burst amount] [mode {srcip|srcport|dstip|dstport},...] [srcmask prefix] [dstmask prefix] [htable-size buckets] [htable-max entries] [htable-expire msec] [htable-gcinterval msec]</p><h2>DESCRIPTION</h2>
<p>Optional rule parameters are accepted by many commands to narrow the match they make. Not all parameters are accepted by all commands so you should check the individual commands for exclusions.</p>
<p>All matches are made against the REQUEST. FireHOL automatically sets up the necessary stateful rules to deal with replies in the reverse direction.</p>
<p>All matches should be true for a statement to be executed. However, many matches support multiple values. In this case, at least one of the values must match.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>server smtp accept src 1.1.1.1 dst 2.2.2.2
    </pre> </dd>
</dl>
<p>In the above example all smtp requests coming in from 1.1.1.1 and going out to smtp server 2.2.2.2 will be matched.</p>
<dl> 
 
<dd> <pre>server smtp accept src 1.1.1.1 dst 2.2.2.2,3.3.3.3
    </pre> </dd>
</dl>
<p>In the above example all smtp requests coming in from 1.1.1.1 and going out to either smtp server 2.2.2.2 or 3.3.3.3 will be matched.</p>
<p>Use the keyword not to match any value other than the one(s) specified.</p>
<p>The logging parameters are unusual in that they do not affect the match, they just cause a log message to be emitted. Therefore, the logging parameters don’t support the not option.</p>
<p>FireHOL is designed so that if you specify a parameter that is also used internally by the command then a warning will be issued (and the internal version will be used).</p> <h2>COMMON</h2> <h3>src, dst</h3>
<p>Use src and dst to define the source and destination IP addresses of the request respectively. <i>host</i> defines the IP or IPs to be matched.</p>
<p><i>host</i> can also refer to an ipset, using this syntax: ipset:NAME, where NAME is the name of the ipset. The ipset has to be of type hash:ip for this match to work. The source IP or the destination IP will be used for the match, depending if the ipset is given as src or dst.</p>
<p>IPs and ipsets can be mixed together, like this: src 1.1.1.1,ipset:NAME1,2.2.2.2,ipset:NAME2</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>server4 smtp accept src not 192.0.2.1
server4 smtp accept dst 198.51.100.1
server4 smtp accept src not 192.0.2.1 dst 198.51.100.1
server6 smtp accept src not 2001:DB8:1::/64
server6 smtp accept dst 2001:DB8:2::/64
server6 smtp accept src not 2001:DB8:1::/64 dst 2001:DB8:2::/64
    </pre> </dd>
</dl>
<p>When attempting to create rules for both IPv4 and IPv6 it is generally easier to use the src4, src6, dst4 and dst6 pairs:</p>
<dl> 
 
<dd> <pre>server46 smtp accept src4 192.0.2.1 src6 2001:DB8:1::/64
server46 smtp accept dst4 198.51.100.1 dst6 2001:DB8:2::/64
server46 smtp accept dst4 $d4 dst6 $d6 src4 not $d4 src6 not $s6
    </pre> </dd>
</dl>
<p>To keep the rules sane, if one of the 4/6 pair specifies not, then so must the other. If you do not want to use both IPv4 and IPv6 addresses, you must specify the rule as IPv4 or IPv6 only. It is always possible to write a second IPv4 or IPv6 only rule.</p> <h3>srctype, dsttype</h3>
<p>Use srctype or dsttype to define the source or destination IP address type of the request. <i>type</i> is the address type category as used in the kernel’s network stack. It can be one of:</p>
<dl> 
<dt>UNSPEC</dt> 
<dd>an unspecified address (i.e. 0.0.0.0)</dd> 
<dt>UNICAST</dt> 
<dd>a unicast address</dd> 
<dt>LOCAL</dt> 
<dd>a local address</dd> 
<dt>BROADCAST</dt> 
<dd>a broadcast address</dd> 
<dt>ANYCAST</dt> 
<dd>an anycast address</dd> 
<dt>MULTICAST</dt> 
<dd>a multicast address</dd> 
<dt>BLACKHOLE</dt> 
<dd>a blackhole address</dd> 
<dt>UNREACHABLE</dt> 
<dd>an unreachable address</dd> 
<dt>PROHIBIT</dt> 
<dd>a prohibited address</dd> 
<dt>THROW; NAT; XRESOLVE</dt> 
<dd>undocumented</dd>
</dl>
<p>See <a href="/docs/linux/man/8-iptables/">iptables</a>(8) or run iptables -m addrtype --help for more information. Examples:</p>
<dl> 
 
<dd> <pre>server smtp accept srctype not &quot;UNREACHABLE PROHIBIT&quot;
    
    </pre> </dd>
</dl> <h3>proto</h3>
<p>Use proto to match by protocol. The <i>protocol</i> can be any accepted by <a href="/docs/linux/man/8-iptables/">iptables</a>(8).</p> <h3>mac</h3>
<p>Use mac to match by MAC address. The <i>macaddr</i> matches to the “remote” host. In an interface, “remote” always means the non-local host. In a router, “remote” refers to the source of requests for servers. It refers to the destination of requests for clients. Examples:</p>
<dl> 
 
<dd> <pre> # Only allow pop3 requests to the e6 host
 client pop3 accept mac 00:01:01:00:00:e6
 # Only allow hosts other than e7/e8 to access smtp
 server smtp accept mac not &quot;00:01:01:00:00:e7 00:01:01:00:00:e8&quot;
    </pre> </dd>
</dl> <h3>dscp</h3>
<p>Use dscp to match the DSCP field on packets. For details on DSCP values and classids, see firehol-dscp(5).</p>
<dl> 
 
<dd> <pre> server smtp accept dscp not &quot;0x20 0x30&quot;
 server smtp accept dscp not class &quot;BE EF&quot;
    </pre> </dd>
</dl> <h3>mark</h3>
<p>Use mark to match marks set on packets. For details on mark ids, see firehol-mark(5).</p>
<dl> 
 
<dd> <pre>server smtp accept mark not &quot;20 55&quot;
    
    </pre> </dd>
</dl> <h3>tos</h3>
<p>Use tos to match the TOS field on packets. For details on TOS ids, see firehol-tos(5).</p>
<dl> 
 
<dd> <pre>server smtp accept tos not &quot;Maximize-Throughput 0x10&quot;
    
    </pre> </dd>
</dl> <h3>custom</h3>
<p>Use custom to pass arguments directly to <a href="/docs/linux/man/8-iptables/">iptables</a>(8). All of the parameters must be in a single quoted string. To pass an option to <a href="/docs/linux/man/8-iptables/">iptables</a>(8) that itself contains a space you need to quote strings in the usual <a href="/docs/linux/man/1-bash/">bash</a>(1) manner. For example:</p>
<dl> 
 
<dd> <pre>server smtp accept custom &quot;--some-option some-value&quot;
server smtp accept custom &quot;--some-option 'some-value second-value'&quot;
    </pre> </dd>
</dl> <h2>ROUTER ONLY</h2> <h3>inface, outface</h3>
<p>Use inface and outface to define the <i>interface</i> via which a request is received and forwarded respectively. Use the same format as firehol-interface(5). Examples:</p>
<dl> 
 
<dd> <pre>server smtp accept inface not eth0
server smtp accept inface not &quot;eth0 eth1&quot;
server smtp accept inface eth0 outface eth1
    </pre> </dd>
</dl> <h3>physin, physout</h3>
<p>Use physin and physout to define the physical <i>interface</i> via which a request is received or send in cases where the inface or outface is known to be a virtual interface; e.g. a bridge. Use the same format as firehol-interface(5). Examples:</p>
<dl> 
 
<dd> <pre>server smtp accept physin not eth0
    
    </pre> </dd>
</dl> <h2>INTERFACE ONLY</h2>
<p>These parameters match information related to information gathered from the local host. They apply only to outgoing packets and are silently ignored for incoming requests and requests that will be forwarded.</p> <p><b>Note</b></p>
<p>The Linux kernel infrastructure to match PID/SID and executable names with pid, sid and cmd has been removed so these options can no longer be used.</p> <h3>uid</h3>
<p>Use uid to match the operating system user sending the traffic. The <i>user</i> is a username, uid number or a quoted list of the two.</p>
<p>For example, to limit which users can access POP3 and IMAP by preventing replies for certain users from being sent:</p>
<dl> 
 
<dd> <pre>client &quot;pop3 imap&quot; accept user not &quot;user1 user2 user3&quot;
    
    </pre> </dd>
</dl>
<p>Similarly, this will allow all requests to reach the server but prevent replies unless the web server is running as apache:</p>
<dl> 
 
<dd> <pre>server http accept user apache
    
    </pre> </dd>
</dl> <h3>gid</h3>
<p>Use gid to match the operating system group sending the traffic. The <i>group</i> is a group name, gid number or a quoted list of the two.</p> <h2>LOGGING</h2> <h3>connlog</h3>
<p>Use connlog to log only the first packet of a connection.</p> <h3>log, loglimit</h3>
<p>Use log or loglimit to log matching packets to syslog. Unlike <a href="/docs/linux/man/8-iptables/">iptables</a>(8) logging, this is not an action: FireHOL will produce multiple <a href="/docs/linux/man/8-iptables/">iptables</a>(8) commands to accomplish both the action for the rule and the logging.</p>
<p>Logging is controlled using the FIREHOL_LOG_OPTIONS and FIREHOL_LOG_LEVEL environment variables - see firehol-defaults.conf(5). loglimit additionally honours the FIREHOL_LOG_FREQUENCY and FIREHOL_LOG_BURST variables.</p>
<p>Specifying level (which takes the same values as FIREHOL_LOG_LEVEL) allows you to override the log level for a single rule.</p> <h2>HELPERS ONLY PARAMETERS</h2> <h3>dport, sport</h3>
<p>FireHOL also provides dport, sport and limit which are used internally and rarely needed within configuration files.</p>
<p>dport and sport require an argument <i>port</i> which can be a name, number, range (FROM:TO) or a quoted list of ports.</p>
<p>For dport <i>port</i> specifies the destination port of a request and can be useful when matching traffic to helper commands (such as nat) where there is no implicit port.</p>
<p>For sport <i>port</i> specifies the source port of a request and can be useful when matching traffic to helper commands (such as nat) where there is no implicit port.</p> <h3>limit</h3>
<p>limit requires the arguments <i>frequency</i> and <i>burst</i> and will limit the matching of traffic in both directions.</p> <h3>connlimit</h3>
<p>connlimit matches on the number of connections per IP. It has been added to FireHOL since v3.</p>
<p><i>saddr</i> matches on source IP. <i>daddr</i> matches on destination IP. <i>mask</i> groups IPs with the <i>mask</i> given <i>upto</i> matches when the number of connections is up to the given <i>limit</i> <i>above</i> matches when the number of connections above to the given <i>limit</i></p>
<p>The number of connections counted are system wide, not service specific. For example for <i>saddr</i>, you cannot connlimit 2 connections for SSH and 4 for SMTP. If you connlimit 2 connections for SSH, then the first 2 connections of a client can be SSH. If a client has already 2 connections to another service, the client will not be able to connect to SSH.</p>
<p>So, connlimit can safely be used:</p>
<dl> 
<dt>•</dt> 
<dd>with <i>daddr</i> to limit the connections a server can accept</dd> 
<dt>•</dt> 
<dd>with <i>saddr</i> to limit the total connections per client to all services.</dd>
</dl> <h3>hashlimit</h3>
<p>hashlimit has been added to FireHOL since v3.</p>
<p>hashlimit hashlimit uses hash buckets to express a rate limiting match (like the limit match) for a group of connections using a single iptables rule. Grouping can be done per-hostgroup (source and/or destination address) and/or per-port. It gives you the ability to express “N packets per time quantum per group” or “N bytes per seconds” (see below for some examples).</p>
<p>A hash limit type (upto, above) and <i>name</i> are required.</p>
<p><i>name</i> The name for the /proc/net/ipt_hashlimit/<i>name</i> entry.</p>
<p>upto <i>amount[/second|/minute|/hour|/day]</i> Match if the rate is below or equal to amount/quantum. It is specified either as a number, with an optional time quantum suffix (the default is 3/hour), or as amountb/second (number of bytes per second).</p>
<p>above <i>amount[/second|/minute|/hour|/day]</i> Match if the rate is above amount/quantum.</p>
<p>burst <i>amount</i> Maximum initial number of packets to match: this number gets recharged by one every time the limit specified above is not reached, up to this number; the default is 5. When byte-based rate matching is requested, this option specifies the amount of bytes that can exceed the given rate. This option should be used with caution - if the entry expires, the burst value is reset too.</p>
<p>mode <i>{srcip|srcport|dstip|dstport},...</i> A comma-separated list of objects to take into consideration. If no mode option is given, <i>srcip,dstport</i> is assumed.</p>
<p>srcmask <i>prefix</i> When –hashlimit-mode srcip is used, all source addresses encountered will be grouped according to the given prefix length and the so-created subnet will be subject to hashlimit. prefix must be between (inclusive) 0 and 32. Note that srcmask <i>0</i> is basically doing the same thing as not specifying srcip for mode, but is technically more expensive.</p>
<p>dstmask <i>prefix</i> Like srcmask, but for destination addresses.</p>
<p>htable-size <i>buckets</i> The number of buckets of the hash table</p>
<p>htable-max <i>entries</i> Maximum entries in the hash.</p>
<p>htable-expire <i>msec</i> After how many milliseconds do hash entries expire.</p>
<p>htable-gcinterval <i>msec</i> How many milliseconds between garbage collection intervals.</p>
<p>Examples:</p>
<p>matching on source host: “1000 packets per second for every host in 192.168.0.0/16”</p>
<dl> 
 
<dd> <pre>src 192.168.0.0/16 hashlimit mylimit mode srcip upto 1000/sec
    </pre> </dd>
</dl>
<p>matching on source port: “100 packets per second for every service of 192.168.1.1”</p>
<dl> 
 
<dd> <pre>src 192.168.1.1 hashlimit mylimit mode srcport upto 100/sec
    </pre> </dd>
</dl>
<p>matching on subnet: “10000 packets per minute for every /28 subnet (groups of 8 addresses) in 10.0.0.0/8”</p>
<dl> 
 
<dd> <pre>src 10.0.0.8 hashlimit mylimit mask 28 upto 10000/min
    </pre> </dd>
</dl>
<p>matching bytes per second: “flows exceeding 512kbyte/s”</p>
<dl> 
 
<dd> <pre>hashlimit mylimit mode srcip,dstip,srcport,dstport above 512kb/s
    </pre> </dd>
</dl>
<p>matching bytes per second: “hosts that exceed 512kbyte/s, but permit up to 1Megabytes without matching”</p>
<dl> 
 
<dd> <pre>hashlimit mylimit mode dstip above 512kb/s burst 1mb
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-server(5) - server, route commands</dd> 
<dt>•</dt> 
<dd>firehol-client(5) - client command</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-mark(5) - mark config helper</dd> 
<dt>•</dt> 
<dd>firehol-tos(5) - tos config helper</dd> 
<dt>•</dt> 
<dd>firehol-dscp(5) - dscp config helper</dd> 
<dt>•</dt> 
<dd>firehol-defaults.conf(5) - control variables</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
