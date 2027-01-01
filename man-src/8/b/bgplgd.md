---
title: "bgplgd(8)"
name: "bgplgd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bgplgd/"
description: "bgplgd – a bgpctl FastCGI server"
---

<p><code>bgplgd</code> – a bgpctl FastCGI server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bgplgd</code></td> <td>[<code>-d</code>] [<code>-p</code> <var>path</var>] [<code>-S</code> <var>socket</var>] [<code>-s</code> <var>socket</var>] [<code>-U</code> <var>user</var>] [<code>-V</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bgplgd</code> is a server which implements the FastCGI Protocol to execute bgpctl(8) commands. <code>bgplgd</code> is a simple server that implements a simple web API to query <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).</p>
<p><code>bgplgd</code> opens a socket at /run/bgplgd.sock, owned by www-data, with permissions 0660. It will then drop privileges to user &quot;_bgplgd&quot;, unveil(2) the bgpctl(8) binary and restrict itself with pledge(2).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Do not daemonize. If this option is specified, <code>bgplgd</code> will run in the foreground and log to stderr.</dd> 
<dt><code>-p</code> <var>path</var></dt> 
<dd>Use <var>path</var> instead of bgpctl(8) to query <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).</dd> 
<dt><code>-S</code> <var>socket</var></dt> 
<dd>Use <var>socket</var> instead of the default /run/openbgpd/bgpd.rsock to communicate with <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8).</dd> 
<dt><code>-s</code> <var>socket</var></dt> 
<dd>Create and bind to alternative local socket at <var>socket</var>.</dd> 
<dt><code>-U</code> <var>user</var></dt> 
<dd>Change the owner of /run/bgplgd.sock to <var>user</var> and its primary group instead of the default www-data.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the version and exit.</dd>
</dl>
<p><code>bgplgd</code> provides the following API endpoints. Unless further specified the endpoints do not take any parameters:</p>

<dl> 
<dt>/interfaces</dt> 
<dd>Show the interface states.</dd> 
<dt>/memory</dt> 
<dd>Show RIB memory statistics.</dd> 
<dt>/metrics</dt> 
<dd>Output various statistics in OpenMetrics format.</dd> 
<dt>/neighbors</dt> 
<dd>Show detailed neighbors information. The output can be limited with the following parameters:  <dl> 
<dt><code>neighbor</code>=<var>peer</var></dt> 
<dd>Show information for a specific neighbor. <var>peer</var> may be the neighbor's address or description.</dd> 
<dt><code>group</code>=<var>name</var></dt> 
<dd>Show only entries from the specified peer group.</dd> </dl> </dd> 
<dt>/nexthops</dt> 
<dd>Show the list of BGP nexthops and the result of their validity check.</dd> 
<dt>/rib</dt> <dd style="width: auto;"> </dd> 
<dt>/rib/in</dt> <dd style="width: auto;"> </dd> 
<dt>/rib/out</dt> 
<dd>Show routes from the <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) Routing Information Base. For /rib/in the <var>Adj-RIB-In</var> will be queried and for /rib/out the <var>Adj-RIB-out</var>. The following parameters can be used to filter the output:  <dl> 
<dt><code>neighbor</code>=<var>peer</var></dt> 
<dd>Show information for a specific neighbor. <var>peer</var> may be the neighbor's address or description.</dd> 
<dt><code>group</code>=<var>name</var></dt> 
<dd>Show only entries from the specified peer group.</dd> 
<dt><code>as</code>=<var>number</var></dt> 
<dd>Show only entries with the specified source AS number.</dd> 
<dt><code>community</code>=<var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>ext-community</code>=<var>string</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>large-community</code>=<var>string</var></dt> 
<dd>Show only entries that match the specified community.</dd> 
<dt><code>af</code>=(<code>ipv4</code> | <code>ipv6</code> | <code>vpnv4</code> | <code>vpnv6</code>)</dt> 
<dd>Show only entries that match the specified address family.</dd> 
<dt><code>rib</code>=<var>name</var></dt> 
<dd>Show only entries from the RIB with name <var>name</var>. Can only be used with the /rib endpoint.</dd> 
<dt><code>ovs</code>=(<code>valid</code> | <code>not-found</code> | <code>invalid</code>)</dt> 
<dd>Show only prefixes that match the specified Origin Validation State.</dd> 
<dt><code>avs</code>=(<code>valid</code> | <code>invalid</code> | <code>unknown</code>)</dt> 
<dd>Show only prefixes that match the specified ASPA Validation State.</dd> 
<dt><code>best</code>=1</dt> 
<dd>Show only selected routes.</dd> 
<dt><code>error</code>=1</dt> 
<dd>Show only prefixes which are marked invalid and were treated as withdrawn.</dd> 
<dt><code>filtered</code>=1</dt> 
<dd>Show only prefixes which are marked filtered by the input filter.</dd> 
<dt><code>invalid</code>=1</dt> 
<dd>Show only prefixes which are not eligible.</dd> 
<dt><code>leaked</code>=1</dt> 
<dd>Show only prefixes where a route leak was detected.</dd> 
<dt><code>prefix</code>=<var>addr</var></dt> 
<dd>Show only entries that match prefix either as the best matching route or show the entry for this CIDR prefix.</dd> 
<dt><code>all</code>=1</dt> 
<dd>Show all entries in the specified prefix range.</dd> 
<dt><code>or-shorter</code>=1</dt> 
<dd>Show all entries covering and including the specified prefix.</dd> </dl> </dd> 
<dt>/rtr</dt> 
<dd>Show a list of all RTR sessions.</dd> 
<dt>/sets</dt> 
<dd>Show a list summarizing all roa-set, as-set, prefix-set, and origin-set tables.</dd> 
<dt>/summary</dt> 
<dd>Show a list of all neighbors, including information about the session state and message counters.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add the following to /etc/bgpd.conf to have <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8) open a second, restricted, control socket:</p>

<p><code>socket &quot;/run/openbgpd/bgpd.rsock&quot; restricted</code></p>
<p>An example setup in <a href="/docs/linux/man/8-httpd/">httpd</a>(8) is:</p> <pre>        location &quot;/bgplgd/*&quot; {
                fastcgi socket &quot;/run/bgplgd.sock&quot;
                request strip 1
        }</pre> <h2>SEE ALSO</h2>
<p>bgpctl(8), <a href="/docs/linux/man/8-bgpd/">bgpd</a>(8), <a href="/docs/linux/man/8-httpd/">httpd</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bgplgd</code> server first appeared in OpenBSD 7.2.</p> <h2>AUTHORS</h2>
<p>Claudio Jeker &lt;<a href="mailto:claudio@openbsd.org">claudio@openbsd.org</a>&gt;</p>
