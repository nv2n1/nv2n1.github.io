---
title: "ocf_heartbeat_nvmet-port(7)"
name: "ocf_heartbeat_nvmet-port"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nvmet-port/"
description: "ocf_heartbeat_nvmet-port – NVMe-oF target export agent"
---

<p>ocf_heartbeat_nvmet-port – NVMe-oF target export agent</p> <h2>SYNOPSIS</h2>
<pre><code>nvmet-port [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages NVMe-oF ports. An NVMe-oF port is part of an NVMe-oF target. A port must be created after the subsystem. It exposes one or multiple subsystem(s) including the enclosed namespace(s) to the network.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>port_id</b></p>
<p>The NVMe port number is a 16 bit number.</p><p>(unique, optional, integer, default 0)</p> <p><b>type</b></p>
<p>The NVMe transport type. Should be one of 'tcp', 'rdma', 'fc' or 'loop'.</p><p>(optional, string, default &quot;tcp&quot;)</p> <p><b>addr_fam</b></p>
<p>The address family of the address. Should be 'ipv4', 'ipv6' or 'fc'.</p><p>(optional, string, default &quot;ipv4&quot;)</p> <p><b>svcid</b></p>
<p>The transport service identifier. The TCP/IP port number this target binds to, or its RDMA protocol equivalent.</p><p>(optional, integer, default 4420)</p> <p><b>addr</b></p>
<p>The transport address. The TCP/IP address this targets binds to, or its RDMA protocol equivalent.</p><p>(required, string, no default)</p> <p><b>nqns</b></p>
<p>A space-separated list of NQNs that should be exported through this NVMe-oF-Target port. This list needs to have at least one entry.</p><p>(required, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a nvmet-port resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nvmet-port ocf:heartbeat:nvmet-port \
  params \
    addr=<i>string</i> \
    nqns=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nvmet-port resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nvmet-port ocf:heartbeat:nvmet-port \
  addr=<i>string</i> \
  nqns=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
