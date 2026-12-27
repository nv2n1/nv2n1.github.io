---
title: "ocf_heartbeat_powervs-move-ip(7)"
name: "ocf_heartbeat_powervs-move-ip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_powervs-move-ip/"
description: "ocf_heartbeat_powervs-move-ip – Manages Power Virtual Server overlay IP routes."
---

<p>ocf_heartbeat_powervs-move-ip – Manages Power Virtual Server overlay IP routes.</p> <h2>SYNOPSIS</h2>
<pre><code>powervs-move-ip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to move an IP address from one Power Virtual Server instance to another.</p>
<p>Prerequisites: 1. Two-node cluster - Distributed across two PowerVS workspaces in separate data centers within the same region.</p>
<p>2. IBM Cloud API Key: - Create a service API key with privileges for both workspaces. - Save the key in a file and copy it to both cluster nodes using the same path and filename. - Reference the key file path in the resource definition.</p>
<p>For detailed guidance on high availability for SAP applications on PowerVS, visit: https://cloud.ibm.com/docs/sap?topic=sap-ha-overview.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>The virtual IP address is the destination address of a network route.</p><p>(required, string, no default)</p> <p><b>api_key</b></p>
<p>API Key or @API_KEY_FILE_PATH for IBM Cloud access. The API key content or the path of an API key file that is indicated by the @ symbol.</p><p>(required, string, no default)</p> <p><b>api_type</b></p>
<p>Connect to Power Virtual Server regional endpoints over a public or private network (public|private).</p><p>(required, string, default &quot;private&quot;)</p> <p><b>region</b></p>
<p>Region that represents the geographic area where the instance is located. The region is used to identify the Cloud API endpoint.</p><p>(required, string, no default)</p> <p><b>route_host_map</b></p>
<p>Map the hostname of the Power Virtual Server instance to the route CRN of the overlay IP route. Separate hostname and route CRN with a colon ':', separate different hostname and route CRN pairs with a semicolon ';'. Example: hostname1:route-crn-of-instance1;hostname2:route-crn-of-instance2</p><p>(required, string, no default)</p> <p><b>use_token_cache</b></p>
<p>Enable caching of the API access token in a local file to reduce authentication overhead.</p><p>(optional, string, default &quot;True&quot;)</p> <p><b>monitor_api</b></p>
<p>Enable enhanced monitoring by using Power Cloud API calls to verify route configuration correctness.</p><p>(optional, string, default &quot;False&quot;)</p> <p><b>device</b></p>
<p>Network adapter for the overlay IP address. The adapter must have the same name on all Power Virtual Server instances. If the `device` parameter is not specified, the IP alias is assigned to the interface whose configured IP address matches the route's next hop address.</p><p>(optional, string, no default)</p> <p><b>iflabel</b></p>
<p>A custom suffix for the IP address label. It is appended to the interface name in the format device:label. The full label must not exceed 15 characters.</p><p>(optional, string, no default)</p> <p><b>proxy</b></p>
<p>Proxy server used to access IBM Cloud API endpoints. The value must be a valid URL in the format 'http[s]://hostname:port'.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a powervs-move-ip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_powervs-move-ip ocf:heartbeat:powervs-move-ip \
  params \
    ip=<i>string</i> \
    api_key=<i>string</i> \
    api_type=&quot;private&quot; \
    region=<i>string</i> \
    route_host_map=<i>string</i> \
  op monitor timeout=&quot;60s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a powervs-move-ip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_powervs-move-ip ocf:heartbeat:powervs-move-ip \
  ip=<i>string</i> \
  api_key=<i>string</i> \
  api_type=&quot;private&quot; \
  region=<i>string</i> \
  route_host_map=<i>string</i> \
  op monitor timeout=&quot;60s&quot; interval=&quot;60s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
