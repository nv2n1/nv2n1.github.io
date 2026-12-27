---
title: "ocf_heartbeat_evmsd(7)"
name: "ocf_heartbeat_evmsd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_evmsd/"
description: "ocf_heartbeat_Evmsd – Controls clustered EVMS volume management (deprecated)"
---

<p>ocf_heartbeat_Evmsd – Controls clustered EVMS volume management (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>Evmsd [start | stop | monitor | meta-data]</code></pre><h2>DESCRIPTION</h2>
<p>Deprecation warning: EVMS is no longer actively maintained and should not be used. This agent is deprecated and may be removed from a future release. -- This is a Evmsd Resource Agent.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ignore_deprecation</b></p>
<p>If set to true, suppresses the deprecation warning for this agent.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Evmsd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Evmsd ocf:heartbeat:Evmsd \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Evmsd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Evmsd ocf:heartbeat:Evmsd \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
