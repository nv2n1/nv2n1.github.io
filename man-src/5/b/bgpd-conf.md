---
title: "bgpd.conf(5)"
name: "bgpd-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bgpd-conf/"
description: "bgpd.conf – BGP routing daemon configuration file"
---

<p><code>bgpd.conf</code> – BGP routing daemon configuration file</p> <h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) daemon implements the Border Gateway Protocol version 4 as described in RFC 4271.</p>
<p>The <code>bgpd.conf</code> config file is divided into the following main sections:</p>
<dl> 
<dt>MACROS</dt> 
<dd>Definitions of variables that can be used later, simplifying the configuration file.</dd> 
<dt>GLOBAL CONFIGURATION</dt> 
<dd>Global settings for <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).</dd> 
<dt>SET CONFIGURATION</dt> 
<dd>Various lookup tables are defined in this section.</dd> 
<dt>NETWORK AND FLOWSPEC ANNOUNCEMENTS</dt> 
<dd>Networks which should be announced by <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) are set in this section.</dd> 
<dt>MPLS VPN CONFIGURATION</dt> 
<dd>The definition and properties for BGP MPLS VPNs are set in this section.</dd> 
<dt>NEIGHBORS AND GROUPS</dt> 
<dd><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) establishes sessions with <i>neighbors</i>. The neighbor definition and properties are set in this section, as well as grouping neighbors for the ease of configuration.</dd> 
<dt>FILTER</dt> 
<dd>Filter rules for incoming and outgoing <i>UPDATES</i>.</dd>
</dl>
<p>With the exception of macros, the sections should be grouped and appear in <code>bgpd.conf</code> in the order shown above.</p>
<p>The current line can be extended over multiple lines using a backslash (‘\’). Comments can be put anywhere in the file using a hash mark (‘#’), and extend to the end of the current line. Care should be taken when commenting out multi-line text: the comment is effective until the end of the entire block.</p>
<p>Arguments not beginning with a letter, digit, or underscore must be quoted.</p>
<p>Additional configuration files can be included with the <code>include</code> keyword, for example:</p> <pre>include &quot;/etc/bgpd/bgpd-10.0.0.1.filter&quot;</pre> <h2>MACROS</h2>
<p>A macro is defined with a command of the form <var>name</var>=<var>value</var>. The macro <var>name</var> can contain letters, digits, and underscores and cannot be a reserved word (for example, <code>AS</code>, <code>neighbor</code>, or <code>group</code>). Within unquoted arguments, the string $<var>name</var> is later expanded to <var>value</var>.</p>
<p>For example:</p> <pre>peer1=&quot;1.2.3.4&quot;
neighbor $peer1 {
	remote-as 65001
}</pre> <h2>GLOBAL CONFIGURATION</h2>
<p>These settings affect the operation of the <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) daemon as a whole.</p>

<dl> 
<dt><code>AS</code> <var>as-number</var> [<var>as-number</var>]</dt> 
<dd>Set the local <i>autonomous system</i> number to <var>as-number</var>. A fallback 2-byte AS number may follow a 4-byte AS number for neighbors that do not support 4-byte AS numbers. The standard and default fallback AS number is 23456. <p>The AS numbers are assigned by local RIRs, such as:</p>  <dl> 
<dt>AfriNIC</dt> 
<dd>for Africa</dd> 
<dt>APNIC</dt> 
<dd>for Asia Pacific</dd> 
<dt>ARIN</dt> 
<dd>for North America and parts of the Caribbean</dd> 
<dt>LACNIC</dt> 
<dd>for Latin America and the Caribbean</dd> 
<dt>RIPE NCC</dt> 
<dd>for Europe, the Middle East, and parts of Asia</dd> </dl> <p>The AS numbers 64512 – 65534 are designated for private use. The AS number 23456 is reserved and should not be used. 4-byte AS numbers may be specified in either the ASPLAIN format:</p> <pre>AS 196618</pre> <p>or in the older ASDOT format:</p> <pre>AS 3.10</pre>  </dd> 
<dt><code>connect-retry</code> <var>seconds</var></dt> 
<dd>Set the number of seconds to wait before attempting to re-open a connection. This timer should be sufficiently large in EBGP configurations. The default is 120 seconds.  </dd> 
<dt><code>dump</code> [<code>rib</code> <var>name</var>] (<code>table-v2</code>|<code>table-mp</code>|<code>table</code>) <var>file</var> [<var>interval</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>dump</code> (<code>all</code>|<code>updates</code>) (<code>in</code>|<code>out</code>) <var>file</var> [<var>interval</var>]</dt> 
<dd>Dump the RIB, a.k.a. the <i>routing information base</i>, or dump ongoing BGP activity, in Multi-threaded Routing Toolkit (MRT) format. The <var>file</var> is subject to <a href="/docs/linux/man/3-strftime/">strftime</a>(3)-expansion. <p>The <code>table-v2</code> and <code>table-mp</code> RIB formats store multi-protocol RIBs correctly, but the <code>table</code> format does not. The latter two are provided only to support third-party tools lacking support for the recommended <code>table-v2</code> format. Dump an alternative RIB by specifying <var>name</var>. Specify an <var>interval</var> in seconds for periodic RIB dumps.</p> <p>The following will dump the entire RIB table, at startup and every 5 minutes thereafter, to a new file:</p> <pre>dump table-v2 &quot;/tmp/rib-dump-%H%M&quot; 300</pre> <p>Dumps of ongoing BGP activity include all BGP state transitions, and all BGP messages in the specified direction. Use <code>updates</code> to dump only BGP <i>UPDATE</i> messages, without state transitions. Specify an <var>interval</var> in seconds to restart periodically with a new file:</p> <pre>dump all in &quot;/tmp/all-in-%H%M&quot; 300</pre>  </dd> 
<dt><code>fib-priority</code> <var>prio</var></dt> 
<dd>Set the routing priority to <var>prio</var>. The default is 48.  </dd> 
<dt><code>fib-update</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>no</code>, do not update the Forwarding Information Base, a.k.a. the kernel routing table. The default is <code>yes</code>.  </dd> 
<dt><code>holdtime</code> <var>seconds</var></dt> 
<dd>Set the announced holdtime in seconds. This is exchanged with a neighbor upon connection establishment, in the <i>OPEN</i> message, and the shortest holdtime governs the session. <p>The neighbor session is dropped if the session holdtime passes without receipt of a <i>KEEPALIVE</i> or an <i>UPDATE</i> message from the neighbor. The default is 90 seconds.</p>  </dd> 
<dt><code>holdtime min</code> <var>seconds</var></dt> 
<dd>The minimum acceptable holdtime in seconds. This value must be at least 3.  </dd> 
<dt><code>listen on</code> <var>address</var> [<code>port</code> <var>port</var>]</dt> 
<dd>Specify the local IP address and optional port for <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) to listen on. The default is to listen on all local addresses on the current default routing domain.  </dd> 
<dt><code>log updates</code></dt> 
<dd>Log sent and received BGP update messages.  </dd> 
<dt><code>nexthop</code> <code>qualify</code> <code>via</code> (<code>bgp</code>|<code>default</code>)</dt> 
<dd>If set to <code>bgp</code>, <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) may verify nexthops using BGP routes. If set to <code>default</code>, <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) may verify nexthops using the default route. By default <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) uses only static routes or routes added by other routing daemons, such as <a href="/docs/linux/man/8-ospfd/">ospfd</a>(8).  </dd> 
<dt><code>rde</code> <code>evaluate</code> (<code>default</code>|<code>all</code>)</dt> 
<dd>If set to <var>all</var>, keep evaluating alternative paths in case the selected path is filtered out. By default if a path is filtered by the output filters then no alternative path is sent to this peer.  </dd> 
<dt><code>rde</code> <code>med</code> <code>compare</code> (<code>always</code>|<code>strict</code>)</dt> 
<dd>If set to <code>always</code>, the <i>MULTI_EXIT_DISC</i> attributes will always be compared. The default is <code>strict</code>, where the metric is only compared between peers belonging to the same AS.  </dd> 
<dt><code>rde</code> <code>rib</code> <var>name</var> [<code>no evaluate</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>rde</code> <code>rib</code> <var>name</var> [<code>rtable</code> <var>number</var>]</dt> 
<dd>Create an additional RIB named <var>name</var>. The degree to which its routes may be utilized is configurable. They may be excluded from the decision process that selects usable routes with the <code>no evaluate</code> flag, and this precludes their export to any kernel routing table. By default its routes will be evaluated, but not exported to the kernel. They may be both evaluated and exported if associated with a given <code>rtable</code> <var>number</var>, which must belong to the routing domain that <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) was started in. This table will not be consulted during nexthop verification unless it is the one that <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) was started in. It is unnecessary to create <code>Adj-RIB-In</code> and <code>Loc-RIB</code>, which are created automatically and used by default.  </dd> 
<dt><code>rde rib Loc-RIB include filtered</code></dt> 
<dd>Include filtered prefixes in the <code>Loc-RIB</code>. Filtered prefixes are not eligible by the decision process but can be displayed by bgpctl(8).  </dd> 
<dt><code>rde</code> <code>route-age</code> (<code>ignore</code>|<code>evaluate</code>)</dt> 
<dd>If set to <code>evaluate</code>, the route decision process will also consider the age of the route in addition to its path attributes, giving preference to the older, typically more stable, route. This renders the decision process nondeterministic. The default is <code>ignore</code>.  </dd> 
<dt><code>reject</code> <code>as-set</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, <i>AS paths</i> attributes containing <i>AS_SET</i> path segments will be rejected and all prefixes will be treated as withdraws. The default is <code>yes</code>.  </dd> 
<dt><code>router-id</code> <var>dotted-quad</var></dt> 
<dd>Set the BGP router ID, which must be non-zero and should be unique within the AS. By default, the router ID is the highest IPv4 address assigned to the local machine. <pre>router-id 10.0.0.1</pre>  </dd> 
<dt><code>rtable</code> <var>number</var></dt> 
<dd>Work with the given kernel routing table instead of the default table, which is the one <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) was started in. For nexthop verification, <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) will always consult the default table. This is the same as using the following syntax: <pre>rde rib Loc-RIB rtable number</pre>  </dd> 
<dt><code>socket</code> &quot;<var>path</var>&quot; [<code>restricted</code>]</dt> 
<dd>Create a control socket at <var>path</var>. If <code>restricted</code> is specified, a restricted control socket will be created. By default /run/openbgpd/bgpd.sock.&lt;rdomain&gt; is used where <var>&lt;rdomain&gt;</var> is the routing domain in which <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) has been started. By default, no restricted socket is created.  </dd> 
<dt><code>staletime</code> <var>seconds</var></dt> 
<dd>Set the upper bound in seconds stale routes are kept during graceful restart. The default is 180 seconds.  </dd> 
<dt><code>transparent-as</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, attribute transparency is enabled. <i>AS paths</i> to EBGP neighbors are not prepended with the local AS. Additionally, the MULTI_EXIT_DISC attribute is passed transparently and automatic filtering based on the well-known communities <code>NO_EXPORT</code>, <code>NO_ADVERTISE</code>, and <code>NO_EXPORT_SUBCONFED</code> is disabled. The default is <code>no</code>.</dd>
</dl> <h2>SET CONFIGURATION</h2>
<p><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) supports the efficient lookup of data within named <i>sets</i>. An <code>as-set</code>, a <code>prefix-set</code>, and an <code>origin-set</code> store AS numbers, prefixes, and prefixes/source-as pairs, respectively. Such sets may be referenced by filter rules; see the FILTER section for details. It is more efficient to evaluate a set than a long series of rules for filtering each of its members.</p>
<p>One single <code>roa-set</code> may be defined, against which <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) will validate the origin of each prefix. The <code>roa-set</code> and the <code>aspa-set</code> are merged with the corresponding tables received via <code>rtr</code> sessions.</p>
<p>A set definition can span multiple lines, and an optional comma is allowed between elements. The same set can be defined more than once, in this case the definitions are merged into one common set.</p>

