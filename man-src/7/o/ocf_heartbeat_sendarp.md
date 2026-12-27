---
title: "ocf_heartbeat_sendarp(7)"
name: "ocf_heartbeat_sendarp"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sendarp/"
description: "ocf_heartbeat_SendArp – Broadcasts unsolicited ARP announcements"
---

<p>ocf_heartbeat_SendArp – Broadcasts unsolicited ARP announcements</p> <h2>SYNOPSIS</h2>
<pre><code>SendArp [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This RA can be used _instead_ of the IPaddr2 or IPaddr RA to send gratuitous ARP for an IP address on a given interface, without adding the address to that interface. For example, if for some reason you wanted to send gratuitous ARP for addresses managed by IPaddr2 or IPaddr on an additional interface.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>The IP address for sending ARP packet.</p><p>(required, string, no default)</p> <p><b>nic</b></p>
<p>The NIC for sending ARP packet.</p><p>(required, string, no default)</p> <p><b>background</b></p>
<p>Send ARPs in background. Set to false if you want to test if sending ARPs succeeded.</p><p>(optional, boolean, default true)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a SendArp resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_SendArp ocf:heartbeat:SendArp \
  params \
    ip=<i>string</i> \
    nic=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a SendArp resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_SendArp ocf:heartbeat:SendArp \
  ip=<i>string</i> \
  nic=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
