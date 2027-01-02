---
title: "firehol-actions(5)"
name: "firehol-actions"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-actions/"
description: "firehol-actions – actions for rules"
---

<p>firehol-actions – actions for rules</p> <h2>SYNOPSIS</h2>
<p>accept</p><p>accept with hashlimit name upto|above amount/period [burst amount] [mode {srcip|srcport|dstip|dstport},...] [srcmask prefix] [dstmask prefix] [htable-size buckets] [htable-max entries] [htable-expire msec] [htable-gcinterval msec]</p><p>accept with connlimit upto|above limit [mask mask] [saddr|daddr]</p><p>accept with limit requests/period burst [overflow action]</p><p>accept with recent name seconds hits</p><p>accept with knock name</p><p>reject [with message]</p><p>drop | deny</p><p>return</p><p>tarpit</p><h2>DESCRIPTION</h2>
<p>These actions are the actions to be taken on traffic that has been matched by a particular rule.</p>
<p>FireHOL will also pass through any actions that <a href="/docs/linux/man/8-iptables/">iptables</a>(8) accepts, however these definitions provide lowercase versions which accept arguments where appropriate and which could otherwise not be passed through.</p> <p><b>Note</b></p>
<p>The <a href="/docs/linux/man/8-iptables/">iptables</a>(8) LOG action is best used through the optional rule parameter log since the latter can be combined with one of these actions (FireHOL will generate multiple firewall rules to make this happen). For more information see log and loglimit.</p> <p>The following actions are defined:</p> <h3>accept</h3>
<p>accept allows the traffic matching the rules to reach its destination.</p>
<p>For example, to allow SMTP requests and their replies to flow:</p>
<dl> 
 
<dd> <pre>server smtp accept
                
    </pre> </dd>
</dl> <h3>accept with hashlimit <i>name</i> upto|above <i>amount/period</i> [burst <i>amount</i>] [mode <i>{srcip|srcport|dstip|dstport},...</i>] [srcmask <i>prefix</i>] [dstmask <i>prefix</i>] [htable-size <i>buckets</i>] [htable-max <i>entries</i>] [htable-expire <i>msec</i>] [htable-gcinterval <i>msec</i>]</h3>
<p>hashlimit hashlimit uses hash buckets to express a rate limiting match (like the limit match) for a group of connections using a single iptables rule. Grouping can be done per-hostgroup (source and/or destination address) and/or per-port.</p>
<p><i>name</i> The name for the /proc/net/ipt_hashlimit/<i>name</i> entry.</p>
<p>upto <i>amount[/second|/minute|/hour|/day]</i> Match if the rate is below or equal to amount/quantum. It is specified either as a number, with an optional time quantum suffix (the default is 3/hour).</p>
<p>above <i>amount[/second|/minute|/hour|/day]</i> Match if the rate is above amount/quantum.</p>
<p>burst <i>amount</i> Maximum initial number of packets to match: this number gets recharged by one every time the limit specified above is not reached, up to this number; the default is 5. This option should be used with caution - if the entry expires, the burst value is reset too.</p>
<p>mode <i>{srcip|srcport|dstip|dstport},...</i> A comma-separated list of objects to take into consideration. If no mode option is given, <i>srcip,dstport</i> is assumed.</p>
<p>srcmask <i>prefix</i> When –hashlimit-mode srcip is used, all source addresses encountered will be grouped according to the given prefix length and the so-created subnet will be subject to hashlimit. prefix must be between (inclusive) 0 and 32. Note that srcmask <i>0</i> is basically doing the same thing as not specifying srcip for mode, but is technically more expensive.</p>
<p>dstmask <i>prefix</i> Like srcmask, but for destination addresses.</p>
<p>htable-size <i>buckets</i> The number of buckets of the hash table</p>
<p>htable-max <i>entries</i> Maximum entries in the hash.</p>
<p>htable-expire <i>msec</i> After how many milliseconds do hash entries expire.</p>
<p>htable-gcinterval <i>msec</i> How many milliseconds between garbage collection intervals.</p>
<p>Examples:</p>
<p>Allow up to 5 connections per second per client to SMTP server:</p>
<dl> 
 
<dd> <pre>server smtp accept with hashlimit smtplimit upto 5/s
    </pre> </dd>