<dl> 
<dt><code>as-set</code> <var>name</var> <code>{</code> <var>as-number ...</var> <code>}</code></dt> 
<dd>An <code>as-set</code> stores AS numbers, and can be used with the AS specific parameter in FILTER rules.  </dd> 
<dt><code>aspa-set</code> <code>{</code> <code>customer-as</code> <var>as-number</var> [<code>expires</code> <var>seconds</var>] <code>provider-as</code> <code>{</code> <var>as-number</var> <code>...</code> <code>} ...</code> <code>}</code></dt> 
<dd>The <code>aspa-set</code> holds a collection of <i>Validated ASPA Payloads</i> (VAPs). Each as AS_PATH received from an eBGP peer is checked against the <code>aspa-set</code>, and the ASPA Validation State (AVS) is set. <code>expires</code> can be set to the seconds since Epoch until when this VAP is valid. <pre>aspa-set {
	customer-as 64511 provider-as { 64496 65496 }
	customer-as 64496 provider-as { 65496 64544 }
}</pre>  </dd> 
<dt><code>origin-set</code> <var>name</var> <code>{</code> <var>address</var><code>/</code><var>len</var> [<code>maxlen</code> <var>mlen</var>] <code>source-as</code> <var>asn ...</var> <code>}</code></dt> 
<dd>An <code>origin-set</code> stores prefix/source-as pairs, and can be used to filter on the combination by using the <code>origin-set</code> parameter in FILTER rules. <pre>origin-set private { 10.0.0.0/8 maxlen 24 source-as 64511
                     203.0.113.0/24 source-as 64496 }</pre>  </dd> 
<dt><code>prefix-set</code> <var>name</var> <code>{</code> <var>address</var><code>/</code><var>len ...</var> <code>}</code></dt> 
<dd>A <code>prefix-set</code> stores network prefixes and can be used in place of the <code>prefix</code> parameter in FILTER rules, and in <code>network</code> statements. A prefix can be followed by the prefixlen operators listed for the <code>prefix</code> parameter in the PARAMETERS section. <p>The first example below creates a set of prefixes called “private”, to hold a number of RFC 1918 private network blocks. The second example shows the use of prefixlen operators.</p> <pre>prefix-set private { 10.0.0.0/8, 172.16.0.0/12,
                     192.168.0.0/16, fc00::/7 }
prefix-set as64496set { 192.0.2.0/24 prefixlen &gt;= 26,
                        2001:db8::/32 or-longer }</pre>  </dd> 
<dt><code>roa-set</code> <code>{</code> <var>address</var><code>/</code><var>len</var> [<code>maxlen</code> <var>mlen</var>] <code>source-as</code> <var>asn</var> [<code>expires</code> <var>seconds</var>] ... <code>}</code></dt> 
<dd>The <code>roa-set</code> holds a collection of <i>Validated ROA Payloads</i> (VRPs). Each received prefix is checked against the <code>roa-set</code>, and the Origin Validation State (OVS) is set. <code>expires</code> can be set to the seconds since Epoch until when this VRP is valid. <pre>roa-set { 192.0.2.0/23 maxlen 24 source-as 64511
          203.0.113.0/24 source-as 64496 }</pre>  </dd> 
