---
title: "ocf_heartbeat_stateful(7)"
name: "ocf_heartbeat_stateful"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_stateful/"
description: "ocf_heartbeat_Stateful – Example stateful resource agent"
---

<p>ocf_heartbeat_Stateful – Example stateful resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>Stateful [start | stop | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is an example resource agent that implements two states</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>state</b></p>
<p>Location to store the resource state in</p><p>(unique, optional, string, default &quot;/run/resource-agents/Stateful-RESOURCE_ID.state&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 20s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Stateful resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Stateful ocf:heartbeat:Stateful \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre>  <pre>ms ms_Stateful p_Stateful \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Stateful resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Stateful ocf:heartbeat:Stateful \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
