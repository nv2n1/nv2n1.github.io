---
title: "ocf_heartbeat_powervs-subnet(7)"
name: "ocf_heartbeat_powervs-subnet"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_powervs-subnet/"
description: "ocf_heartbeat_powervs-subnet – Manages moving a Power Virtual Server subnet"
---

<p>ocf_heartbeat_powervs-subnet – Manages moving a Power Virtual Server subnet</p> <h2>SYNOPSIS</h2>
<pre><code>powervs-subnet [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to move a Power Virtual Server subnet and its IP address from one virtual server instance to another. The prerequisites for the use of this resource agent are as follows:</p>
<p>1. Red Hat Enterprise Linux 9.2 or higher: Install with @server group to ensure that NetworkManager settings are correct. Verify that the NetworkManager-config-server package is installed.</p>
<p>2. A two-node cluster that is distributed across two different Power Virtual Server workspaces in two data centers in a region.</p>
<p>3. IBM Cloud API Key: Create a service API key that is privileged for both Power Virtual Server workspaces. Save the service API key in a file and copy the file to both cluster nodes. Use same filename and directory location on both cluster nodes. Reference the path to the key file in the resource definition.</p>
<p>For comprehensive documentation on implementing high availability for SAP applications on IBM Power Virtual Server, visit https://cloud.ibm.com/docs/sap?topic=sap-ha-overview.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>IP address within the subnet. The IP address moves together with the subnet.</p><p>(required, string, no default)</p> <p><b>cidr</b></p>
<p>Classless Inter-Domain Routing (CIDR) of the subnet.</p><p>(required, string, no default)</p> <p><b>subnet_name</b></p>
<p>Name of the subnet. If not specified, CIDR is used as name.</p><p>(optional, string, no default)</p> <p><b>api_type</b></p>
<p>Connect to Power Virtual Server regional endpoints over a public or private network (public|private).</p><p>(optional, string, default &quot;private&quot;)</p> <p><b>region</b></p>
<p>Region that represents the geographic area where the instance is located. The region is used to identify the Cloud API endpoint.</p><p>(required, string, no default)</p> <p><b>api_key</b></p>
<p>API Key or @API_KEY_FILE_PATH for IBM Cloud access. The API key content or the path of an API key file that is indicated by the @ symbol.</p><p>(required, string, no default)</p> <p><b>crn_host_map</b></p>
<p>Map the hostname of the Power Virtual Server instance to the CRN of the Power Virtual Server workspaces hosting the instance. Separate hostname and CRN with a colon ':', separate different hostname and CRN pairs with a semicolon ';'. Example: hostname01:CRN-of-Instance01;hostname02:CRN-of-Instance02</p><p>(required, string, no default)</p> <p><b>vsi_host_map</b></p>
<p>Map the hostname of the Power Virtual Server instance to its instance id. Separate hostname and instance id with a colon ':', separate different hostname and instance id pairs with a semicolon ';'. Example: hostname01:instance-id-01;hostname02:instance-id-02</p><p>(required, string, no default)</p> <p><b>proxy</b></p>
<p>Proxy server to access IBM Cloud API endpoints.</p><p>(optional, string, no default)</p> <p><b>jumbo</b></p>
<p>Create a Power Virtual Server subnet with an MTU size of 9000 (true|false).</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>route_table</b></p>
<p>ID of the route table for the interface. Default is 500.</p><p>(optional, string, default &quot;500&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 900s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 450s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 300s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a powervs-subnet resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_powervs-subnet ocf:heartbeat:powervs-subnet \
  params \
    ip=<i>string</i> \
    cidr=<i>string</i> \
    region=<i>string</i> \
    api_key=<i>string</i> \
    crn_host_map=<i>string</i> \
    vsi_host_map=<i>string</i> \
  op monitor timeout=&quot;60s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a powervs-subnet resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_powervs-subnet ocf:heartbeat:powervs-subnet \
  ip=<i>string</i> \
  cidr=<i>string</i> \
  region=<i>string</i> \
  api_key=<i>string</i> \
  crn_host_map=<i>string</i> \
  vsi_host_map=<i>string</i> \
  op monitor timeout=&quot;60s&quot; interval=&quot;60s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
