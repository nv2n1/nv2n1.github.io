---
title: "ocf_heartbeat_evmsscc(7)"
name: "ocf_heartbeat_evmsscc"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_evmsscc/"
description: "ocf_heartbeat_EvmsSCC – Manages EVMS Shared Cluster Containers (SCCs) (deprecated)"
---

<p>ocf_heartbeat_EvmsSCC – Manages EVMS Shared Cluster Containers (SCCs) (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>EvmsSCC [start | stop | status | monitor | meta-data]</code></pre><h2>DESCRIPTION</h2>
<p>Deprecation warning: EVMS is no longer actively maintained and should not be used. This agent is deprecated and may be removed from a future release. -- Resource script for EVMS shared cluster container. It runs evms_activate on one node in the cluster.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ignore_deprecation</b></p>
<p>If set to true, suppresses the deprecation warning for this agent.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>notify</b></p>
<p>Suggested minimum timeout: 60s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a EvmsSCC resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_EvmsSCC ocf:heartbeat:EvmsSCC \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a EvmsSCC resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_EvmsSCC ocf:heartbeat:EvmsSCC \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
