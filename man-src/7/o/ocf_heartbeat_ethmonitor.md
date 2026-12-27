---
title: "ocf_heartbeat_ethmonitor(7)"
name: "ocf_heartbeat_ethmonitor"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ethmonitor/"
description: "ocf_heartbeat_ethmonitor – Monitors network interfaces"
---

<p>ocf_heartbeat_ethmonitor – Monitors network interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>ethmonitor [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Monitor the vitality of a local network interface.</p>
<p>You may set up this RA as a clone resource to monitor the network interfaces on different nodes, with the same interface name. This is not related to the IP address or the network on which a interface is configured. You may use this RA to move resources away from a node, which has a faulty interface or prevent moving resources to such a node. This gives you independent control of the resources, without involving cluster intercommunication. But it requires your nodes to have more than one network interface.</p>
<p>The resource configuration requires a monitor operation, because the monitor does the main part of the work. In addition to the resource configuration, you need to configure some location constraints, based on a CIB attribute value. The name of the attribute value is configured in the 'name' option of this RA.</p>
<p>Example constraint configuration using crmsh location loc_connected_node my_resource_grp rule =&quot;rule_loc_connected_node&quot; -INF: ethmonitor eq 0</p>
<p>Example constraint configuration using pcs. Only allow 'my_resource' to run on nodes where eth0 ethernet device is available. pcs constraint location my_resource rule score=-INFINITY ethmonitor-eth0 ne 1</p>
<p>The ethmonitor works in 3 different modes to test the interface vitality. 1. call ip to see if the link status is up (if link is down -&gt; error) 2. call ip and watch the RX counter (if packages come around in a certain time -&gt; success) 3. call arping to check whether any of the IPs found in the local ARP cache answers an ARP REQUEST (one answer -&gt; success) 4. return error</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>interface</b></p>
<p>The name of the network interface which should be monitored (e.g. eth0).</p><p>(unique, required, string, no default)</p> <p><b>name</b></p>
<p>The name of the CIB attribute to set. This is the name to be used in the constraints. Defaults to &quot;ethmonitor-'interface_name'&quot;.</p><p>(unique, optional, string, no default)</p> <p><b>multiplier</b></p>
<p>Multiplier for the value of the CIB attriobute specified in parameter name.</p><p>(optional, integer, default 1)</p> <p><b>repeat_count</b></p>
<p>Specify how often the interface will be monitored, before the status is set to failed. You need to set the timeout of the monitoring operation to at least repeat_count * repeat_interval</p><p>(optional, integer, default 5)</p> <p><b>repeat_interval</b></p>
<p>Specify how long to wait in seconds between the repeat_counts.</p><p>(optional, integer, default 10)</p> <p><b>pktcnt_timeout</b></p>
<p>Timeout for the RX packet counter. Stop listening for packet counter changes after the given number of seconds.</p><p>(optional, integer, default 5)</p> <p><b>arping_count</b></p>
<p>Number of ARP REQUEST packets to send for every IP. Usually one ARP REQUEST (arping) is send</p><p>(optional, integer, default 1)</p> <p><b>arping_timeout</b></p>
<p>Time in seconds to wait for ARP REQUESTs (all packets of arping_count). This is to limit the time for arp requests, to be able to send requests to more than one node, without running in the monitor operation timeout.</p><p>(optional, integer, default 1)</p> <p><b>arping_cache_entries</b></p>
<p>Maximum number of IPs from ARP cache list to check for ARP REQUEST (arping) answers. Newest entries are tried first.</p><p>(optional, integer, default 5)</p> <p><b>infiniband_device</b></p>
<p>For interfaces that are infiniband devices.</p><p>(optional, string, no default)</p> <p><b>infiniband_port</b></p>
<p>For infiniband devices, this is the port to monitor.</p><p>(optional, integer, no default)</p> <p><b>link_status_only</b></p>
<p>Only report success based on link status. Do not perform RX counter or arping related connectivity tests.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 60s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ethmonitor resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ethmonitor ocf:heartbeat:ethmonitor \
  params \
    interface=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ethmonitor resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ethmonitor ocf:heartbeat:ethmonitor \
  interface=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;60s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
