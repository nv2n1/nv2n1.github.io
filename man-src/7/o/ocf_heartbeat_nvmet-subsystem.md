---
title: "ocf_heartbeat_nvmet-subsystem(7)"
name: "ocf_heartbeat_nvmet-subsystem"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nvmet-subsystem/"
description: "ocf_heartbeat_nvmet-subsystem – NVMe-oF target export agent"
---

<p>ocf_heartbeat_nvmet-subsystem – NVMe-oF target export agent</p> <h2>SYNOPSIS</h2>
<pre><code>nvmet-subsystem [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages NVMe-oF subsystems. An NVMe-oF subsystem is part of an NVMe-oF target. A subsystem must be created first, before namespace(s) and port(s).</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>nqn</b></p>
<p>The NVMe Qualified Name (NQN) is used to identify the remote NVMe storage target. It is similar to an iSCSI Qualified Name (IQN). While it is a free-form string, you should follow the convention: nqn.2014-08.com.vendor:nvme:nvm-subsystem-sn-12345</p><p>(unique, required, string, no default)</p> <p><b>allowed_initiators</b></p>
<p>Allowed initiators. A space-separated list of initiators allowed to connect to this target. Initiators are identified by their NQN. If the list is empty, any initiator will be allowed to connect.</p><p>(optional, string, no default)</p> <p><b>serial</b></p>
<p>The serial of the subsystem. Set it to a random 16 character hex value. Use hexdump -n 8 -e '4/4 &quot;%08x&quot; 1 &quot;\n&quot;' /dev/urandom</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a nvmet-subsystem resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nvmet-subsystem ocf:heartbeat:nvmet-subsystem \
  params \
    nqn=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nvmet-subsystem resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nvmet-subsystem ocf:heartbeat:nvmet-subsystem \
  nqn=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