<dt><code>rtr</code> <var>address</var> <code>{</code> <var>...</var> <code>}</code></dt> 
<dd>The <code>rtr</code> block specifies a <i>RPKI to Router</i> (RTR) session. <i>RTR</i> sessions provide another means to load <i>VRP</i> sets into <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8). Changes propagated via the RTR protocol do not need a config reload and are immediately applied. The union of all <i>VRP</i> sets received via <code>rtr</code> sessions and the entries in the <code>roa-set</code> is used to validate the origin of routes. The rtr session properties are as follows:  <dl> 
<dt><code>descr</code> <var>description</var></dt> 
<dd>Add a description. The description is used in logging and status reports, but has no further meaning for <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).  </dd> 
<dt><code>local-address</code> <var>address</var></dt> 
<dd>Bind to the specific IP address before opening the TCP connection to the <i>rtr</i> server.  </dd> 
<dt><code>min-version</code> <var>number</var></dt> 
<dd>Require a minimal RTR version of <var>number</var>. To ensure that ASPA records are synchronised over RTR a minimal version of 2 is required.  </dd> 
<dt><code>port</code> <var>number</var></dt> 
<dd>Specify the TCP destination port for the <i>rtr</i> session. If not specified, the default <code>port</code> is <i>323</i>.</dd> </dl> </dd>
</dl> <h2>NETWORK AND FLOWSPEC ANNOUNCEMENTS</h2>
<p><code>network</code> statements specify the networks that <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) will announce as its own. An announcement must also be permitted by the FILTER rules. By default <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) announces no networks.</p>

<dl> 
<dt><code>network</code> <var>address</var><code>/</code><var>prefix</var> [<code>set ...</code>]</dt> 
<dd>Announce the specified prefix as belonging to our AS.  </dd> 
<dt><code>network</code> (<code>inet</code>|<code>inet6</code>) <code>connected</code> [<code>set ...</code>]</dt> 
<dd>Announce routes to directly attached networks.  </dd> 
<dt><code>network prefix-set</code> <var>name</var> [<code>set ...</code>]</dt> 
<dd>Announce all networks in the prefix-set <var>name</var>.  </dd> 
<dt><code>network</code> (<code>inet</code>|<code>inet6</code>) <code>priority</code> <var>number</var> [<code>set ...</code>]</dt> 
<dd>Announce routes having the specified <var>priority</var>.  </dd> 
<dt><code>network</code> (<code>inet</code>|<code>inet6</code>) <code>rtlabel</code> <var>label</var> [<code>set ...</code>]</dt> 
<dd>Announce routes having the specified <var>label</var>.  </dd> 
<dt><code>network</code> (<code>inet</code>|<code>inet6</code>) <code>static</code> [<code>set ...</code>]</dt> 
<dd>Announce all static routes.</dd>
</dl>
<p>Each <code>network</code> statement may set default <i>AS path attributes</i>:</p> <pre>network 192.168.7.0/24 set localpref 220</pre> <p>See also the ATTRIBUTE SET section.</p>
<p><code>flowspec</code> statements specify the flowspec rules that <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) will announce as its own. By default <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) announces no flowspec rules.</p>

<dl> 
<dt><code>flowspec</code> (<code>inet</code>|<code>inet6</code>) <var>rule</var> [<code>set ...</code>]</dt> 
<dd>Announce an IPv4 or IPv6 specific flowspec <var>rule</var> including the <i>AS path attributes</i> specified by <var>set</var>.</dd>
</dl>
<p>The following rule parameters can be set. Most number arguments in the below rules can be specified as a list of ranges enclosed in curly brackets using these operators:</p> <pre>=       (equal, default)
!=      (unequal)
&lt;       (less than)
&lt;=      (less than or equal)
&gt;       (greater than)
&gt;=      (greater than or equal)
-       (range including boundaries)
&gt;&lt;      (except range)</pre> <p>‘&gt;&lt;’, and ‘-’ are binary operators (they take two arguments).</p>

<dl> 
<dt><code>from</code> <var>source</var> [<code>port</code> <var>list</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>to</code> <var>dest</var> [<code>port</code> <var>list</var>]</dt> 
<dd>This rule applies only to packets with the specified source or destination addresses and ports. Addresses can be specified in CIDR notation (matching netblocks) or using <code>any</code> to match any address. In most cases a <code>to</code> address must be specified and be part of the announced networks. <p>Ports can be specified either by number or by name. For example, port 80 can be specified as <code>www</code>. For a list of all port name to number mappings see the file /etc/services.</p> </dd> 
<dt><code>flags</code> <var>a</var>/<var>b</var></dt> 
<dd>This rule only applies to TCP packets that have the flags <var>a</var> set out of set <var>b</var>. Flags not specified in <var>b</var> are ignored. The flags are: (F)IN, (S)YN, (R)ST, (P)USH, (A)CK, (U)RG, (E)CE, and C(W)R.</dd> 
<dt><code>fragment</code> <var>a</var>/<var>b</var></dt> 
<dd>This rule only applies to fragmented packets which match the specified flags. The flags are: (D)on't fragment, (I)s fragment, (F)irst fragment, and (L)ast fragment.</dd> 
<dt><code>icmp-type</code> <var>type</var> [<code>code</code> <var>code</var>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>icmp6-type</code> <var>type</var> [<code>code</code> <var>code</var>]</dt> 
<dd>This rule only applies to ICMP or ICMP6 packets with the specified type and code. Text names for ICMP types and codes are listed in icmp(4) and icmp6(4).</dd> 
<dt><code>length</code> <var>pktlen</var></dt> 
<dd>This rule applies only to packets matching the specified <var>pktlen</var>.</dd> 
<dt><code>proto</code> <var>protocol</var></dt> 
<dd>This rule applies only to packets of this protocol. Common protocols are ICMP, ICMP6, TCP, and UDP. For a list of all the protocol name to number mappings see the file /etc/protocols.</dd> 
<dt><code>tos</code> <var>string</var>|<var>number</var></dt> 
<dd>This rule applies to packets with the specified TOS bits set. <var>string</var> may be one of <code>critical</code>, <code>inetcontrol</code>, <code>lowdelay</code>, <code>netcontrol</code>, <code>throughput</code>, <code>reliability</code>, or one of the DiffServ Code Points: <code>ef</code>, <code>af11</code> ... <code>af43</code>, <code>cs0</code> ... <code>cs7</code>; <var>number</var> may be either a hex or decimal number.</dd>
</dl>
<p>The action taken when a flowspec rules matches depends on extended communities. For example to block all traffic either <code>ext-community</code> <code>flow-rate</code> <var>as-number</var>:0 or <code>ext-community</code> <code>flow-pps</code> <var>as-number</var>:0 need to be set.</p> <h2>MPLS VPN CONFIGURATION</h2>
<p>A <code>vpn</code> section configures a router to participate in an MPLS Virtual Private Network. It specifies an mpe(4) interface to use, a description, and various properties of the VPN:</p> <pre>vpn &quot;description&quot; on mpe1 {
	rd 65002:1
	import-target rt 65002:42
	export-target rt 65002:42
	network 192.168.1/24
}</pre> <p><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) will not exchange VPN routes with a neighbor by default, see the NEIGHBORS AND GROUPS section. The description is used when logging but has no further meaning to <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).</p>
<p>The mpe(4) interface will be used as the outgoing interface for routes to the VPN, and local networks will be announced with the MPLS label specified on the interface. The interface can provide VPN connectivity for another rdomain by being configured in that rdomain. The required rdomain must be configured on the interface before <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) uses it. Multiple VPNs may be connected to a single rdomain, including the rdomain that <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) is running in.</p>
<p>An example hostname.if(5) configuration for an mpe(4) interface providing connectivity to rdomain 1:</p> <pre>rdomain 1
mplslabel 2000
inet 192.198.0.1 255.255.255.255
up</pre> <p>The VPN properties are as follows:</p>