</dl>
<p>You can monitor it using the file /proc/net/ipt_hashlimit/smtplimit</p> <h3>accept with connlimit upto|above <i>limit</i> [mask <i>mask</i>] [saddr|daddr]</h3>
<p>accept with connlimit matches on the number of connections per IP.</p>
<p><i>saddr</i> matches on source IP. <i>daddr</i> matches on destination IP. <i>mask</i> groups IPs with the <i>mask</i> given <i>upto</i> matches when the number of connections is up to the given <i>limit</i> <i>above</i> matches when the number of connections above to the given <i>limit</i></p>
<p>The number of connections counted are system wide, not service specific. For example for <i>saddr</i>, you cannot connlimit 2 connections for SSH and 4 for SMTP. If you connlimit 2 connections for SSH, then the first 2 connections of a client can be SSH. If a client has already 2 connections to another service, the client will not be able to connect to SSH.</p>
<p>So, connlimit can safely be used:</p>
<dl> 
<dt>•</dt> 
<dd>with <i>daddr</i> to limit the connections a server can accept</dd> 
<dt>•</dt> 
<dd>with <i>saddr</i> to limit the total connections per client to all services.</dd>
</dl> <h3>accept with limit <i>requests/period</i> <i>burst</i> [overflow <i>action</i>]</h3>
<p>accept with limit allows the traffic, with new connections limited to <i>requests/period</i> with a maximum <i>burst</i>. Run iptables -m limit --help for more information.</p>
<p>The default overflow <i>action</i> is to REJECT the excess connections (DROP would produce timeouts on otherwise valid service clients).</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>server smtp accept with limit 10/sec 100
server smtp accept with limit 10/sec 100 overflow drop
    </pre> </dd>
</dl> <h3>accept with recent <i>name</i> <i>seconds</i> <i>hits</i></h3>
<p>accept with recent allows the traffic matching the rules to reach its destination, limited per remote IP to <i>hits</i> per <i>seconds</i>. Run iptables -m recent --help for more information.</p>
<p>The <i>name</i> parameter is used to allow multiple rules to share the same table of recent IPs.</p>
<p>For example, to allow only 2 connections every 60 seconds per remote IP, to the smtp server:</p>
<dl> 
 
<dd> <pre>server smtp accept with recent mail 60 2
              
    </pre> </dd>
</dl> <p><b>Note</b></p>
<p>When a new connection is not allowed, the traffic will continue to be matched by the rest of the firewall. In other words, if the traffic is not allowed due to the limitations set here, it is not dropped, it is just not matched by this rule.</p> <h3>accept with knock <i>name</i></h3>
<p>accept with knock allows easy integration with <a href="http://www.zeroflux.org/projects/knock/">knockd</a>, a server that allows you to control access to services by sending certain packets to “knock” on the door, before the door is opened for service.</p>
<p>The <i>name</i> is used to build a special chain knock_&lt;name&gt; which contains rules to allow established connections to work. If knockd has not allowed new connections any traffic entering this chain will just return back and continue to match against the other rules until the end of the firewall.</p>
<p>For example, to allow HTTPS requests based on a knock write:</p>
<dl> 
 
<dd> <pre>server https accept with knock hidden
                
    </pre> </dd>
</dl>
<p>then configure knockd to enable the HTTPS service with:</p>
<dl> 
 
<dd> <pre>iptables -A knock_hidden -s %IP% -j ACCEPT
                
    </pre> </dd>
</dl>
<p>and disable it with:</p>
<dl> 
 
<dd> <pre>iptables -D knock_hidden -s %IP% -j ACCEPT
                
    </pre> </dd>
</dl>
<p>You can use the same knock <i>name</i> in more than one FireHOL rule to enable/disable all the services based on a single knockd configuration entry.</p> <p><b>Note</b></p>
<p>There is no need to match anything other than the IP in knockd. FireHOL already matches everything else needed for its rules to work.</p> <h3>reject</h3>
<p>reject discards the traffic matching the rules and sends a rejecting message back to the sender.</p> <h3>reject with <i>message</i></h3>
<p>When used with with the specific message to return can be specified. Run iptables -j REJECT --help for a list of the --reject-with values which can be used for <i>message</i>. See REJECT WITH MESSAGES for some examples.</p>
<p>The default (no <i>message</i> specified) is to send tcp-reset when dealing with TCP connections and icmp-port-unreachable for all other protocols.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>UNMATCHED_INPUT_POLICY=&quot;reject with host-prohib&quot;
policy reject with host-unreach
server ident reject with tcp-reset
    </pre> </dd>
</dl> <h3>drop; deny</h3>
<p>drop discards the traffic matching the rules. It does so silently and the sender will need to timeout to conclude it cannot reach the service.</p>
<p>deny is a synonym for drop. For example, either of these would silently discard SMTP traffic:</p>
<dl> 
 
<dd> <pre>server smtp drop
server smtp deny
    </pre> </dd>
</dl> <h3>return</h3>
<p>return will return the flow of processing to the parent of the current command.</p>
<p>Currently, the only time return can be used meaningfully used is as a policy for an interface definition. Unmatched traffic will continue being processed with the possibility of being matched by a later definition. For example:</p>
<dl> 
 
