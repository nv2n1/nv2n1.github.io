---
title: "ocf_heartbeat_iface-macvlan(7)"
name: "ocf_heartbeat_iface-macvlan"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iface-macvlan/"
description: "ocf_heartbeat_iface-macvlan – Manages MACVLAN network interfaces."
---

<p>ocf_heartbeat_iface-macvlan – Manages MACVLAN network interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>iface-macvlan [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource manages MACVLAN network interfaces. It can add, remove, configure MACVLANs.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>device</b></p>
<p>Define the interface where MACVLAN should be attached.</p><p>(required, string, no default)</p> <p><b>name</b></p>
<p>Define the MACVLAN NAME. It has to be a valid interface name (max 15 characters).</p><p>(unique, required, string, no default)</p> <p><b>mode</b></p>
<p>Define the name of the MACVLAN mode (currently only bridge is supported).</p><p>(optional, string, default &quot;bridge&quot;)</p> <p><b>mac</b></p>
<p>Set the interface MAC address explicitly.</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a iface-macvlan resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iface-macvlan ocf:heartbeat:iface-macvlan \
  params \
    device=<i>string</i> \
    name=<i>string</i> \
  op monitor timeout=&quot;20s&quot; depth=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iface-macvlan resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iface-macvlan ocf:heartbeat:iface-macvlan \
  device=<i>string</i> \
  name=<i>string</i> \
  op monitor timeout=&quot;20s&quot; OCF_CHECK_LEVEL=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