<dl> 
<dt><code>export-target</code> <var>subtype as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>export-target</code> <var>subtype IP</var>:<var>local</var></dt> 
<dd>Classify announced networks by tagging them with an <i>extended community</i> of the given arguments. The community <var>subtype</var> should be a <i>route target</i>, <code>rt</code>, to ensure interoperability. The arguments are further detailed in the ATTRIBUTE SET section. More than one <code>export-target</code> can be specified.  </dd> 
<dt><code>fib-update</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>no</code>, do not update the Forwarding Information Base, a.k.a. the kernel routing table. The default is <code>yes</code>.  </dd> 
<dt><code>import-target</code> <var>subtype as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>import-target</code> <var>subtype IP</var>:<var>local</var></dt> 
<dd>The rdomain imports only those prefixes tagged with an <i>extended community</i> matching an <code>import-target</code>. The community <var>subtype</var> should be a <i>route target</i>, <code>rt</code>, to ensure interoperability. The arguments are further detailed in the ATTRIBUTE SET section. More than one <code>import-target</code> can be specified.  </dd> 
<dt><code>network</code> <var>argument ...</var></dt> 
<dd>Announce the given networks within this VPN; see the NETWORK ANNOUNCEMENTS section.  </dd> 
<dt><code>rd</code> <var>as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>rd</code> <var>IP</var>:<var>local</var></dt> 
<dd>The Route Distinguisher <code>rd</code> supplies BGP with namespaces to disambiguate VPN prefixes, as these needn't be globally unique. Unlike route targets, the <code>rd</code> neither identifies the origin of the prefix nor controls into which VPNs the prefix is distributed. The <var>as-number</var> or <var>IP</var> of a <code>rd</code> should be set to a number or IP that was assigned by an appropriate authority, whereas <var>local</var> can be chosen by the local operator.</dd>
</dl> <h2>NEIGHBORS AND GROUPS</h2>
<p><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) establishes TCP connections to other BGP speakers called <i>neighbors</i>. A neighbor and its properties are specified by a <code>neighbor</code> section:</p> <pre>neighbor 10.0.0.2 {
	remote-as 65002
	descr &quot;a neighbor&quot;
}</pre> <p>Neighbors placed within a <code>group</code> section inherit the properties common to that group:</p> <pre>group &quot;peering AS65002&quot; {
	remote-as 65002
	neighbor 10.0.0.2 {
		descr &quot;AS65002-p1&quot;
	}
	neighbor 10.0.0.3 {
		descr &quot;AS65002-p2&quot;
	}
}</pre> <p>An entire network of neighbors may be accommodated by specifying an address/netmask pair:</p> <pre>neighbor 10.0.0.0/8</pre> <p>This is a <i>template</i> that recognises as a neighbor any connection from within the given network. Such neighbors inherit their template's properties, except for their IP address. A template may omit <code>remote-as</code>; <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) then accepts any AS presented by the neighbor in the <i>OPEN</i> message.</p>
<p>The neighbor properties are as follows:</p>

