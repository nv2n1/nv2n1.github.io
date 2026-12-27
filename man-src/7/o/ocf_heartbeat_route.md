---
title: "ocf_heartbeat_route(7)"
name: "ocf_heartbeat_route"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_route/"
description: "ocf_heartbeat_Route – Manages network routes"
---

<p>ocf_heartbeat_Route – Manages network routes</p> <h2>SYNOPSIS</h2>
<pre><code>Route [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Enables and disables network routes.</p>
<p>Supports host and net routes, routes via a gateway address, and routes using specific source addresses.</p>
<p>This resource agent is useful if a node's routing table needs to be manipulated based on node role assignment.</p>
<p>Consider the following example use case:</p>
<p>- One cluster node serves as an IPsec tunnel endpoint.</p>
<p>- All other nodes use the IPsec tunnel to reach hosts in a specific remote network.</p>
<p>Then, here is how you would implement this scheme making use of the Route resource agent:</p>
<p>- Configure an ipsec LSB resource.</p>
<p>- Configure a cloned Route OCF resource.</p>
<p>- Create an order constraint to ensure that ipsec is started before Route.</p>
<p>- Create a colocation constraint between the ipsec and Route resources, to make sure no instance of your cloned Route resource is started on the tunnel endpoint itself.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>destination</b></p>
<p>The destination network (or host) to be configured for the route. Specify the netmask suffix in CIDR notation (e.g. &quot;/24&quot;). If no suffix is given, a host route will be created. Specify &quot;0.0.0.0/0&quot; or &quot;default&quot; if you want this resource to set the system default route.</p><p>(unique, required, string, no default)</p> <p><b>device</b></p>
<p>The outgoing network device to use for this route.</p><p>(optional, string, no default)</p> <p><b>gateway</b></p>
<p>The gateway IP address to use for this route.</p><p>(optional, string, no default)</p> <p><b>source</b></p>
<p>The source IP address to be configured for the route.</p><p>(optional, string, no default)</p> <p><b>table</b></p>
<p>The routing table to be configured for the route.</p><p>(optional, string, no default)</p> <p><b>family</b></p>
<p>The address family to be used for the route ip4 IP version 4 ip6 IP version 6 detect Detect from 'destination' address.</p><p>(optional, string, default &quot;detect&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Route resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Route ocf:heartbeat:Route \
  params \
    destination=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Route resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Route ocf:heartbeat:Route \
  destination=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
