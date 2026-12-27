---
title: "ocf_heartbeat_ipaddr2(7)"
name: "ocf_heartbeat_ipaddr2"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ipaddr2/"
description: "ocf_heartbeat_IPaddr2 – Manages virtual IPv4 and IPv6 addresses (Linux specific version)"
---

<p>ocf_heartbeat_IPaddr2 – Manages virtual IPv4 and IPv6 addresses (Linux specific version)</p> <h2>SYNOPSIS</h2>
<pre><code>IPaddr2 [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This Linux-specific resource manages IP alias IP addresses. It can add an IP alias, or remove one. In addition, it can implement Cluster Alias IP functionality if invoked as a clone resource.</p>
<p>If used as a clone, &quot;shared address with a trivial, stateless (autonomous) load-balancing/mutual exclusion on ingress&quot; mode gets applied (as opposed to &quot;assume resource uniqueness&quot; mode otherwise). For that, Linux firewall (kernel and userspace) is assumed, and since recent distributions are ambivalent in plain &quot;iptables&quot; command to particular back-end resolution, &quot;iptables-legacy&quot; (when present) gets prioritized so as to avoid incompatibilities (note that respective ipt_CLUSTERIP firewall extension in use here is, at the same time, marked deprecated, yet said &quot;legacy&quot; layer can make it workable, literally, to this day) with &quot;netfilter&quot; one (as in &quot;iptables-nft&quot;). In that case, you should explicitly set clone-node-max &gt;= 2, and/or clone-max &lt; number of nodes. In case of node failure, clone instances need to be re-allocated on surviving nodes. This would not be possible if there is already an instance on those nodes, and clone-node-max=1 (which is the default).</p>
<p>When the specified IP address gets assigned to a respective interface, the resource agent sends unsolicited ARP (Address Resolution Protocol, IPv4) or NA (Neighbor Advertisement, IPv6) packets to inform neighboring machines about the change. This functionality is controlled for both IPv4 and IPv6 by shared 'arp_*' parameters.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ip</b></p>
<p>The IPv4 (dotted quad notation) or IPv6 address (colon hexadecimal notation) example IPv4 &quot;192.168.1.1&quot;. example IPv6 &quot;2001:db8:DC28:0:0:FC57:D4C8:1FFF&quot;.</p><p>(unique, required, string, no default)</p> <p><b>nic</b></p>
<p>The base network interface on which the IP address will be brought online. If left empty, the script will try and determine this from the routing table.</p><p>Do NOT specify an alias interface in the form eth0:1 or anything here; rather, specify the base interface only. If you want a label, see the iflabel parameter.</p>
<p>Prerequisite:</p>
<p>There must be at least one static IP address, which is not managed by the cluster, assigned to the network interface. If you can not assign any static IP address on the interface, modify this kernel parameter:</p>
<p>sysctl -w net.ipv4.conf.all.promote_secondaries=1 # (or per device)</p>
<p>(optional, string, no default)</p> <p><b>cidr_netmask</b></p>
<p>The netmask for the interface in CIDR format (e.g., 24 and not 255.255.255.0)</p><p>If unspecified, the script will also try to determine this from the routing table.</p>
<p>(optional, string, no default)</p> <p><b>broadcast</b></p>
<p>Broadcast address associated with the IP. It is possible to use the special symbols '+' and '-' instead of the broadcast address. In this case, the broadcast address is derived by setting/resetting the host bits of the interface prefix.</p><p>(optional, string, no default)</p> <p><b>proto</b></p>
<p>Proto to match when finding network. E.g. &quot;kernel&quot;.</p><p>(optional, string, no default)</p> <p><b>iflabel</b></p>
<p>You can specify an additional label for your IP address here. This label is appended to your interface name.</p><p>The kernel allows alphanumeric labels up to a maximum length of 15 characters including the interface name and colon (e.g. eth0:foobar1234)</p>
<p>A label can be specified in nic parameter but it is deprecated. If a label is specified in nic name, this parameter has no effect.</p>
<p>(optional, string, no default)</p> <p><b>lvs_support</b></p>
<p>Enable support for LVS Direct Routing configurations. In case a IP address is stopped, only move it to the loopback device to allow the local node to continue to service requests, but no longer advertise it on the network.</p><p>Notes for IPv6: It is not necessary to enable this option on IPv6. Instead, enable 'lvs_ipv6_addrlabel' option for LVS-DR usage on IPv6.</p>
<p>(optional, boolean, default false)</p> <p><b>lvs_ipv6_addrlabel</b></p>
<p>Enable adding IPv6 address label so IPv6 traffic originating from the address's interface does not use this address as the source. This is necessary for LVS-DR health checks to realservers to work. Without it, the most recently added IPv6 address (probably the address added by IPaddr2) will be used as the source address for IPv6 traffic from that interface and since that address exists on loopback on the realservers, the realserver response to pings/connections will never leave its loopback. See RFC3484 for the detail of the source address selection.</p><p>See also 'lvs_ipv6_addrlabel_value' parameter.</p>
<p>(optional, boolean, default true)</p> <p><b>lvs_ipv6_addrlabel_value</b></p>
<p>Specify IPv6 address label value used when 'lvs_ipv6_addrlabel' is enabled. The value should be an unused label in the policy table which is shown by 'ip addrlabel list' command. You would rarely need to change this parameter.</p><p>(optional, integer, default 99)</p> <p><b>mac</b></p>
<p>Set the interface MAC address explicitly. Currently only used in case of the Cluster IP Alias. Leave empty to chose automatically.</p><p>(optional, string, no default)</p> <p><b>clusterip_hash</b></p>
<p>Specify the hashing algorithm used for the Cluster IP functionality.</p><p>(optional, string, default &quot;sourceip-sourceport&quot;)</p> <p><b>unique_clone_address</b></p>
<p>If true, add the clone ID to the supplied value of IP to create a unique address to manage</p><p>(optional, boolean, default false)</p> <p><b>arp_interval</b></p>
<p>Specify the interval between unsolicited ARP (IPv4) or NA (IPv6) packets in milliseconds.</p><p>This parameter is deprecated and used for the backward compatibility only. It is effective only for the send_arp binary which is built with libnet, and send_ua for IPv6. It has no effect for other arp_sender.</p>
<p>(optional, integer, default 200)</p> <p><b>arp_count</b></p>
<p>Number of unsolicited ARP (IPv4) or NA (IPv6) packets to send at resource initialization.</p><p>(optional, integer, default 5)</p> <p><b>arp_count_refresh</b></p>
<p>For IPv4, number of unsolicited ARP packets to send during resource monitoring. Doing so helps mitigate issues of stuck ARP caches resulting from split-brain situations.</p><p>(optional, integer, default 0)</p> <p><b>arp_bg</b></p>
<p>Whether or not to send the ARP (IPv4) or NA (IPv6) packets in the background. The default is true for IPv4 and false for IPv6.</p><p>(optional, string, no default)</p> <p><b>arp_sender</b></p>
<p>For IPv4, the program to send ARP packets with on start. Available options are: - send_arp: default - ipoibarping: default for infiniband interfaces if ipoibarping is available - iputils_arping: use arping in iputils package - libnet_arping: use another variant of arping based on libnet</p><p>(optional, string, no default)</p> <p><b>send_arp_opts</b></p>
<p>For IPv4, extra options to pass to the arp_sender program. Available options are vary depending on which arp_sender is used.</p><p>A typical use case is specifying '-A' for iputils_arping to use ARP REPLY instead of ARP REQUEST as Gratuitous ARPs.</p>
<p>(optional, string, no default)</p> <p><b>flush_routes</b></p>
<p>Flush the routing table on stop. This is for applications which use the cluster IP address and which run on the same physical host that the IP address lives on. The Linux kernel may force that application to take a shortcut to the local loopback interface, instead of the interface the address is really bound to. Under those circumstances, an application may, somewhat unexpectedly, continue to use connections for some time even after the IP address is deconfigured. Set this parameter in order to immediately disable said shortcut when the IP address goes away.</p><p>(optional, boolean, default false)</p> <p><b>run_arping</b></p>
<p>For IPv4, whether or not to run arping for collision detection check.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>nodad</b></p>
<p>For IPv6, do not perform Duplicate Address Detection when adding the address.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>noprefixroute</b></p>
<p>Use noprefixroute flag (see 'man ip-address').</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>preferred_lft</b></p>
<p>For IPv6, set the preferred lifetime of the IP address. This can be used to ensure that the created IP address will not be used as a source address for routing. Expects a value as specified in section 5.5.4 of RFC 4862.</p><p>(optional, string, default &quot;forever&quot;)</p> <p><b>network_namespace</b></p>
<p>Specifies the network namespace to operate within. The namespace must already exist, and the interface to be used must be within the namespace.</p><p>(optional, string, no default)</p> <p><b>check_link_status</b></p>
<p>Consider the resource failed if the interface has status DOWN or LOWERLAYERDOWN.</p><p>(optional, string, default &quot;true&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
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
<p>The following is an example configuration for a IPaddr2 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_IPaddr2 ocf:heartbeat:IPaddr2 \
  params \
    ip=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a IPaddr2 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_IPaddr2 ocf:heartbeat:IPaddr2 \
  ip=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
