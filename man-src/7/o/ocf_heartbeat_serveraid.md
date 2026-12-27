---
title: "ocf_heartbeat_serveraid(7)"
name: "ocf_heartbeat_serveraid"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_serveraid/"
description: "ocf_heartbeat_ServeRAID – Enables and disables shared ServeRAID merge groups"
---

<p>ocf_heartbeat_ServeRAID – Enables and disables shared ServeRAID merge groups</p> <h2>SYNOPSIS</h2>
<pre><code>ServeRAID [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for ServeRAID. It enables/disables shared ServeRAID merge groups.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>serveraid</b></p>
<p>The adapter number of the ServeRAID adapter.</p><p>(required, integer, no default)</p> <p><b>mergegroup</b></p>
<p>The logical drive under consideration.</p><p>(required, integer, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 40s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 40s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ServeRAID resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ServeRAID ocf:heartbeat:ServeRAID \
  params \
    serveraid=<i>integer</i> \
    mergegroup=<i>integer</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ServeRAID resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ServeRAID ocf:heartbeat:ServeRAID \
  serveraid=<i>integer</i> \
  mergegroup=<i>integer</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
