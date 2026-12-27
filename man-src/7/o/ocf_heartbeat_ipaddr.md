---
title: "ocf_heartbeat_ipaddr(7)"
name: "ocf_heartbeat_ipaddr"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ipaddr/"
description: "ocf_heartbeat_IPaddr – Manages virtual IPv4 addresses (portable version)"
---

<p>ocf_heartbeat_IPaddr – Manages virtual IPv4 addresses (portable version)</p> <h2>SYNOPSIS</h2>
<pre><code>IPaddr [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages IP alias IP addresses It can add an IP alias, or remove one.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>The IPv4 address to be configured in dotted quad notation, for example &quot;192.168.1.1&quot;.</p><p>(unique, required, string, no default)</p> <p><b>nic</b></p>
<p>The base network interface on which the IP address will be brought online.</p><p>If left empty, the script will try and determine this from the routing table.</p>
<p>Do NOT specify an alias interface in the form eth0:1 or anything here; rather, specify the base interface only.</p>
<p>Prerequisite:</p>
<p>There must be at least one static IP address, which is not managed by the cluster, assigned to the network interface.</p>
<p>If you can not assign any static IP address on the interface, modify this kernel parameter: sysctl -w net.ipv4.conf.all.promote_secondaries=1 (or per device)</p>
<p>(optional, string, default &quot;eth0&quot;)</p> <p><b>cidr_netmask</b></p>
<p>The netmask for the interface in CIDR format. (ie, 24), or in dotted quad notation 255.255.255.0).</p><p>If unspecified, the script will also try to determine this from the routing table.</p>
<p>(optional, string, no default)</p> <p><b>broadcast</b></p>
<p>Broadcast address associated with the IP. If left empty, the script will determine this from the netmask.</p><p>(optional, string, no default)</p> <p><b>iflabel</b></p>
<p>You can specify an additional label for your IP address here.</p><p>(optional, string, no default)</p> <p><b>lvs_support</b></p>
<p>Enable support for LVS Direct Routing configurations. In case a IP address is stopped, only move it to the loopback device to allow the local node to continue to service requests, but no longer advertise it on the network.</p><p>(optional, boolean, default false)</p> <p><b>local_stop_script</b></p>
<p>Script called when the IP is released</p><p>(optional, string, no default)</p> <p><b>local_start_script</b></p>
<p>Script called when the IP is added</p><p>(optional, string, no default)</p> <p><b>ARP_INTERVAL_MS</b></p>
<p>milliseconds between ARPs</p><p>(optional, integer, default 500)</p> <p><b>ARP_REPEAT</b></p>
<p>How many gratuitous ARPs to send out when bringing up a new address</p><p>(optional, integer, default 10)</p> <p><b>ARP_BACKGROUND</b></p>
<p>run in background (no longer any reason to do this)</p><p>(optional, boolean, default yes)</p> <p><b>ARP_NETMASK</b></p>
<p>netmask for ARP - in nonstandard hexadecimal format.</p><p>(optional, string, default &quot;ffffffffffff&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a IPaddr resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_IPaddr ocf:heartbeat:IPaddr \
  params \
    ip=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;5s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a IPaddr resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_IPaddr ocf:heartbeat:IPaddr \
  ip=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;5s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
