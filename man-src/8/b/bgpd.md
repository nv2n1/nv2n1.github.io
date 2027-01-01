---
title: "bgpd(8)"
name: "bgpd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bgpd/"
description: "bgpd – Border Gateway Protocol (BGP) routing daemon"
---

<p><code>bgpd</code> – Border Gateway Protocol (BGP) routing daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bgpd</code></td> <td>[<code>-cdnvV</code>] [<code>-D</code> <var>macro</var>=<var>value</var>] [<code>-f</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bgpd</code> is a Border Gateway Protocol (BGP) daemon which manages the network routing tables. Its main purpose is to exchange information concerning &quot;network reachability&quot; with other BGP systems. <code>bgpd</code> uses the Border Gateway Protocol, Version 4, as described in RFC 4271.</p>
<p>BGP is an exterior gateway protocol using a multiple step decision process to find the best path. Advanced filtering can be used to influence the route decision for traffic engineering. The session engine of <code>bgpd</code> is responsible for maintaining the TCP session with each neighbor. Updates are passed to the Route Decision Engine (RDE) where the paths are filtered and used to compute a Routing Information Base (RIB). The parent process is responsible for keeping the RIB in sync with the kernel routing table.</p>
<p>The route decision process selects the best path by evaluating all paths to the same destination. The decision process continues to the next step if paths have equal attributes. Paths that are less preferred are taken out of consideration until there is only one path left.</p>
<ol> <li>All paths with errors or loops are not eligible.</li> <li>Paths with an unreachable nexthop are not eligible. After this step all remaining paths are valid.</li> <li>The path with the highest <i>LOCAL_PREF</i> is selected.</li> <li>The path with the shortest <i>AS path</i> attribute is selected.</li> <li>The <i>ORIGIN</i> attribute is compared. The order is IGP before EGP before incomplete origins.</li> <li>The path with the lowest <i>MULTI_EXIT_DISC</i> metric is selected. Normally, this value is only considered when choosing between multiple routes sent by the same neighbouring AS. However, if “<code>rde med compare always</code>” is set in the configuration, the metric is compared for routes sent by any AS.</li> <li>Comparison of the BGP session type. Paths learned over an external (EBGP) session are preferred over those learned via an internal (IBGP) session.</li> <li>The path with the highest local <i>weight</i> is selected.</li> <li>If “<code>rde route-age evaluate</code>” is set then the oldest path is selected.</li> <li>The path coming from the neighbor with the lowest <i>BGP ID</i> wins. If the <i>ORIGINATOR_ID</i> attribute is present, that value will be used in the comparison instead.</li> <li>The path with the shortest <i>CLUSTER_LIST</i> attribute is selected. If it is not present then a length of 0 is used in the comparison.</li> <li>The path coming from the peer with the lowest IP address is selected. IPv4 sessions will be preferred over IPv6 ones.</li>
</ol>
<p>Attributes set by filters can be used to tip the decision process to prefer particular paths over others. This can be achieved by changing the <i>localpref</i>, <i>med</i>, or <i>weight</i> attributes. AS path prepending or changing the <i>med</i> or <i>origin</i> attribute can be used to influence the routing behaviour on remote systems.</p>
<p>To have <code>bgpd</code> enabled at boot time, use “rcctl enable bgpd”, which sets</p>

<p><code>bgpd_flags=&quot;&quot;</code></p>
<p>in rc.conf.local(8).</p>
<p>When <code>bgpd</code> starts up, it reads settings from a configuration file, typically bgpd.conf(5). A running <code>bgpd</code> process can be controlled using the bgpctl(8) utility.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Force <code>bgpd</code> to do carp(4) demotion at startup when the <i>demote</i> functionality is used. Normally, <code>bgpd</code> will only do demotion at startup when the demotion counter for the group in question is already greater than 0. <code>bgpd</code> will start handling demotion after all sessions with demotion configured for the given group have been successfully established. At system startup, <a href="/docs/linux/man/8-rc/">rc</a>(8) has the demotion counter for the group <i>carp</i> increased until after <code>bgpd</code> is started, so this option should <i>not</i> be used in rc.conf(8).</dd> 
<dt><code>-D</code> <var>macro</var>=<var>value</var></dt> 
<dd>Define <var>macro</var> to be set to <var>value</var> on the command line. Overrides the definition of <var>macro</var> in the configuration file.</dd> 
<dt><code>-d</code></dt> 
<dd>Do not daemonize. If this option is specified, <code>bgpd</code> will run in the foreground and log to <i>stderr</i>.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Use <var>file</var> as the configuration file, instead of the default /etc/bgpd.conf.</dd> 
<dt><code>-n</code></dt> 
<dd>Configtest mode. Only check the configuration file for validity.</dd> 
<dt><code>-v</code></dt> 
<dd>Produce more verbose output.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/bgpd.conf</dt> 
<dd>Default <code>bgpd</code> configuration file.</dd> 
<dt>/run/openbgpd/bgpd.sock.&lt;rdomain&gt;</dt> 
<dd>Default <code>bgpd</code> control socket, where <var>&lt;rdomain&gt;</var> is the routing domain in which <code>bgpd</code> has been started.</dd>
</dl> <h2>SEE ALSO</h2>
<p>bgpd.conf(5), bgpctl(8), bgplg(8), bgplgsh(8)</p> <h2>STANDARDS</h2>
<p><cite>BGP Communities Attribute, RFC 1997, August 1996.</cite></p>
<p><cite>Protection of BGP Sessions via the TCP MD5 Signature Option, RFC 2385, August 1998.</cite></p>
<p><cite>Use of BGP-4 Multiprotocol Extensions for IPv6 Inter-Domain Routing, RFC 2545, March 1999.</cite></p>
<p><cite>Route Refresh Capability for BGP-4, RFC 2918, September 2000.</cite></p>
<p><cite>NOPEER Community for Border Gateway Protocol (BGP) Route Scope Control, RFC 3765, April 2004.</cite></p>
<p><cite>A Border Gateway Protocol 4 (BGP-4), RFC 4271, January 2006.</cite></p>
<p><cite>BGP Extended Communities Attribute, RFC 4360, February 2006.</cite></p>
<p><cite>BGP/MPLS IP Virtual Private Networks (VPNs), RFC 4364, February 2006.</cite></p>
<p><cite>BGP Route Reflection: An Alternative to Full Mesh Internal BGP (IBGP), RFC 4456, April 2006.</cite></p>
<p><cite>Subcodes for BGP Cease Notification Message, RFC 4486, April 2006.</cite></p>
<p><cite>Graceful Restart Mechanism for BGP, RFC 4724, January 2007.</cite></p>
<p><cite>Multiprotocol Extensions for BGP-4, RFC 4760, January 2007.</cite></p>
<p><cite>The Generalized TTL Security Mechanism (GTSM), RFC 5082, October 2007.</cite></p>
<p><cite>Capabilities Advertisement with BGP-4, RFC 5492, February 2009.</cite></p>
<p><cite>4-Octet AS Specific BGP Extended Community, RFC 5668, October 2009.</cite></p>
<p><cite>Autonomous-System-Wide Unique BGP Identifier for BGP-4, RFC 6286, June 2011.</cite></p>
<p><cite>BGP Support for Four-Octet Autonomous System (AS) Number Space, RFC 6793, Dec 2012.</cite></p>
<p><cite>Revised Error Handling for BGP UPDATE Messages, RFC 7606, August 2015.</cite></p>
<p><cite>Multi-Threaded Routing Toolkit (MRT) Routing Information Export Format, RFC 6396, October 2011.</cite></p>
<p><cite>Subcodes for BGP Finite State Machine Error, RFC 6608, May 2012.</cite></p>
<p><cite>Enhanced Route Refresh Capability for BGP-4, RFC 7313, July 2014.</cite></p>
<p><cite>Codification of AS 0 Processing, RFC 7607, August 2015.</cite></p>
<p><cite>Advertisement of Multiple Paths in BGP, RFC 7911, July 2016.</cite></p>
<p><cite>Internet Exchange BGP Route Server, RFC 7947, September 2016.</cite></p>
<p><cite>Multi-Threaded Routing Toolkit (MRT) Routing Information Export Format with BGP Additional Path Extensions, RFC 8050, May 2017.</cite></p>
<p><cite>BGP Large Communities Attribute, RFC 8092, February 2017.</cite></p>
<p><cite>BGP Prefix Origin Validation State Extended Community, RFC 8097, March 2017.</cite></p>
<p><cite>BGP Administrative Shutdown Communication, RFC 8203, July 2017.</cite></p>
<p><cite>The Resource Public Key Infrastructure (RPKI) to Router Protocol, Version 1, RFC 8210, September 2017.</cite></p>
<p><cite>Default External BGP (EBGP) Route Propagation Behavior without Policies, RFC 8212, July 2017.</cite></p>
<p><cite>Graceful BGP Session Shutdown, RFC 8326, March 2018.</cite></p>
<p><cite>Notification Message Support for BGP Graceful Restart, RFC 8538, March 2019.</cite></p>
<p><cite>Extended Message Support for BGP, RFC 8654, October 2019.</cite></p>
<p><cite>Advertising IPv4 Network Layer Reachability Information (NLRI) with an IPv6 Next Hop, RFC 8950, November 2020.</cite></p>
<p><cite>Dissemination of Flow Specification Rules, RFC 8955, December 2020.</cite></p>
<p><cite>Dissemination of Flow Specification Rules for IPv6, RFC 8956, December 2020.</cite></p>
<p><cite>Extended Optional Parameters Length for BGP OPEN Message, RFC 9072, July 2021.</cite></p>
<p><cite>Route Leak Prevention and Detection Using Roles in UPDATE and OPEN Messages, RFC 9234, May 2022.</cite></p>
<p><cite>Border Gateway Protocol 4 (BGP-4) Send Hold Timer, RFC 9687, November 2024.</cite></p>
<p><cite>Deprecation of AS_SET and AS_CONFED_SET in BGP, RFC 9774, May 2025.</cite></p>
<p><cite>BGP AS_PATH Verification Based on Resource Public Key Infrastructure (RPKI) Autonomous System Provider Authorization (ASPA) Objects, draft-ietf-sidrops-aspa-verification, October 2022.</cite></p> <h2>HISTORY</h2>
<p>The <code>bgpd</code> program first appeared in OpenBSD 3.5.</p>
