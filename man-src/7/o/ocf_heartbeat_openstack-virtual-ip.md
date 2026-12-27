---
title: "ocf_heartbeat_openstack-virtual-ip(7)"
name: "ocf_heartbeat_openstack-virtual-ip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_openstack-virtual-ip/"
description: "ocf_heartbeat_openstack-virtual-ip – Move a virtual IP"
---

<p>ocf_heartbeat_openstack-virtual-ip – Move a virtual IP</p> <h2>SYNOPSIS</h2>
<pre><code>openstack-virtual-ip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to move a virtual IP address from an instance to another one by adding an allowed-address pair associated with an instance port. It relies on attributes given by openstack-info resource agent (openstack_ports, openstack_id attributes). The attribute called &quot;openstack_virtual_ip&quot; is updated.</p> <h2>SUPPORTED PARAMETERS</h2>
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
<p>Allow insecure connections</p><p>(optional, boolean, default false)</p> <p><b>ip</b></p>
<p>Virtual IP Address.</p><p>(required, string, no default)</p> <p><b>subnet_id</b></p>
<p>Subnet Identifier to use to attach the address.</p><p>(required, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 180s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 180s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 180s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a openstack-virtual-ip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_openstack-virtual-ip ocf:heartbeat:openstack-virtual-ip \
  params \
    ip=<i>string</i> \
    subnet_id=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a openstack-virtual-ip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_openstack-virtual-ip ocf:heartbeat:openstack-virtual-ip \
  ip=<i>string</i> \
  subnet_id=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
