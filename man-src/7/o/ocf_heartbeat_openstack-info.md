---
title: "ocf_heartbeat_openstack-info(7)"
name: "ocf_heartbeat_openstack-info"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_openstack-info/"
description: "ocf_heartbeat_openstack-info – Records various node attributes in the CIB"
---

<p>ocf_heartbeat_openstack-info – Records various node attributes in the CIB</p> <h2>SYNOPSIS</h2>
<pre><code>openstack-info [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF resource agent to set attributes from Openstack instance details. It records (in the CIB) various attributes of a node. Sample output: openstack_az : nova openstack_flavor : c1.small openstack_id : 60ac4343-5828-49b1-8aac-7c69b1417f31 openstack_ports : 7960d889-9750-4160-bf41-c69a41ad72d9:96530d18-57a3-4718-af32-30f2a74c22a2,b0e55a06-bd75-468d-8baa-22cfeb65799f:a55ae917-8016-4b1e-8ffa-04311b9dc7d6</p>
<p>The layout of openstack_ports is a comma-separated list of tuples &quot;subnet_id:port_id&quot;.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>cloud</b></p>
<p>Openstack cloud (from ~/.config/openstack/clouds.yaml or /etc/openstack/clouds.yaml).</p><p>(optional, string, no default)</p> <p><b>openrc</b></p>
<p>Openstack credentials as openrc file from api_access/openrc.</p><p>(optional, string, no default)</p> <p><b>auth_url</b></p>
<p>Keystone Auth URL</p><p>(optional, string, no default)</p> <p><b>username</b></p>
<p>Username.</p><p>(optional, string, no default)</p> <p><b>password</b></p>
<p>Password.</p><p>(optional, string, no default)</p> <p><b>project_name</b></p>
<p>Keystone Project.</p><p>(optional, string, no default)</p> <p><b>user_domain_name</b></p>
<p>Keystone User Domain Name.</p><p>(optional, string, default &quot;Default&quot;)</p> <p><b>project_domain_name</b></p>
<p>Keystone Project Domain Name.</p><p>(optional, string, default &quot;Default&quot;)</p> <p><b>openstackcli</b></p>
<p>Path to command line tools for openstack.</p><p>(optional, string, default &quot;/usr/bin/openstack&quot;)</p> <p><b>insecure</b></p>
<p>Allow insecure connections</p><p>(optional, boolean, default false)</p> <p><b>pidfile</b></p>
<p>PID file</p><p>(optional, string, default &quot;/run/resource-agents/OSInfo-&quot;)</p> <p><b>delay</b></p>
<p>Interval to allow values to stabilize</p><p>(optional, string, default &quot;0&quot;)</p> <p><b>curlcli</b></p>
<p>Path to command line cURL binary.</p><p>(optional, string, default &quot;/usr/bin/curl&quot;)</p> <p><b>pythoncli</b></p>
<p>Path to command line Python interpreter.</p><p>(optional, string, default &quot;/usr/bin/python3&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 180s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 180s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a openstack-info resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_openstack-info ocf:heartbeat:openstack-info \
  op monitor timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a openstack-info resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_openstack-info ocf:heartbeat:openstack-info \
  op monitor timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
