---
title: "ocf_heartbeat_iface-vlan(7)"
name: "ocf_heartbeat_iface-vlan"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iface-vlan/"
description: "ocf_heartbeat_iface-vlan – Manages VLAN network interfaces."
---

<p>ocf_heartbeat_iface-vlan – Manages VLAN network interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>iface-vlan [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource manages VLAN network interfaces. It can add, remove, configure VLANs.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>vlan_interface</b></p>
<p>Define the interface where VLAN should be attached.</p><p>(required, string, no default)</p> <p><b>vlan_id</b></p>
<p>Define the VLAN ID. It has to be a value between 0 and 4094.</p><p>(required, integer, no default)</p> <p><b>vlan_name</b></p>
<p>Define the name of the VLAN interface (max 15 charaters).</p><p>(unique, optional, string, default &quot;.&quot;)</p> <p><b>vlan_reorder_hdr</b></p>
<p>Enable or disable header reordering.</p><p>(optional, boolean, default 1)</p> <p><b>vlan_gvrp</b></p>
<p>Enable or disable GARP VLAN registration protocol.</p><p>(optional, boolean, default 0)</p> <p><b>vlan_mvrp</b></p>
<p>Enable or disable Multiple VLAN Registration Protocol. Please note that most distributions do not ship a version of iproute2 that supports mvrp yet, even if the kernel has support for it. Check output of link add type vlan --help in the FLAG section to verify if mvrp support is available.</p><p>(optional, boolean, default 0)</p> <p><b>vlan_loose_binding</b></p>
<p>Enable or disable VLAN loose bind. By default the VLAN interface admin status (UP/DOWN) follows the underneath interface status. Enabling loose bind allows the VLAN to disconnect from the interface status. Be very careful that enabling loose binding could invalidate this agent monitor operations. Please note that most distributions do not ship a version of iproute2 that supports loose_binding yet, even if the kernel has support for it. Check output of link add type vlan --help in the FLAG section to verify if loose_binding support is available.</p><p>(optional, boolean, default 0)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a iface-vlan resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iface-vlan ocf:heartbeat:iface-vlan \
  params \
    vlan_interface=<i>string</i> \
    vlan_id=<i>integer</i> \
  op monitor timeout=&quot;20s&quot; depth=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iface-vlan resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iface-vlan ocf:heartbeat:iface-vlan \
  vlan_interface=<i>string</i> \
  vlan_id=<i>integer</i> \
  op monitor timeout=&quot;20s&quot; OCF_CHECK_LEVEL=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
