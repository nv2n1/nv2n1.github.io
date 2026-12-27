---
title: "ocf_heartbeat_pgagent(7)"
name: "ocf_heartbeat_pgagent"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pgagent/"
description: "ocf_heartbeat_pgagent – Controls pgagent"
---

<p>ocf_heartbeat_pgagent – Controls pgagent</p> <h2>SYNOPSIS</h2>
<pre><code>pgagent [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a pgagent Resource Agent.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>connection_string</b></p>
<p>Connection string for pgagent.</p><p>(optional, string, default &quot;user=postgres host=/var/run/postgresql&quot;)</p> <p><b>user</b></p>
<p>User to run pgagent as.</p><p>(optional, string, default &quot;postgres&quot;)</p> <p><b>options</b></p>
<p>Options for pgagent.</p><p>(optional, string, default &quot;-r 1 -t 1&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 5s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 5s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a pgagent resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_pgagent ocf:heartbeat:pgagent \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a pgagent resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_pgagent ocf:heartbeat:pgagent \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
