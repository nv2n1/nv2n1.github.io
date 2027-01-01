---
title: "bgpctl(8)"
name: "bgpctl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bgpctl/"
description: "bgpctl – control the BGP routing daemon"
---

<p><code>bgpctl</code> – control the BGP routing daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bgpctl</code></td> <td>[<code>-jnV</code>] [<code>-s</code> <var>socket</var>] <var>command</var> [<var>argument ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>bgpctl</code> program controls the <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) daemon. Commands may be abbreviated to the minimum unambiguous prefix; for example, <code>s su</code> for <code>show summary</code>.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-j</code></dt> 
<dd>Create output as JSON object.</dd> 
<dt><code>-n</code></dt> 
<dd>Show neighbors' IP addresses instead of their description.</dd> 
<dt><code>-s</code> <var>socket</var></dt> 
<dd>Use <var>socket</var> to communicate with <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) instead of the default /run/openbgpd/bgpd.sock.&lt;rdomain&gt; where <var>&lt;rdomain&gt;</var> is the routing domain <code>bgpctl</code> is running in. To administer <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) in a different routing domain, run <code>bgpctl</code> in said routing domain.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the version and exit.</dd>
</dl>
<p>The commands are as follows:</p>
<dl> 
<dt><code>fib</code> [<code>table</code> <var>number</var>] <code>couple</code></dt> 
<dd>Insert the learned routes into the specified Forwarding Information Base a.k.a. the kernel routing table.</dd> 
<dt><code>fib</code> [<code>table</code> <var>number</var>] <code>decouple</code></dt> 
<dd>Remove the learned routes from the specified Forwarding Information Base a.k.a. the kernel routing table.</dd> 
<dt><code>flowspec add</code> <var>family rule</var> [<code>set</code> <var>argument ...</var>]</dt> 
<dd>Add the specified flowspec rule to the list of announced rules. Currently <var>family</var> can be either <code>inet</code> or <code>inet6</code>. It is possible to set various path attributes with additional arguments. Adding a rule will replace an existing equal rule, including rules loaded from the configuration. See bgpd.conf(5) for information on how to write a flowspec rule.</dd> 
<dt><code>flowspec delete</code> <var>family rule</var></dt> 
<dd>Remove the specified flowspec rule from the list of announced rules.</dd> 
<dt><code>flowspec flush</code></dt> 
<dd>Remove all dynamically added (i.e. with <code>bgpctl</code> <code>flowspec add</code>) flowspec rules from the list of announced rules.</dd> 
<dt><code>flowspec show</code> <var>family</var></dt> 
<dd>Show all announced flowspec rules. <var>family</var>, if given, limits the output to the given address family. The supported families are <i>inet</i> and <i>inet6</i>.</dd> 
<dt><code>log brief</code></dt> 
<dd>Disable verbose debug logging.</dd> 
<dt><code>log verbose</code></dt> 
<dd>Enable verbose debug logging.</dd> 
<dt><code>neighbor</code> <var>peer</var> <code>clear</code> [<var>reason</var>]</dt> 
<dd>Stop and restart the BGP session to the specified neighbor. If a <var>reason</var> is provided, the <var>reason</var> is sent as Administrative Shutdown Communication to the neighbor. <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>neighbor</code> <var>peer</var> <code>destroy</code></dt> 
<dd>Destroy a previously cloned peer. The peer must be down before calling this function. <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>neighbor</code> <var>peer</var> <code>down</code> [<var>reason</var>]</dt> 
<dd>Take the BGP session to the specified neighbor down. If a <var>reason</var> is provided, the <var>reason</var> is sent as Administrative Shutdown Communication to the neighbor. <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>neighbor</code> <var>peer</var> <code>refresh</code></dt> 
<dd>Request the neighbor to re-send all routes. Note that the neighbor is not obliged to re-send all routes, or any routes at all, even if it announced the route refresh capability. <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>neighbor</code> <var>peer</var> <code>up</code></dt> 
<dd>Bring the BGP session to the specified neighbor up. <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>network add</code> <var>prefix</var> [<var>argument ...</var>]</dt> 
<dd>Add the specified prefix to the list of announced networks. It is possible to set various path attributes with additional arguments. Adding a prefix will replace an existing equal prefix, including prefixes loaded from the configuration.</dd> 
<dt><code>network bulk add</code> [<var>argument ...</var>]</dt> 
<dd>Bulk add specified prefixes to the list of announced networks. Prefixes should be sent via stdin. It is possible to set various path attributes with additional arguments.</dd> 
<dt><code>network bulk delete</code></dt> 
<dd>Bulk remove the specified prefixes from the list of announced networks. Prefixes should be sent via stdin.</dd> 
<dt><code>network delete</code> <var>prefix</var></dt> 
<dd>Remove the specified prefix from the list of announced networks.</dd> 
<dt><code>network flush</code></dt> 
<dd>Remove all dynamically added (i.e. with <code>bgpctl</code> <code>network add</code>) prefixes from the list of announced networks.</dd> 
<dt><code>network mrt file</code> <var>file filter</var></dt> 
<dd>Import networks from an MRT table dump for debugging purposes. <var>filter</var> can be specified similarly to the <var>show mrt</var> command. Only networks matching the filter will be imported.</dd> 
<dt><code>network show</code> <var>family</var></dt> 
<dd>Show all announced networks. <var>family</var>, if given, limits the output to the given address family. The supported families are <i>inet</i> and <i>inet6</i>.</dd> 
<dt><code>reload</code> [reason]</dt> 
<dd>Reload the configuration file. Changes to the following neighbor options in bgpd.conf(5) only take effect when the session is reset: <code>ipsec</code> and <code>tcp md5sig</code>.</dd> 
<dt><code>show fib</code> <var>filter</var></dt> 
<dd>Show routes from <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8)'s view of the Forwarding Information Base. <var>filter</var> can be an IP address, in which case the route to this address is shown, or a flag:  <dl> 
<dt><code>bgp</code></dt> 
<dd>Show only routes originating from <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) itself.</dd> 
<dt><code>connected</code></dt> 
<dd>Show only connected routes.</dd> 
<dt><code>inet</code></dt> 
<dd>Show only IPv4 routes.</dd> 
<dt><code>inet6</code></dt> 
<dd>Show only IPv6 routes.</dd> 
<dt><code>nexthop</code></dt> 
<dd>Show only routes required to reach a BGP nexthop.</dd> 
<dt><code>static</code></dt> 
<dd>Show only static routes.</dd> 
<dt><code>table</code> <var>number</var></dt> 
<dd>Show the routing table with ID <var>number</var> instead of the default routing table with ID 0.</dd> </dl> </dd> 
<dt><code>show interfaces</code></dt> 
<dd>Show the interface states.</dd> 
<dt><code>show metrics</code></dt> 
<dd>Dump various BGP statistics in OpenMetrics format.</dd> 
<dt><code>show mrt</code> [<var>options</var>] <var>filter</var></dt> 
<dd>Show routes from an MRT table dump file. <var>filter</var> can be an IP address, a CIDR prefix, an AS filter, a combination or nothing:  <dl> 
<dt><var>address</var></dt> 
<dd>Show best matching route for address.</dd> 
<dt><var>address</var><code>/</code><var>len</var></dt> 
<dd>Show RIB entry for this CIDR prefix.</dd> 
<dt><var>address</var><code>/</code><var>len</var> <code>all</code></dt> 
<dd>Show all entries in the specified range.</dd> 
<dt><var>address</var><code>/</code><var>len</var> <code>or-shorter</code></dt> 
<dd>Show all entries covering and including the specified prefix.</dd> 
<dt><code>as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> anywhere in the AS path.</dd> 
<dt><code>empty-as</code></dt> 
<dd>Show all entries that are internal routes with no AS's in the AS path.</dd> 
<dt><code>neighbor</code> <var>ip</var></dt> 
<dd>Show only entries from the specified peer.</dd> 
<dt><code>peer-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> as leftmost AS.</dd> 
<dt><code>source-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> as rightmost AS.</dd> 
<dt><code>transit-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> anywhere but rightmost.</dd> </dl> <p>Additionally, the following <var>options</var> are defined:</p>  <dl> 
<dt><code>detail</code></dt> 
<dd>Show more detailed output for matching routes.</dd> 
<dt><var>family</var></dt> 
<dd>Limit the output to the given address family.</dd> 
<dt><code>file</code> <var>name</var></dt> 
<dd>Read the MRT dump from file <var>name</var> instead of using stdin.</dd> 
<dt><code>peers</code></dt> 
<dd>Print the neighbor table of MRT TABLE_DUMP_V2 dumps. Using this on other table dumps will only show the neighbor of the first entry.</dd> </dl> <p>Multiple options and filters can be used at the same time.</p> </dd> 
<dt><code>show neighbor</code> <var>peer modifier</var></dt> 
<dd>Show detailed information about the neighbor identified by <var>peer</var>, according to the given <var>modifier</var>:  <dl> 
<dt><code>messages</code></dt> 
<dd>Show statistics about sent and received BGP messages.</dd> 
<dt><code>terse</code></dt> 
<dd>Show statistics in an easily parseable terse format. The printed numbers are the sent and received open, sent and received notifications, sent and received updates, sent and received keepalives, and sent and received route refresh messages plus the current and maximum prefix count, the number of sent and received updates, sent and received withdraws, the neighbor's address (or subnet, for a template), AS number, and finally description.</dd> 
<dt><code>timers</code></dt> 
<dd>Show the BGP timers.</dd> </dl> <var>peer</var> may be the neighbor's address, description or the word <code>group</code> followed by a group description.</dd> 
<dt><code>show nexthop</code></dt> 
<dd>Show the list of BGP nexthops and the result of their validity check.</dd> 
<dt><code>show rib</code> [<var>options</var>] <var>filter</var></dt> 
<dd>Show routes from the <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) Routing Information Base. <var>filter</var> can be an IP address, a CIDR prefix, an AS filter or nothing:  <dl> 
<dt><var>address</var></dt> 
<dd>Show best matching route for address.</dd> 
<dt><var>address</var><code>/</code><var>len</var></dt> 
<dd>Show RIB entry for this CIDR prefix.</dd> 
<dt><var>address</var><code>/</code><var>len</var> <code>all</code></dt> 
<dd>Show all entries in the specified range.</dd> 
<dt><var>address</var><code>/</code><var>len</var> <code>or-shorter</code></dt> 
<dd>Show all entries covering and including the specified prefix.</dd> 
<dt><code>as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> anywhere in the AS path.</dd> 
<dt><code>avs</code> (<code>valid</code> | <code>unknown</code> | <code>invalid</code>)</dt> 
<dd>Show all entries with matching ASAP Validation State (AVS).</dd> 
<dt><code>community</code> <var>community</var></dt> 
<dd>Show all entries with community <var>community</var>.</dd> 
<dt><code>empty-as</code></dt> 
<dd>Show all entries that are internal routes with no AS's in the AS path.</dd> 
<dt><code>large-community</code> <var>large-community</var></dt> 
<dd>Show all entries with large-community <var>large-community</var>.</dd> 
<dt><code>memory</code></dt> 
<dd>Show RIB memory statistics.</dd> 
<dt><code>neighbor</code> <var>peer</var></dt> 
<dd>Show only entries from the specified peer.</dd> 
<dt><code>neighbor group</code> <var>description</var></dt> 
<dd>Show only entries from the specified peer group.</dd> 
<dt><code>ovs</code> (<code>valid</code> | <code>not-found</code> | <code>invalid</code>)</dt> 
<dd>Show all entries with matching Origin Validation State (OVS).</dd> 
<dt><code>path-id</code> <var>pathid</var></dt> 
<dd>Show only entries which match the specified <var>pathid</var>. Must be used together with either <code>neighbor</code> or <code>out</code>.</dd> 
<dt><code>peer-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> as leftmost AS.</dd> 
<dt><code>source-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> as rightmost AS.</dd> 
<dt><code>summary</code></dt> 
<dd>This is the same as the <code>show summary</code> command.</dd> 
<dt><code>table</code> <var>rib</var></dt> 
<dd>Show only entries from the specified RIB table.</dd> 
<dt><code>transit-as</code> <var>as</var></dt> 
<dd>Show all entries with <var>as</var> anywhere but rightmost.</dd> </dl> <p>Additionally, the following <var>options</var> are defined:</p>  <dl> 
<dt><code>best</code></dt> 
<dd>Alias for <code>selected</code>.</dd> 
<dt><code>detail</code></dt> 
<dd>Show more detailed output for matching routes.</dd> 
<dt><code>disqualified</code></dt> 
<dd>Show only routes which are not eligible.</dd> 
<dt><code>error</code></dt> 
<dd>Show only prefixes which are marked invalid and were treated as withdrawn.</dd> 
<dt><var>family</var></dt> 
<dd>Limit the output to the given address family.</dd> 
<dt><code>filtered</code></dt> 
<dd>Show only routes which were filtered out. Requires <code>rde rib Loc-RIB include filtered</code> to be set in the config.</dd> 
<dt><code>in</code></dt> 
<dd>Show routes from the unfiltered Adj-RIB-In. The <code>neighbor</code> needs to be specified.</dd> 
<dt><code>leaked</code></dt> 
<dd>Show only routes where a route leak was detected.</dd> 
<dt><code>out</code></dt> 
<dd>Show the filtered routes sent to a neighbor. The <code>neighbor</code> needs to be specified.</dd> 
<dt><code>selected</code></dt> 
<dd>Show only selected routes.</dd> 
<dt><code>ssv</code></dt> 
<dd>Show each RIB entry as a single line, with fields separated by semicolons. Only works if <code>detail</code> is specified.</dd> </dl> <p>Options are silently ignored when used together with <var>summary</var> or <var>memory</var>. Multiple options can be used at the same time and the <var>neighbor</var> filter can be combined with other filters.</p> </dd> 
<dt><code>show rtr</code></dt> 
<dd>Show a list of all <i>RTR</i> sessions, including information about the session state.</dd> 
<dt><code>show sets</code></dt> 
<dd>Show a list summarizing all <i>roa-set</i>, <i>as-set</i>, <i>prefix-set</i>, and <i>origin-set</i> tables.</dd> 
<dt><code>show summary</code></dt> 
<dd>Show a list of all neighbors, including information about the session state and message counters:  <dl> 
<dt>Neighbor</dt> 
<dd>Description of the neighbor.</dd> 
<dt>AS</dt> 
<dd>Autonomous system number.</dd> 
<dt>MsgRcvd</dt> 
<dd>Number of messages received from the neighbor.</dd> 
<dt>MsgSent</dt> 
<dd>Number of messages sent to the neighbor.</dd> 
<dt>OutQ</dt> 
<dd>Number of outgoing messages queued.</dd> 
<dt>Up/Down</dt> 
<dd>Number of days and hours that the session has been up.</dd> 
<dt>State/PrfRcvd</dt> 
<dd>State of the session / Number of routes received. The session is up if there is no information for the State column (Established is not displayed).</dd> </dl> </dd> 
<dt><code>show summary terse</code></dt> 
<dd>Show a list of all neighbors, including information about the session state, in a terse format.</dd> 
<dt><code>show tables</code></dt> 
<dd>Show a list of all currently loaded fib routing tables.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/bgpd.conf</dt> 
<dd>default <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) configuration file</dd> 
<dt>/run/openbgpd/bgpd.sock</dt> 
<dd>default <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) control socket</dd>
</dl> <h2>SEE ALSO</h2>
<p>bgpd.conf(5), <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8), bgplg(8), bgplgsh(8)</p> <h2>HISTORY</h2>
<p>The <code>bgpctl</code> program first appeared in OpenBSD 3.5.</p>
