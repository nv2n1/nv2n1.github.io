---
title: "kysdk-net(8)"
name: "kysdk-net"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kysdk-net/"
description: "kysdk-net – KYLIN SDK Network Information Service"
---

<p>kysdk-net – KYLIN SDK Network Information Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdk-net</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdk-net</b> is a network information service daemon in the KYLIN SDK system. This service provides comprehensive network information query functionality, including collection and management of network-related data such as port status, routing information, firewall rules, network connections, and DNS configuration.</p>
<p>The service provides its functionality through a D-Bus interface with the service name `com.kylin.kysdk.Net`, allowing other applications to obtain system network information through D-Bus calls.</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>Port Status Monitoring</b></dt> 
<dd>Provides TCP/UDP port status query functionality, including specific port status and port range status queries</dd> 
<dt><b>Routing Information Retrieval</b></dt> 
<dd>Obtains system routing table information, particularly default gateway information</dd> 
<dt><b>Firewall Rule Query</b></dt> 
<dd>Retrieves firewall chain and rule information through iptables</dd> 
<dt><b>Network Process Association</b></dt> 
<dd>Obtains information about processes occupying network ports</dd> 
<dt><b>Network Configuration Query</b></dt> 
<dd>Retrieves network configuration information such as hosts file and resolv.conf</dd> 
<dt><b>Network Interface Detection</b></dt> 
<dd>Detects network link types (Ethernet/WiFi), link status, etc.</dd> 
<dt><b>WiFi Information Retrieval</b></dt> 
<dd>Obtains wireless network interface information including operating mode, frequency, channel, and rate</dd> 
<dt><b>DHCP Configuration Query</b></dt> 
<dd>Retrieves IPv4 and IPv6 DHCP configuration information  </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>kdk_net_get_port_stat(int port)</b></dt> 
<dd>Retrieves status information for the specified port number</dd> 
<dt><b>kdk_net_get_multiple_port_stat(int start, int end, int *result)</b></dt> 
<dd>Retrieves status information for the specified port range</dd> 
<dt><b>kdk_net_get_route()</b></dt> 
<dd>Retrieves routing table information</dd> 
<dt><b>kdk_net_get_iptable_rules()</b></dt> 
<dd>Retrieves iptables firewall rules</dd> 
<dt><b>kdk_net_get_proc_port()</b></dt> 
<dd>Retrieves network port to process association information</dd> 
<dt><b>kdk_net_get_up_port()</b></dt> 
<dd>Retrieves list of ports in listening state</dd> 
<dt><b>kdk_net_get_hosts()</b></dt> 
<dd>Retrieves hosts file content</dd> 
<dt><b>kdk_net_get_resolv_conf()</b></dt> 
<dd>Retrieves DNS resolution configuration</dd> 
<dt><b>kdk_net_get_link_type()</b></dt> 
<dd>Retrieves network link type</dd> 
<dt><b>kdk_net_get_link_status(char *ip, char *port)</b></dt> 
<dd>Checks connection status with specified IP and port</dd> 
<dt><b>kdk_net_get_wifi_*()</b></dt> 
<dd>Retrieves various WiFi-related information (mode, frequency, channel, rate, etc.)</dd> 
<dt><b>kdk_net_get_ipv4_dhcp_config()</b></dt> 
<dd>Retrieves IPv4 DHCP configuration information</dd> 
<dt><b>kdk_net_get_ipv6_dhcp_config()</b></dt> 
<dd>Retrieves IPv6 DHCP configuration information  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/kysdk-net</b></dt> 
<dd>Executable file path</dd> 
<dt><b>/etc/systemd/system/kysdk-net.service</b></dt> 
<dd>systemd service configuration file  </dd>
</dl> <h2>SERVICE</h2>
<p>This tool runs as a systemd service with the service file kysdk-net.service, communicating through D-Bus interface with service name `com.kylin.kysdk.Net`.</p>
 <h2>D-BUS INTERFACE</h2>
<p>The service provides the following interfaces through D-Bus: - getFirewallState: Retrieve firewall status - getProcPort: Retrieve process port information</p>
 <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8)</p>