<dl> 
<dt><code>announce</code> (<code>IPv4</code>|<code>IPv6</code>) (<code>none</code>|<code>unicast</code>|<code>vpn</code>|<code>flowspec</code>) [<code>enforce</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>announce</code> <code>EVPN</code> [<code>enforce</code>]</dt> 
<dd>For the given address family, control which <i>subsequent address families</i> are announced during the capabilities negotiation. Only routes for that address family and subsequent address families will be announced and processed. <code>EVPN</code> does not require a subsequent address family. <p>At the moment, only <code>none</code>, which disables the announcement of that address family, <code>unicast</code>, <code>vpn</code>, which allows the distribution of BGP MPLS VPNs, and <code>flowspec</code>, which allows the distribution of Flow Specification Rules, are supported.</p> <p>The default is <code>unicast</code> for the same address family of the session.</p>  </dd> 
<dt><code>announce add-path recv</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>yes</code>, the receive add-path capability is announced, which allows reception of multiple paths per prefix. The default is <code>no</code>.  </dd> 
<dt><code>announce add-path send</code> (<code>no</code>|<code>all</code>) [<code>enforce</code>]</dt> <dd style="width: auto;"> </dd> 
<dt><code>announce add-path send</code> (<code>best</code>|<code>ecmp</code>|<code>as-wide-best</code>) [<code>plus</code> <var>num</var>] [<code>max</code> <var>num</var>] [<code>enforce</code>]</dt> 
<dd>If set to <code>all</code>, <code>best</code>, <code>ecmp</code>, or <code>as-wide-best</code>, the send add-path capability is announced, which allows sending multiple paths per prefix. The paths sent depend on which mode is selected:  <dl> 
<dt><code>no</code></dt> 
<dd>do not advertise add-path send capability</dd> 
<dt><code>all</code></dt> 
<dd>send all valid paths</dd> 
<dt><code>best</code></dt> 
<dd>send the best path</dd> 
<dt><code>ecmp</code></dt> 
<dd>send paths with equal nexthop cost</dd> 
<dt><code>as-wide-best</code></dt> 
<dd>send paths where the first 8 checks of the decision process match</dd> </dl> <p><code>plus</code> allows the inclusion of additional backup paths and works for <code>best</code>, <code>ecmp</code>, and <code>as-wide-best</code>. <code>max</code> can be used to limit the total amount of paths sent for <code>ecmp</code> and <code>as-wide-best</code>. Right now <code>ecmp</code> and <code>as-wide-best</code> are equivalent. The default is <code>no</code>. If <code>add-path</code> <code>send</code> is active then the setting of <code>rde</code> <code>evaluate</code> is ignored.</p>  </dd> 
<dt><code>announce as-4byte</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>no</code>, the 4-byte AS capability is not announced and so native 4-byte AS support is disabled. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>enforce</code>.  </dd> 
<dt><code>announce enhanced refresh</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>yes</code>, the enhanced route refresh capability is announced. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>no</code>.  </dd> 
<dt><code>announce extended message</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>yes</code>, the extended message capability is announced. If negotiated, the default maximum message size is increased from 4096 to 65535 bytes. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>no</code>.  </dd> 
<dt><code>announce extended nexthop</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>yes</code>, the extended nexthop encoding capability is announced. If negotiated, <code>IPv4 unicast</code> and <code>vpn</code> sessions can send paths with a IPv6 nexthop. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>no</code>. Currently enabling this capability requires setting <code>fib-update no</code>.  </dd> 
<dt><code>announce graceful notification</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, the graceful notification extension to graceful restart is announced. The default is <code>no</code>. <code>announce refresh</code> must be enabled to enable graceful notifications.  </dd> 
<dt><code>announce policy</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>yes</code>, add the open policy role capability. If the role of the neighbor does not correspond to the expected role then the session will be closed. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>no</code>.  </dd> 
<dt><code>announce refresh</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>no</code>, the route refresh capability is not announced. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>yes</code>.  </dd> 
<dt><code>announce restart</code> (<code>yes</code>|<code>no</code>|<code>enforce</code>)</dt> 
<dd>If set to <code>no</code>, the graceful restart capability is not announced. Currently only the End-of-RIB marker is supported and announced by the <code>restart</code> capability. If <code>enforce</code> is set, the session will only be established if the neighbor also announces the capability. The default is <code>yes</code>.  </dd> 
<dt><code>as-override</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, all occurrences of the neighbor AS in the <i>AS path</i> will be replaced with the local AS before running the filters. The Adj-RIB-In still holds the unmodified AS path. The default value is <code>no</code>.  </dd> 
<dt><code>demote</code> <var>group</var></dt> 
<dd>Increase the carp(4) demotion counter on the given interface group, usually <var>carp</var>, when the session is not in state <i>ESTABLISHED</i>. The demotion counter will be increased as soon as <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) starts and decreased 60 seconds after the session went to state <i>ESTABLISHED</i>. For neighbors added at runtime, the demotion counter is only increased after the session has been <i>ESTABLISHED</i> at least once before dropping. <p>For more information on interface groups, see the <code>group</code> keyword in <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>  </dd> 
<dt><code>depend on</code> <var>interface</var></dt> 
<dd>The neighbor session will be kept in state <i>IDLE</i> as long as <var>interface</var> reports no link. For carp(4) interfaces, no link means that the interface is currently <i>backup</i>. This is primarily intended to be used with carp(4) to reduce failover times. <p>The state of the network interfaces on the system can be viewed using the <code>show interfaces</code> command to bgpctl(8).</p>  </dd> 
<dt><code>descr</code> <var>description</var></dt> 
<dd>Add a description. The description is used when logging neighbor events, in status reports, for specifying neighbors, etc., but has no further meaning to <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).  </dd> 
<dt><code>down</code> [<var>reason</var>]</dt> 
<dd>Do not start the session when <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) comes up but stay in <i>IDLE</i>. If the session is cleared at runtime, after a <code>down</code> <var>reason</var> was configured at runtime, the <var>reason</var> is sent as Administrative Shutdown Communication. The <var>reason</var> cannot exceed 255 octets.  </dd> 
<dt><code>dump</code> (<code>all</code>|<code>updates</code>) (<code>in</code>|<code>out</code>) <var>file</var> [<var>interval</var>]</dt> 
<dd>Dump ongoing BGP activity for a particular neighbor. See also the <code>dump</code> setting in GLOBAL CONFIGURATION.  </dd> 
<dt><code>enforce local-as</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>no</code>, <i>AS paths</i> will not be checked for AS loop detection. This feature is similar to allowas-in in some other BGP implementations. Since there is no AS path loop check, this feature is dangerous, and requires you to add filters to prevent receiving your own prefixes. The default value is <code>yes</code>.  </dd> 
<dt><code>enforce neighbor-as</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, <i>AS paths</i> whose <i>leftmost AS</i> is not equal to the <i>remote AS</i> of the neighbor are rejected and a <i>NOTIFICATION</i> is sent back. The default value for IBGP peers is <code>no</code> otherwise the default is <code>yes</code>.  </dd> 
<dt><code>export</code> (<code>none</code>|<code>default-route</code>)</dt> 
<dd>If set to <code>none</code>, no <i>UPDATE</i> messages will be sent to the neighbor. If set to <code>default-route</code>, only the default route will be announced to the neighbor.  </dd> 
<dt><code>holdtime</code> <var>seconds</var></dt> 
<dd>Set the holdtime in seconds. Inherited from the global configuration if not given.  </dd> 
<dt><code>holdtime min</code> <var>seconds</var></dt> 
<dd>Set the minimal acceptable holdtime. Inherited from the global configuration if not given.  </dd> 
<dt><code>ipsec</code> (<code>ah</code>|<code>esp</code>) (<code>in</code>|<code>out</code>) <code>spi</code> <var>spi-number authspec</var> [<var>encspec</var>]</dt> 
<dd>Enable IPsec with static keying. There must be at least two <code>ipsec</code> statements per peer with manual keying, one per direction. <var>authspec</var> specifies the authentication algorithm and key. It can be <pre>sha1 &lt;key&gt;
md5 &lt;key&gt;</pre> <p><var>encspec</var> specifies the encryption algorithm and key. <code>ah</code> does not support encryption. With <code>esp</code>, encryption is optional. <var>encspec</var> can be</p> <pre>3des &lt;key&gt;
3des-cbc &lt;key&gt;
aes &lt;key&gt;
aes-128-cbc &lt;key&gt;</pre> <p>Keys must be given in hexadecimal format. After changing settings, a session needs to be reset to use the new keys. The <code>ipsec</code> flows only work with session using the default port 179.</p>  </dd> 
<dt><code>ipsec</code> (<code>ah</code>|<code>esp</code>) <code>ike</code></dt> 
<dd>Enable IPsec with dynamic keying. In this mode, <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) sets up the flows, and a key management daemon such as isakmpd(8) is responsible for managing the session keys. With isakmpd(8), it is sufficient to copy the peer's public key, found in /etc/isakmpd/local.pub, to the local machine. It must be stored in a file named after the peer's IP address and must be stored in /etc/isakmpd/pubkeys/ipv4/. The local public key must be copied to the peer in the same way. As <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) manages the flows on its own, it is sufficient to restrict isakmpd(8) to only take care of keying by specifying the flags <code>-Ka</code>. This can be done in rc.conf.local(8). After starting the isakmpd(8) and <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) daemons on both sides, the session should be established. After changing settings, a session needs to be reset to use the new keys. The <code>ipsec</code> flows only work with session using the default port 179.  </dd> 
<dt><code>local-address</code> <var>address</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>no local-address</code></dt> 
<dd>When <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) initiates the TCP connection to the neighbor system, it normally does not bind to a specific IP address. If a <code>local-address</code> is given, <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) binds to this address first. <code>no local-address</code> reverts back to the default.  </dd> 
<dt><code>local-as</code> <var>as-number</var> [<var>as-number</var>]</dt> 
<dd>Set the AS number sent to the remote system. Used as described above under GLOBAL CONFIGURATION option <code>AS</code>. <p>Since there is no AS path loop check, this option is dangerous, and requires you to add filters to prevent receiving your ASNs. Intended to be used temporarily, for migrations to another AS.</p>  </dd> 
<dt><code>log no</code></dt> 
<dd>Disable neighbor specific logging.  </dd> 
<dt><code>log updates</code></dt> 
<dd>Log received and sent updates for this neighbor.  </dd> 
<dt><code>max-prefix</code> <var>number</var> [<code>restart</code> <var>number</var>]</dt> 
<dd>Terminate the session when the maximum <var>number</var> of prefixes received is exceeded (no such limit is imposed by default). If <code>restart</code> is specified, the session will be restarted after <var>number</var> minutes.  </dd> 
<dt><code>max-prefix</code> <var>number</var> <code>out</code> [<code>restart</code> <var>number</var>]</dt> 
<dd>Terminate the session when the maximum <var>number</var> of prefixes sent is exceeded (no such limit is imposed by default). If <code>restart</code> is specified, the session will be restarted after <var>number</var> minutes.  </dd> 
<dt><code>multihop</code> <var>hops</var></dt> 
<dd>Neighbors not in the same AS as the local <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) normally have to be directly connected to the local machine. If this is not the case, the <code>multihop</code> statement defines the maximum hops the neighbor may be away.  </dd> 
<dt><code>passive</code></dt> 
<dd>Do not attempt to actively open a TCP connection to the neighbor system.  </dd> 
<dt><code>port</code> <var>port</var></dt> 
<dd>Connect to the peer using <var>port</var> instead of the default BGP port 179.  </dd> 
<dt><code>reject</code> <code>as-set</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, <i>AS paths</i> attributes containing <i>AS_SET</i> path segments will be rejected and all prefixes will be treated as withdraws. The default is inherited from the global <code>reject</code> <code>as-set</code> setting.  </dd> 
<dt><code>remote-as</code> <var>as-number</var></dt> 
<dd>Set the AS number of the remote system.  </dd> 
<dt><code>rde</code> <code>evaluate</code> (<code>default</code>|<code>all</code>)</dt> 
<dd>If set to <var>all</var>, keep evaluating alternative paths in case the selected path is filtered out. By default if a path is filtered by the output filters then no alternative path is sent to this peer. The default is inherited from the global <code>rde</code> <code>evaluate</code> setting.  </dd> 
<dt><code>rib</code> <var>name</var></dt> 
<dd>Bind the neighbor to the specified RIB.  </dd> 
<dt><code>role</code> <var>role</var></dt> 
<dd>Set the local role for this eBGP session. Setting a role is required for ASPA verification, the open policy role capability and Only-To-Customer (OTC) attribute of RFC 9234. The role can be one of <var>none</var>, <var>provider</var>, <var>customer</var>, <var>rs</var>, <var>rs-client</var>, or <var>peer</var>. If the role is set to <var>none</var> the <code>announce</code> <code>policy</code> will also be disabled. On iBGP session the role setting is ignored and forced to <var>none</var>.  </dd> 
<dt><code>route-reflector</code> [<var>address</var>]</dt> 
<dd>Act as an RFC 4456 <i>route-reflector</i> for this neighbor. An optional cluster ID can be specified; otherwise the BGP ID will be used.  </dd> 
<dt><code>set</code> <var>attribute ...</var></dt> 
<dd>Set the <i>AS path attributes</i> to some default per <code>neighbor</code> or <code>group</code> block: <pre>set localpref 300</pre> <p>See also the ATTRIBUTE SET section. Set parameters are applied to the received prefixes; the only exceptions are <code>prepend-self</code>, <code>nexthop no-modify</code> and <code>nexthop self</code>. These sets are rewritten into filter rules and can be viewed with “bgpd -nv”.</p>  </dd> 
<dt><code>staletime</code> <var>seconds</var></dt> 
<dd>Set the upper bound stale time in seconds for graceful restart. Inherited from the global configuration if not given.  </dd> 
<dt><code>tcp md5sig password</code> <var>secret</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>tcp md5sig key</code> <var>secret</var></dt> 
<dd>Enable TCP MD5 signatures per RFC 2385. The shared secret can either be given as a password or hexadecimal key. <pre>tcp md5sig password mekmitasdigoat
tcp md5sig key deadbeef</pre> After changing keys, a session needs to be reset to use the new keys.  </dd> 
<dt><code>transparent-as</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>If set to <code>yes</code>, attribute transparency is enabled. See also the <code>transparent-as</code> setting in GLOBAL CONFIGURATION. The default is inherited from the global <code>transparent-as</code> setting.  </dd> 
<dt><code>ttl-security</code> (<code>yes</code>|<code>no</code>)</dt> 
<dd>Enable or disable ttl-security. When enabled, outgoing packets are sent using a TTL of 255 and a check is made against an incoming packet's TTL. For directly connected peers, incoming packets are required to have a TTL of 255, ensuring they have not been routed. For multihop peers, incoming packets are required to have a TTL of 256 minus multihop distance, ensuring they have not passed through more than the expected number of hops. The default is <code>no</code>.</dd>
</dl> <h2>FILTER</h2>
<p><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) filters all BGP <i>UPDATE</i> messages, including its own announcements, and blocks them by default. Filter rules may match on neighbor, direction, <i>prefix</i> or <i>AS path attributes</i>. Filter rules may also modify <i>AS path attributes</i>.</p>
<p>For each <i>UPDATE</i> processed by the filter, the filter rules are evaluated in sequential order, from first to last. The last matching <code>allow</code> or <code>deny</code> rule decides what action is taken. The default action is to deny.</p>
<p>The following actions can be used in the filter:</p>
<dl> 
<dt><code>allow</code></dt> 
<dd>The <i>UPDATE</i> is passed.</dd> 
<dt><code>deny</code></dt> 
<dd>The <i>UPDATE</i> is blocked.</dd> 
<dt><code>match</code></dt> 
<dd>Apply the filter attribute set without influencing the filter decision.</dd>
</dl> <h2>PARAMETERS</h2>
<p>The rule parameters specify the <i>UPDATES</i> to which a rule applies. An <i>UPDATE</i> always comes from, or goes to, one neighbor. Most parameters are optional, but each can appear at most once per rule. If a parameter is specified, the rule only applies to packets with matching attributes.</p>

