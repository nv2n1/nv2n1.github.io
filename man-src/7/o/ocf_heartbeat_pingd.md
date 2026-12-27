---
title: "ocf_heartbeat_pingd(7)"
name: "ocf_heartbeat_pingd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pingd/"
description: "ocf_heartbeat_pingd – Monitors connectivity to specific hosts or IP addresses (\"ping nodes\") (deprecated)"
---

<p>ocf_heartbeat_pingd – Monitors connectivity to specific hosts or IP addresses (&quot;ping nodes&quot;) (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>pingd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Deprecation warning: This agent is deprecated and may be removed from a future release. See the ocf:pacemaker:pingd resource agent for a supported alternative. -- This is a pingd Resource Agent. It records (in the CIB) the current number of ping nodes a node can connect to.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pidfile</b></p>
<p>PID file</p><p>(optional, string, default &quot;/run/resource-agents/pingd-RESOURCE_ID&quot;)</p> <p><b>user</b></p>
<p>The user we want to run pingd as</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>dampen</b></p>
<p>The time to wait (dampening) further changes occur</p><p>(optional, integer, default 1s)</p> <p><b>set</b></p>
<p>The name of the instance_attributes set to place the value in. Rarely needs to be specified.</p><p>(optional, integer, no default)</p> <p><b>name</b></p>
<p>The name of the attributes to set. This is the name to be used in the constraints.</p><p>(optional, integer, default pingd)</p> <p><b>section</b></p>
<p>The section place the value in. Rarely needs to be specified.</p><p>(optional, integer, no default)</p> <p><b>multiplier</b></p>
<p>The number by which to multiply the number of connected ping nodes by</p><p>(optional, integer, no default)</p> <p><b>host_list</b></p>
<p>The list of ping nodes to count. Defaults to all configured ping nodes. Rarely needs to be specified.</p><p>(optional, integer, no default)</p> <p><b>ignore_deprecation</b></p>
<p>If set to true, suppresses the deprecation warning for this agent.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a pingd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_pingd ocf:heartbeat:pingd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a pingd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_pingd ocf:heartbeat:pingd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
