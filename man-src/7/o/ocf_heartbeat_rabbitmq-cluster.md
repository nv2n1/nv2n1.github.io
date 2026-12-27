---
title: "ocf_heartbeat_rabbitmq-cluster(7)"
name: "ocf_heartbeat_rabbitmq-cluster"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_rabbitmq-cluster/"
description: "ocf_heartbeat_rabbitmq-cluster – rabbitmq clustered"
---

<p>ocf_heartbeat_rabbitmq-cluster – rabbitmq clustered</p> <h2>SYNOPSIS</h2>
<pre><code>rabbitmq-cluster [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Starts cloned rabbitmq cluster instance. NB: note that this RA cannot be spawned across a mix of pacemaker and pacemaker-remote nodes. Only on pacemaker *or* pacemaker-remote nodes exclusively.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>set_policy</b></p>
<p>Policy string to pass to 'rabbitmqctl set_policy' right after bootstrapping the first rabbitmq instance.</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 100s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 40s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a rabbitmq-cluster resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_rabbitmq-cluster ocf:heartbeat:rabbitmq-cluster \
  op monitor timeout=&quot;40s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a rabbitmq-cluster resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_rabbitmq-cluster ocf:heartbeat:rabbitmq-cluster \
  op monitor timeout=&quot;40s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