<dl> 
<dt><var>as-type</var> [<var>operator</var>] <var>as-number</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>as-type</var> <code>as-set</code> <var>name</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <i>AS path</i> matches. The part of the <i>AS path</i> specified by the <var>as-type</var> is matched against the <var>as-number</var> or the <code>as-set</code> <var>name</var>:  <dl> 
<dt><code>AS</code></dt> 
<dd>(any part)</dd> 
<dt><code>peer-as</code></dt> 
<dd>(leftmost AS number)</dd> 
<dt><code>source-as</code></dt> 
<dd>(rightmost AS number)</dd> 
<dt><code>transit-as</code></dt> 
<dd>(all but the rightmost AS number)</dd> </dl> <p><var>as-number</var> is an AS number as explained above under GLOBAL CONFIGURATION. It may be set to <code>neighbor-as</code>, which is expanded to the current neighbor remote AS number, or <code>local-as</code>, which is expanded to the locally assigned AS number.</p> <p>When specifying an <code>as-set</code> <var>name</var>, the AS path will instead be matched against all the AS numbers in the set.</p> <p>The <var>operator</var> can be unspecified (this case is identical to the equality operator), or one of the numerical operators</p> <pre>=	(equal)
!=	(unequal)
-	(range including boundaries)
&gt;&lt;	(except range)</pre> <p>&gt;&lt; and - are binary operators (they take two arguments); with these, <var>as-number</var> cannot be set to <code>neighbor-as</code>.</p> <p>Multiple <var>as-number</var> entries for a given type or <var>as-type as-number</var> entries may also be specified, separated by commas or whitespace, if enclosed in curly brackets:</p> <pre>deny from any AS { 1, 2, 3 }
deny from any { AS 1, source-as 2, transit-as 3 }
deny from any { AS { 1, 2, 3 }, source-as 4, transit-as 5 }</pre>  </dd> 
<dt><code>avs</code> (<code>valid</code> | <code>unknown</code> | <code>invalid</code>)</dt> 
<dd>This rule applies only to <i>UPDATES</i> where the ASPA Validation State (AVS) matches.  </dd> 
<dt><code>community</code> <var>as-number</var><code>:</code><var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>community</code> <var>name</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <code>community</code> path attribute is present and matches. Communities are specified as <var>as-number</var>:<var>local</var>, where <var>as-number</var> is an AS number and <var>local</var> is a locally significant number between zero and <code>65535</code>. Both <var>as-number</var> and <var>local</var> may be set to ‘*’ to do wildcard matching. Alternatively, well-known communities may be given by name instead and include <code>BLACKHOLE</code>, <code>GRACEFUL_SHUTDOWN</code>, <code>NO_EXPORT</code>, <code>NO_ADVERTISE</code>, <code>NO_EXPORT_SUBCONFED</code>, and <code>NO_PEER</code>. Both <var>as-number</var> and <var>local</var> may be set to <code>neighbor-as</code>, which is expanded to the current neighbor remote AS number, or <code>local-as</code>, which is expanded to the locally assigned AS number.  </dd> 
<dt><code>large-community</code> <var>as-number</var>:<var>local</var>:<var>local</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <code>Large community</code> path attribute is present and matches. Communities are specified as <var>as-number</var>:<var>local</var>:<var>local</var>, where <var>as-number</var> is an AS number and <var>local</var> is a locally significant number between zero and <code>4294967295</code>. Both <var>as-number</var> and <var>local</var> may be set to ‘*’ to do wildcard matching, <code>neighbor-as</code>, which is expanded to the current neighbor remote AS number, or <code>local-as</code>, which is expanded to the locally assigned AS number.  </dd> 
<dt><code>ext-community</code> <var>subtype as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> <var>subtype IP</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> <var>subtype numvalue</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> <code>ovs</code> (<code>valid</code> | <code>not-found</code> | <code>invalid</code>)</dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <i>extended community</i> path attribute is present and matches. Extended Communities are specified by a <var>subtype</var> and normally two values, a globally unique part (e.g. the AS number) and a local part. Both <var>as-number</var> and <var>local</var> may be set to <code>neighbor-as</code>, which is expanded to the current neighbor remote AS number, or <code>local-as</code>, which is expanded to the locally assigned AS number. Wildcard matching is supported for <var>local</var>, <var>numvalue</var> and <var>subtype</var>. If wildcard matching is used on the <var>subtype</var> then <var>numvalue</var> also needs to be set to ‘*’. See also the ATTRIBUTE SET section for further information about the encoding.  </dd> 
<dt>(<code>from</code>|<code>to</code>) <var>peer</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> coming from, or going to, this particular neighbor. This parameter must be specified. <var>peer</var> is one of the following:  <dl> 
<dt><code>any</code></dt> 
<dd>Any neighbor will be matched.</dd> 
<dt><code>ibgp</code></dt> 
<dd>All <i>IBGP</i> neighbors will be matched.</dd> 
<dt><code>ebgp</code></dt> 
<dd>All <i>EBGP</i> neighbors will be matched.</dd> 
<dt><var>address</var></dt> 
<dd>Neighbors with this address will be matched.</dd> 
<dt><code>group</code> <var>descr</var></dt> 
<dd>Neighbors in this group will be matched.</dd> 
<dt><code>AS</code> <var>as-number</var></dt> 
<dd>Neighbors with this AS will be matched.</dd> </dl> <p>Multiple <var>peer</var> entries may also be specified, separated by commas or whitespace, if enclosed in curly brackets:</p> <pre>deny from { 128.251.16.1, 251.128.16.2, group hojo }</pre>  </dd> 
<dt>(<code>inet</code>|<code>inet6</code>)</dt> 
<dd>Match only routes in the IPv4 or IPv6 address families, respectively. <code>inet</code> is an alias for &quot;prefix 0.0.0.0/0 prefixlen &gt;= 0&quot;; <code>inet6</code> is an alias for &quot;prefix ::/0 prefixlen &gt;= 0&quot;.  </dd> 
<dt><code>max-as-len</code> <var>len</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <i>AS path</i> has more than <var>len</var> elements.  </dd> 
<dt><code>max-as-seq</code> <var>len</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where a single <i>AS number</i> is repeated more than <var>len</var> times.  </dd> 
<dt><code>max-communities</code>|<code>max-large-communities</code>|<code>max-ext-communities</code> <var>num</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the <i>Basic</i>, <i>Large</i>, or <i>Extended Community</i> attribute has more than <var>num</var> elements.  </dd> 
<dt><code>nexthop</code> <var>address</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> where the nexthop is equal to <var>address</var>. The <var>address</var> can be set to <i>neighbor</i> in which case the nexthop is compared against the address of the neighbor. Nexthop filtering is not supported on locally announced networks and one must take into consideration previous rules overwriting nexthops.  </dd> 
<dt><code>origin-set</code> <var>name</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> that match the given origin-set <var>name</var>.  </dd> 
<dt><code>ovs</code> (<code>valid</code> | <code>not-found</code> | <code>invalid</code>)</dt> 
<dd>This rule applies only to <i>UPDATES</i> where the Origin Validation State (OVS) matches.  </dd> 
<dt><code>prefix</code> <var>address</var><code>/</code><var>len</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>prefix</code> <var>address</var><code>/</code><var>len</var> <code>prefixlen</code> <var>range</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>prefix</code> <var>address</var><code>/</code><var>len</var> <code>or-longer</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>prefix</code> <var>address</var><code>/</code><var>len</var> <code>maxlen</code> <var>mlen</var></dt> 
<dd>This rule applies only to <i>UPDATES</i> for the specified prefix. <p>Multiple entries may be specified, separated by commas or whitespace, if enclosed in curly brackets:</p> <pre>deny from any prefix { 192.168.0.0/16, 10.0.0.0/8 or-longer }</pre> <p>Multiple lists can also be specified, which is useful for macro expansion:</p> <pre>good=&quot;{ 192.168.0.0/16, 172.16.0.0/12, 10.0.0.0/8 }&quot;
bad=&quot;{ 224.0.0.0/4 prefixlen &gt;= 4, 240.0.0.0/4 prefixlen &gt;= 4 }&quot;
ugly=&quot;{ 127.0.0.1/8, 169.254.0.0/16 }&quot;

