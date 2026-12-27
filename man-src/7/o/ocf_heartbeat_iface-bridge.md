---
title: "ocf_heartbeat_iface-bridge(7)"
name: "ocf_heartbeat_iface-bridge"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iface-bridge/"
description: "ocf_heartbeat_iface-bridge – Manages Bridge network interfaces."
---

<p>ocf_heartbeat_iface-bridge – Manages Bridge network interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>iface-bridge [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource manages Bridge network interfaces. It can add, remove, configure bridges and spanning-tree.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>bridge_name</b></p>
<p>Define the name of the bridge (max 15 charaters).</p><p>(unique, required, string, no default)</p> <p><b>bridge_slaves</b></p>
<p>Define the list of interfaces, space separated, to add to the bridge. The list can be empty.</p><p>(unique, optional, string, no default)</p> <p><b>bridge_ageing</b></p>
<p>Set the ethernet (MAC) address ageing time in seconds.</p><p>(optional, integer, no default)</p> <p><b>port_hairpin</b></p>
<p>Set hairpin forwarding mode. A list of ports that should have hairpin enabled can be specified using the following Example: eth0 eth1</p><p>(optional, string, no default)</p> <p><b>stp</b></p>
<p>Enable or disable Spanning Tree Protocol on the bridge.</p><p>(optional, boolean, default false)</p> <p><b>stp_bridgeprio</b></p>
<p>Set the bridge's priority to defined value. The priority value is a number between 0 and 65535), and has no dimension. Lower priority values are preferred. The bridge with the lowest priority will be elected as root bridge.</p><p>(optional, integer, no default)</p> <p><b>stp_fd</b></p>
<p>Set the bridge forward delay (in seconds).</p><p>(optional, integer, default 0)</p> <p><b>stp_maxage</b></p>
<p>Set the bridge maximum message age (in seconds).</p><p>(optional, integer, no default)</p> <p><b>stp_hello</b></p>
<p>Set the bridge hello time (in seconds).</p><p>(optional, integer, no default)</p> <p><b>stp_pathcost</b></p>
<p>Set the port cost. This is a dimensionless metric. A list of port/cost can be specified using the following format: unpromoted cost unpromoted cost. Example: eth0 100 eth1 1000</p><p>(optional, string, no default)</p> <p><b>stp_portprio</b></p>
<p>Set the port priority. This is a number between 0 and 63. brctl man page reports a value between 0 and 255, but tests show a limit of 63 on a live system. This metric is used in the designated port and root port selection algorithms. A list of port/priority can be specified using the following format: unpromoted cost unpromoted cost. Example: eth0 10 eth1 60</p><p>(optional, string, no default)</p> <p><b>multicast_router</b></p>
<p>Enable or disable multicast routing on the bridge.</p><p>(optional, boolean, default 1)</p> <p><b>multicast_snooping</b></p>
<p>Enable or disable multicast snooping on the bridge.</p><p>(optional, boolean, default 1)</p> <p><b>multicast_port_router</b></p>
<p>Enable or disable a port from the multicast router. Kernel enables all port by default. A list of port can be specified using the following format: unpromoted 0|1 unpromoted 0|1. Example: eth0 1 eth1 0</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a iface-bridge resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iface-bridge ocf:heartbeat:iface-bridge \
  params \
    bridge_name=<i>string</i> \
  op monitor timeout=&quot;20s&quot; depth=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iface-bridge resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iface-bridge ocf:heartbeat:iface-bridge \
  bridge_name=<i>string</i> \
  op monitor timeout=&quot;20s&quot; OCF_CHECK_LEVEL=&quot;0&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
