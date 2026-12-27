---
title: "ocf_heartbeat_ipsec(7)"
name: "ocf_heartbeat_ipsec"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ipsec/"
description: "ocf_heartbeat_ipsec – Handles IPSEC tunnels for VIPs"
---

<p>ocf_heartbeat_ipsec – Handles IPSEC tunnels for VIPs</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec [start | stop | monitor | meta-data]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Resource Agent to manage IPSEC tunnels associated with a Virtual IP Address. It's meant to be collocated with a specific VIP, and will manage setting up or down a specific tunnel.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>tunnel</b></p>
<p>The name of the tunnel to be monitored.</p><p>(unique, required, string, no default)</p> <p><b>vip</b></p>
<p>Virtual IP address that the tunnel is using.</p><p>(unique, required, string, no default)</p> <p><b>confdir</b></p>
<p>The directory where the IPSEC tunnel configurations can be found.</p><p>(optional, string, default &quot;/etc/ipsec.d/&quot;)</p> <p><b>fallbacktunnel</b></p>
<p>The name of the tunnel to fall back to when the main tunnel is put down.</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ipsec resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ipsec ocf:heartbeat:ipsec \
  params \
    tunnel=<i>string</i> \
    vip=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ipsec resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ipsec ocf:heartbeat:ipsec \
  tunnel=<i>string</i> \
  vip=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