deny from any prefix { $good $bad $ugly }</pre> <p>Prefix length ranges are specified by using these operators:</p> <pre>=	(equal)
!=	(unequal)
&lt;	(less than)
&lt;=	(less than or equal)
&gt;	(greater than)
&gt;=	(greater than or equal)
-	(range including boundaries)
&gt;&lt;	(except range)</pre> <p>&gt;&lt; and - are binary operators (they take two arguments). For instance, to match all prefix lengths &gt;= 8 and &lt;= 12, and hence the CIDR netmasks 8, 9, 10, 11 and 12:</p> <pre>prefixlen 8-12</pre> <p>Or, to match all prefix lengths &lt; 8 or &gt; 12, and hence the CIDR netmasks 0–7 and 13–32:</p> <pre>prefixlen 8&gt;&lt;12</pre> <p>This will match all prefixes in the 10.0.0.0/8 netblock with netmasks longer than 16:</p> <pre>prefix 10.0.0.0/8 prefixlen &gt; 16</pre> <p><code>or-longer</code> is a shorthand for:</p> <pre><code>prefix</code> <var>address</var><code>/</code><var>len</var> <code>prefixlen &gt;=</code> <var>len</var></pre> <p><code>maxlen</code> <var>mlen</var> is a shorthand for:</p> <pre><code>prefix</code> <var>address</var><code>/</code><var>len</var> <code>prefixlen &lt;=</code> <var>mlen</var></pre>  </dd> 
<dt><code>prefix-set</code> <var>name</var> [<code>or-longer</code>]</dt> 
<dd>This rule applies only to <i>UPDATES</i> that match the given prefix-set <var>name</var>. With <code>or-longer</code>, the <i>UPDATES</i> will match any prefix in the prefix-set where <pre><code>address</code><code>/</code><var>len</var> <code>prefixlen &gt;=</code> <var>len</var></pre>  </dd> 
<dt><code>quick</code></dt> 
<dd>If an <i>UPDATE</i> matches a rule which has the <code>quick</code> option set, this rule is considered the last matching rule, and evaluation of subsequent rules is skipped.  </dd> 
<dt><code>rib</code> <var>name</var></dt> 
<dd>Apply rule only to the specified RIB. This only applies for received updates, so not for rules using the <var>to peer</var> parameter.  </dd> 
<dt><code>set</code> <var>attribute ...</var></dt> 
<dd>All matching rules can set the <i>AS path attributes</i> to some default. The set of every matching rule is applied, not only the last matching one. See also the following section.</dd>
</dl> <h2>ATTRIBUTE SET</h2>
<p><i>AS path attributes</i> can be modified with <code>set</code>.</p>
<p><code>set</code> can be used on <code>network</code> statements, in <code>neighbor</code> or <code>group</code> blocks, and on filter rules. Attribute sets can be expressed as lists.</p>
<p>The following attributes can be modified:</p>

