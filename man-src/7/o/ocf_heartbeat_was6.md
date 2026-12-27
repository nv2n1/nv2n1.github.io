---
title: "ocf_heartbeat_was6(7)"
name: "ocf_heartbeat_was6"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_was6/"
description: "ocf_heartbeat_WAS6 – Manages a WebSphere Application Server 6 instance"
---

<p>ocf_heartbeat_WAS6 – Manages a WebSphere Application Server 6 instance</p> <h2>SYNOPSIS</h2>
<pre><code>WAS6 [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for WAS6. It manages a Websphere Application Server (WAS6) as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>profile</b></p>
<p>The WAS profile name.</p><p>(optional, string, default &quot;default&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 300s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a WAS6 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_WAS6 ocf:heartbeat:WAS6 \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a WAS6 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_WAS6 ocf:heartbeat:WAS6 \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
