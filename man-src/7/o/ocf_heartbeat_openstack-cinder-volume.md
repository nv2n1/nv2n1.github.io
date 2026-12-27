---
title: "ocf_heartbeat_openstack-cinder-volume(7)"
name: "ocf_heartbeat_openstack-cinder-volume"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_openstack-cinder-volume/"
description: "ocf_heartbeat_openstack-cinder-volume – Attach a cinder volume"
---

<p>ocf_heartbeat_openstack-cinder-volume – Attach a cinder volume</p> <h2>SYNOPSIS</h2>
<pre><code>openstack-cinder-volume [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent to attach a cinder volume to an instance. It relies on attributes given by openstack-info resource agent (openstack_id attribute).</p> <h2>SUPPORTED PARAMETERS</h2>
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
<p>Allow insecure connections</p><p>(optional, boolean, default false)</p> <p><b>volume_local_check</b></p>
<p>This option allows the cluster to monitor the cinder volume presence without calling the API.</p><p>(optional, boolean, default true)</p> <p><b>volume_id</b></p>
<p>Cinder volume identifier to use to attach the block storage.</p><p>(required, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a openstack-cinder-volume resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_openstack-cinder-volume ocf:heartbeat:openstack-cinder-volume \
  params \
    volume_id=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a openstack-cinder-volume resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_openstack-cinder-volume ocf:heartbeat:openstack-cinder-volume \
  volume_id=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;180s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