<dl> 
<dt><code>community</code> [<var>delete</var>] <var>as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>community</code> [<var>delete</var>] <var>name</var></dt> 
<dd>Set or delete the <i>COMMUNITIES</i> AS path attribute. Communities are specified as <var>as-number</var>:<var>local</var>, where <var>as-number</var> is an AS number and <var>local</var> is a locally significant number between zero and <code>65535</code>. Alternately, well-known communities may be specified by name: <code>GRACEFUL_SHUTDOWN</code>, <code>NO_EXPORT</code>, <code>NO_ADVERTISE</code>, <code>NO_EXPORT_SUBCONFED</code>, or <code>NO_PEER</code>. For <code>delete</code>, both <var>as-number</var> and <var>local</var> may be set to ‘*’ to do wildcard matching.  </dd> 
<dt><code>large-community</code> [<var>delete</var>] <var>as-number</var>:<var>local</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>large-community</code> [<var>delete</var>] <var>name</var></dt> 
<dd>Set or delete the <i>Large Communities</i> path attribute. Communities are specified as <var>as-number</var>:<var>local</var>:<var>local</var>, where <var>as-number</var> is an AS number and <var>local</var> is a locally significant number between zero and <code>4294967295</code>. For <code>delete</code>, both <var>as-number</var> and <var>local</var> may be set to ‘*’ to do wildcard matching.  </dd> 
<dt><code>ext-community</code> [<var>delete</var>] <var>subtype as-number</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> [<var>delete</var>] <var>subtype IP</var>:<var>local</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> [<var>delete</var>] <var>subtype numvalue</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code> [<var>delete</var>] <code>ovs</code> (<code>valid</code> | <code>not-found</code> | <code>invalid</code>)</dt> 
<dd>Set or delete the <i>Extended Community</i> AS path attribute. Extended Communities are specified by a <var>subtype</var> and normally two values, a globally unique part (e.g. the AS number) and a local part. The type is selected depending on the encoding of the global part. Two-octet AS Specific Extended Communities and Four-octet AS Specific Extended Communities are encoded as <var>as-number</var>:<var>local</var>. Four-octet encoding is used if the <var>as-number</var> is bigger than 65535 or if the AS_DOT encoding is used. IPv4 Address Specific Extended Communities are encoded as <var>IP</var>:<var>local</var>. Opaque Extended Communities are encoded with a single numeric value. The <var>ovs</var> subtype can only be set to <var>valid</var>, <var>not-found</var>, or <var>invalid</var>. Currently the following subtypes are supported: <pre>bdc      BGP Data Collection
defgw	 Default Gateway
esi-lab  ESI Label
esi-rt   ES-Import Route Target
l2vid    L2VPN Identifier
mac-mob  MAC Mobility
odi      OSPF Domain Identifier
ort      OSPF Route Type
ori      OSPF Router ID
ovs      BGP Origin Validation State
rt       Route Target
soo      Route Origin / Source of Origin
srcas    Source AS
vrfri    VRF Route Import</pre> <p>Not all type and subtype value pairs are allowed by IANA and the parser will ensure that no invalid combination is created.</p> <p>For <code>delete</code>, <var>subtype</var>, <var>numvalue</var>, or <var>local</var>, may be set to ‘*’ to do wildcard matching. If wildcard matching is used on the <var>subtype</var> then <var>numvalue</var> also needs to be set to ‘*’.</p>  </dd> 
<dt><code>localpref</code> <var>number</var></dt> 
<dd>Set the <i>LOCAL_PREF</i> AS path attribute. If <var>number</var> starts with a plus or minus sign, <i>LOCAL_PREF</i> will be adjusted by adding or subtracting <var>number</var>; otherwise it will be set to <var>number</var>. The default is 100.  </dd> 
<dt><code>med</code> <var>number</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>metric</code> <var>number</var></dt> 
<dd>Set the <i>MULTI_EXIT_DISC</i> AS path attribute. If <var>number</var> starts with a plus or minus sign, <i>MULTI_EXIT_DISC</i> will be adjusted by adding or subtracting <var>number</var>; otherwise it will be set to <var>number</var>.  </dd> 
<dt><code>origin</code> (<code>igp</code>|<code>egp</code>|<code>incomplete</code>)</dt> 
<dd>Set the <i>ORIGIN</i> AS path attribute to mark the source of this route as being injected from an igp protocol, an egp protocol or being an aggregated route.  </dd> 
<dt><code>nexthop</code> (<var>address</var>|<code>blackhole</code>|<code>reject</code>|<code>self</code>|<code>no-modify</code>)</dt> 
<dd>Set the <i>NEXTHOP</i> AS path attribute to a different nexthop address or use blackhole or reject routes. <i>blackhole</i> and <i>reject</i> only affect the FIB and will not alter the nexthop address. <i>self</i> forces the nexthop to be set to the local interface address. If set to <i>no-modify</i>, the nexthop attribute is not modified for EBGP multihop sessions. By default EBGP multihop sessions use the local interface address. On other IBGP and directly connected EBGP sessions <i>no-modify</i> is ignored. The set <var>address</var> is used on IBGP session and on directly connected EBGP session if the <var>address</var> is part of the connected network. On EBGP multihop session <i>no-modify</i> has to be set to force the nexthop to <var>address</var>. <pre>set nexthop 192.168.0.1
set nexthop blackhole
set nexthop reject
set nexthop no-modify
set nexthop self</pre>  </dd> 
<dt><code>pftable</code> <var>table</var></dt> 
<dd>Add the prefix in the update to the specified pf(4) table, regardless of whether or not the path was selected for routing. This option may be useful in building realtime blacklists.  </dd> 
<dt><code>prepend-neighbor</code> <var>number</var></dt> 
<dd>Prepend the neighbor's AS <var>number</var> times to the <i>AS path</i>.  </dd> 
<dt><code>prepend-self</code> <var>number</var></dt> 
<dd>Prepend the local AS <var>number</var> times to the <i>AS path</i>.  </dd> 
<dt><code>rtlabel</code> <var>label</var></dt> 
<dd>Add the prefix to the kernel routing table with the specified <var>label</var>.  </dd> 
<dt><code>weight</code> <var>number</var></dt> 
<dd>The <i>weight</i> is used to tip prefixes with equally long AS paths in one or the other direction. A prefix is weighed at a very late stage in the decision process. If <var>number</var> starts with a plus or minus sign, the <i>weight</i> will be adjusted by adding or subtracting <var>number</var>; otherwise it will be set to <var>number</var>. <i>Weight</i> is a local non-transitive attribute, and is a <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8)-specific extension. For prefixes with equally long paths, the prefix with the larger weight is selected.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/bgpd.conf</dt> 
<dd><a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strftime/">strftime</a>(3), ipsec(4), pf(4), rdomain(4), tcp(4), bgpctl(8), <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8), ipsecctl(8), isakmpd(8), rc.conf.local(8)</p> <h2>HISTORY</h2>
<p>The <code>bgpd.conf</code> file format first appeared in OpenBSD 3.5.</p>
