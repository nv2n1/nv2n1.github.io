---
title: "ocf_heartbeat_ipv6addr(7)"
name: "ocf_heartbeat_ipv6addr"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ipv6addr/"
description: "ocf_heartbeat_IPv6addr – Manages IPv6 aliases"
---

<p>ocf_heartbeat_IPv6addr – Manages IPv6 aliases</p> <h2>SYNOPSIS</h2>
<pre><code>IPv6addr [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages IPv6 alias IPv6 addresses,It can add an IP6 alias, or remove one.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ipv6addr</b></p>
<p>The IPv6 address this RA will manage</p><p>(required, string, no default)</p> <p><b>cidr_netmask</b></p>
<p>The netmask for the interface in CIDR format. (ie, 24). The value of this parameter overwrites the value of _prefix_ of ipv6addr parameter.</p><p>(optional, string, no default)</p> <p><b>nic</b></p>
<p>The base network interface on which the IPv6 address will be brought online.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 15s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 15s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 15s. Suggested interval: 15s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 15s. Suggested interval: 15s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a IPv6addr resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_IPv6addr ocf:heartbeat:IPv6addr \
  params \
    ipv6addr=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;15s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a IPv6addr resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_IPv6addr ocf:heartbeat:IPv6addr \
  ipv6addr=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;15s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