<dd> <pre>policy return
              
    </pre> </dd>
</dl> <h3>tarpit</h3>
<p>tarpit captures and holds incoming TCP connections open.</p>
<p>Connections are accepted and immediately switched to the persist state (0 byte window), in which the remote side stops sending data and asks to continue every 60-240 seconds.</p>
<p>Attempts to close the connection are ignored, forcing the remote side to time out the connection after 12-24 minutes.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>server smtp tarpit
    </pre> </dd>
</dl> <p><b>Note</b></p>
<p>As the kernel conntrack modules are always loaded by FireHOL, some per-connection resources will be consumed. See this <a href="http://bugs.sanewall.org/sanewall/issues/10">bug report</a> for details.</p> <p>The following actions also exist but should not be used under normal circumstances:</p> <h3>mirror</h3>
<p>mirror returns the traffic it receives by switching the source and destination fields. REJECT will be used for traffic generated by the local host.</p> <p><b>Warning</b></p>
<p>The MIRROR target was removed from the Linux kernel due to its security implications.</p>
<p>MIRROR is dangerous; use it with care and only if you understand what you are doing.</p> <h3>redirect; redirect to-port port</h3>
<p>redirect is used internally by FireHOL helper commands.</p>
<p>Only FireHOL developers should need to use this action directly.</p> <h2>REJECT WITH MESSAGES</h2>
<p>The following RFCs contain information relevant to these messages:</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.ietf.org/rfc/rfc1812.txt">RFC 1812</a></dd> 
<dt>•</dt> 
<dd><a href="http://www.ietf.org/rfc/rfc1122.txt">RFC 1122</a></dd> 
<dt>•</dt> 
<dd><a href="http://www.ietf.org/rfc/rfc0792.txt">RFC 792</a></dd>
</dl>
<dl> 
<dt>icmp-net-unreachable; net-unreach</dt> 
<dd>ICMP network unreachable</dd>
</dl> <p>Generated by a router if a forwarding path (route) to the destination network is not available.</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 792.</p> <p><b>Note</b></p>
<p>Use with care. The sender and the routers between you and the sender may conclude that the whole network your host resides in is unreachable, and prevent other traffic from reaching you.</p> <dl> 
<dt>icmp-host-unreachable; host-unreach</dt> 
<dd>ICMP host unreachable</dd>
</dl> <p>Generated by a router if a forwarding path (route) to the destination host on a directly connected network is not available (does not respond to ARP).</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 792.</p> <p><b>Note</b></p>
<p>Use with care. The sender and the routers between you and the sender may conclude that your host is entirely unreachable, and prevent other traffic from reaching you.</p> <dl> 
<dt>icmp-proto-unreachable; proto-unreach</dt> 
<dd>ICMP protocol unreachable</dd>
</dl> <p>Generated if the transport protocol designated in a datagram is not supported in the transport layer of the final destination.</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 792.</p> <dl> 
<dt>icmp-port-unreachable; port-unreach</dt> 
<dd>ICMP port unreachable</dd>
</dl> <p>Generated if the designated transport protocol (e.g. TCP, UDP, etc.) is unable to demultiplex the datagram in the transport layer of the final destination but has no protocol mechanism to inform the sender.</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 792.</p>
<p>Generated by hosts to indicate that the required port is not active.</p> <dl> 
<dt>icmp-net-prohibited; net-prohib</dt> 
<dd>ICMP communication with destination network administratively prohibited</dd>
</dl> <p>This code was intended for use by end-to-end encryption devices used by U.S. military agencies. Routers SHOULD use the newly defined Code 13 (Communication Administratively Prohibited) if they administratively filter packets.</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 1122.</p> <p><b>Note</b></p>
<p>This message may not be widely understood.</p> <dl> 
<dt>icmp-host-prohibited; host-prohib</dt> 
<dd>ICMP communication with destination host administratively prohibited</dd>
</dl> <p>This code was intended for use by end-to-end encryption devices used by U.S. military agencies. Routers SHOULD use the newly defined Code 13 (Communication Administratively Prohibited) if they administratively filter packets.</p>
<p>From RFC 1812, section 5.2.7.1. See RFC 1812 and RFC 1122.</p> <p><b>Note</b></p>
<p>This message may not be widely understood.</p> <dl> 
<dt>tcp-reset</dt> 
<dd>TCP RST</dd>
</dl> <p>The port unreachable message of the TCP stack.</p>
<p>See RFC 1122.</p> <p><b>Note</b></p>
<p>tcp-reset is useful when you want to prevent timeouts on rejected TCP services where the client incorrectly ignores ICMP port unreachable messages.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
