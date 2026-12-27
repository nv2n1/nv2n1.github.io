---
title: "ocf_heartbeat_viparip(7)"
name: "ocf_heartbeat_viparip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_viparip/"
description: "ocf_heartbeat_VIPArip – Manages a virtual IP address through RIP2"
---

<p>ocf_heartbeat_VIPArip – Manages a virtual IP address through RIP2</p> <h2>SYNOPSIS</h2>
<pre><code>VIPArip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Virtual IP Address by RIP2 protocol. This script manages IP alias in different subnet with quagga/ripd. It can add an IP alias, or remove one.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>The IPv4 address in different subnet, for example &quot;192.168.1.1&quot;.</p><p>(unique, required, string, no default)</p> <p><b>nic</b></p>
<p>The nic for broadcast the route information. The ripd uses this nic to broadcast the route information to others</p><p>(optional, string, default &quot;eth0&quot;)</p> <p><b>zebra_binary</b></p>
<p>Absolute path to the zebra binary.</p><p>(optional, string, default &quot;/usr/sbin/zebra&quot;)</p> <p><b>ripd_binary</b></p>
<p>Absolute path to the ripd binary.</p><p>(optional, string, default &quot;/usr/sbin/ripd&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a VIPArip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_VIPArip ocf:heartbeat:VIPArip \
  params \
    ip=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;5s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a VIPArip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_VIPArip ocf:heartbeat:VIPArip \
  ip=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;5s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
