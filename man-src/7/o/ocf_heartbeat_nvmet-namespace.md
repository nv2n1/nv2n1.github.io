---
title: "ocf_heartbeat_nvmet-namespace(7)"
name: "ocf_heartbeat_nvmet-namespace"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nvmet-namespace/"
description: "ocf_heartbeat_nvmet-namespace – NVMe-oF target export agent"
---

<p>ocf_heartbeat_nvmet-namespace – NVMe-oF target export agent</p> <h2>SYNOPSIS</h2>
<pre><code>nvmet-namespace [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages NVMe-oF namespaces. An NVMe-oF namespace is part of an NVMe-oF target. A namespace must be created after the subsystem. It is similar in concept to the LUN of an iSCSI target.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>nqn</b></p>
<p>The NVMe Qualified Name (NQN) is used to identify the remote NVMe storage target. It is similar to an iSCSI Qualified Name (IQN). While it is a free-form string, you should follow the convention: nqn.2014-08.com.vendor:nvme:nvm-subsystem-sn-12345 You need to refer here to the NQN of an NVMe Subsystem your created with the NVMeSubsystem resource agent.</p><p>(unique, required, string, no default)</p> <p><b>namespace_id</b></p>
<p>The NVMe namespace id (number).</p><p>(unique, optional, integer, default 1)</p> <p><b>backing_path</b></p>
<p>The full path to the block device or file that should be exposed through this namespace.</p><p>(required, string, no default)</p> <p><b>uuid</b></p>
<p>The UUID that should be exposed by NVMe. Create it using uuidgen. This is necessary for the initiators to accept the namespace from the new server after failover.</p><p>(unique, required, string, no default)</p> <p><b>nguid</b></p>
<p>NGUID stands for Namespace Globally Unique Identifier. Seems to be optional, looks like e.g. VMWare ESXi7 uses it to identify namespaces. Use 'uuidgen' to create it.</p><p>(unique, optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a nvmet-namespace resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nvmet-namespace ocf:heartbeat:nvmet-namespace \
  params \
    nqn=<i>string</i> \
    backing_path=<i>string</i> \
    uuid=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nvmet-namespace resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nvmet-namespace ocf:heartbeat:nvmet-namespace \
  nqn=<i>string</i> \
  backing_path=<i>string</i> \
  uuid=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
