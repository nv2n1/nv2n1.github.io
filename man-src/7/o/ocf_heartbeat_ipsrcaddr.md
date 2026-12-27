---
title: "ocf_heartbeat_ipsrcaddr(7)"
name: "ocf_heartbeat_ipsrcaddr"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ipsrcaddr/"
description: "ocf_heartbeat_IPsrcaddr – Manages the preferred source address for outgoing IP packets"
---

<p>ocf_heartbeat_IPsrcaddr – Manages the preferred source address for outgoing IP packets</p> <h2>SYNOPSIS</h2>
<pre><code>IPsrcaddr [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for IPsrcaddr. It manages the preferred source address modification.</p>
<p>Note: DHCP should not be enabled for the interface serving the preferred source address. Enabling DHCP may result in unexpected behavior, such as the automatic addition of duplicate or conflicting routes. This may cause the IPsrcaddr resource to fail, or it may produce undesired behavior while the resource continues to run.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ipaddress</b></p>
<p>The IP address.</p><p>(required, string, no default)</p> <p><b>cidr_netmask</b></p>
<p>The netmask for the interface in CIDR format. (ie, 24), or in dotted quad notation 255.255.255.0).</p><p>(optional, string, no default)</p> <p><b>destination</b></p>
<p>The destination IP/subnet for the route (default: 0.0.0.0/0)</p><p>(optional, string, default &quot;0.0.0.0/0&quot;)</p> <p><b>proto</b></p>
<p>Proto to match when finding network. E.g. &quot;kernel&quot;.</p><p>(optional, string, no default)</p> <p><b>metric</b></p>
<p>Metric. Only needed if incorrect metric value is used.</p><p>(optional, string, no default)</p> <p><b>pref</b></p>
<p>IPv6 route preference (low, medium or high). Only needed if incorrect pref value is used.</p><p>(optional, string, no default)</p> <p><b>table</b></p>
<p>Table to modify and use for interface lookup. E.g. &quot;local&quot;.</p><p>The table has to have a route matching the &quot;destination&quot; parameter.</p>
<p>This can be used for policy based routing. See man <a href="/docs/linux/man/8-ip-rule/">ip-rule</a>(8).</p>
<p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a IPsrcaddr resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_IPsrcaddr ocf:heartbeat:IPsrcaddr \
  params \
    ipaddress=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a IPsrcaddr resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_IPsrcaddr ocf:heartbeat:IPsrcaddr \
  ipaddress=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
