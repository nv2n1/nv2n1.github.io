---
title: "ocf_heartbeat_clvm(7)"
name: "ocf_heartbeat_clvm"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_clvm/"
description: "ocf_heartbeat_clvm – clvmd"
---

<p>ocf_heartbeat_clvm – clvmd</p> <h2>SYNOPSIS</h2>
<pre><code>clvm [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This agent manages the clvmd daemon.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>with_cmirrord</b></p>
<p>Start with cmirrord (cluster mirror log daemon).</p><p>(optional, boolean, default false)</p> <p><b>daemon_options</b></p>
<p>Options to clvmd. Refer to clvmd.8 for detailed descriptions.</p><p>(optional, string, default &quot;-d0&quot;)</p> <p><b>activate_vgs</b></p>
<p>Whether or not to activate all cluster volume groups after starting the clvmd or not. Note that clustered volume groups will always be deactivated before the clvmd stops regardless of what this option is set to.</p><p>(optional, boolean, default true)</p> <p><b>exclusive</b></p>
<p>If set, only exclusive volume groups will be monitored.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 90s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a clvm resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_clvm ocf:heartbeat:clvm \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a clvm resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_clvm ocf:heartbeat:clvm \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
