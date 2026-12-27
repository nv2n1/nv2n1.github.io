---
title: "ocf_heartbeat_was(7)"
name: "ocf_heartbeat_was"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_was/"
description: "ocf_heartbeat_WAS – Manages a WebSphere Application Server instance"
---

<p>ocf_heartbeat_WAS – Manages a WebSphere Application Server instance</p> <h2>SYNOPSIS</h2>
<pre><code>WAS [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for WAS. It manages a Websphere Application Server (WAS) as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>The WAS-configuration file.</p><p>(optional, string, default &quot;/usr/WebSphere/AppServer/config/server-cfg.xml&quot;)</p> <p><b>port</b></p>
<p>The WAS-(snoop)-port-number.</p><p>(optional, integer, default 9080)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a WAS resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_WAS ocf:heartbeat:WAS \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a WAS resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_WAS ocf:heartbeat:WAS \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
