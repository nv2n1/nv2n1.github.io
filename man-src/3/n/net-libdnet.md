---
title: "Net::Libdnet(3)"
name: "net-libdnet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-libdnet/"
description: "Net::Libdnet – binding for Dug Song's libdnet"
---

<p>Net::Libdnet – binding for Dug Song's libdnet</p> <h2>SYNOPSIS</h2>
<pre><code>   #
   # This will just import every functions and constants
   #
   use Net::Libdnet;
   #
   # Network interface manipulation
   #
   # !!! ADVICE: you should use Net::Libdnet::Intf instead
   #
   use Net::Libdnet qw(:intf);
   my $intf = dnet_intf_open();
   my $eth  = dnet_intf_get($intf, { intf_name =&gt; 'eth0' });
   print "IP:  ".$eth-&gt;{intf_addr}."\n";
   print "MAC: ".$eth-&gt;{intf_link_addr}."\n";
   my $dst  = dnet_intf_get_dst($intf, '192.168.0.10');
   print "Name: ".$dst-&gt;{intf_name}."\n";
   print "IP:   ".$dst-&gt;{intf_addr}."\n";
   print "MAC:  ".$dst-&gt;{intf_link_addr}."\n";
   my $src = dnet_intf_get_src($intf, '192.168.0.1');
   print "Name: ".$src-&gt;{intf_name}."\n";
   print "IP:   ".$src-&gt;{intf_addr}."\n";
   print "MAC:  ".$src-&gt;{intf_link_addr}."\n";
   dnet_intf_close($intf);
   #
   # Arp cache manipulation
   #
   # !!! ADVICE: you should use Net::Libdnet::Arp instead
   #
   use Net::Libdnet qw(:arp);
   my $arp   = dnet_arp_open();
   my $entry = dnet_arp_get($arp, {arp_pa =&gt; '10.0.0.1'});
   print "MAC: ".$entry-&gt;{arp_ha}."\n";
   dnet_arp_add   ($arp,
      {arp_ha =&gt; '00:11:22:33:44:55', arp_pa =&gt; '10.0.0.10'});
   dnet_arp_delete($arp,
      {arp_ha =&gt; '00:11:22:33:44:55', arp_pa =&gt; '10.0.0.10'});
   dnet_arp_close($arp);
   #
   # Route table manipulation
   #
   # !!! ADVICE: you should use Net::Libdnet::Route instead
   #
   use Net::Libdnet qw(:route);
   my $route = dnet_route_open();
   dnet_route_add   ($route,
      {route_gw =&gt; '10.0.0.1', route_dst =&gt; '192.168.0.1'});
   dnet_route_delete($route,
      {route_gw =&gt; '10.0.0.1', route_dst =&gt; '192.168.0.1'});
   my $get = dnet_route_get($route, {route_dst =&gt; '192.168.0.10'});
   print "GW: ".$get-&gt;{route_gw}."\n";
   dnet_route_close($route);
   #
   # Firewall rules manipulation
   #
   # !!! ADVICE: you should use Net::Libdnet::Fw instead
   #
   use Net::Libdnet qw(:fw :consts);
   my $fw = dnet_fw_open();
   # This is quite complex. This rule blocks TCP as input to 10.0.0.1
   # You should really use Net::Libdnet::Fw instead.
   dnet_fw_add   ($fw,
      {fw_op =&gt; FW_DIR_IN, fw_proto =&gt; 6, fw_dst =&gt; '10.0.0.1'});
   dnet_fw_delete($fw,
      {fw_op =&gt; FW_DIR_IN, fw_proto =&gt; 6, fw_dst =&gt; '10.0.0.1'});
   dnet_fw_close($fw);
   #
   # Send at IP level
   #
   # !!! ADVICE: you should use Net::Libdnet::Ip instead
   #
   use Net::Libdnet qw(:ip);
   my $ip = dnet_ip_open();
   my $raw = "\x47\x47\x47\x47";
   dnet_ip_send($ip, $raw, length($raw));
   dnet_ip_close($ip);
   #
   # Send at Ethernet level
   #
   # !!! ADVICE: you should use Net::Libdnet::Eth instead
   #
   use Net::Libdnet qw(:eth);
   my $eth = dnet_eth_open('eth0');
   dnet_eth_send($eth, $raw, length($raw));
   dnet_eth_close($eth);
   #
   # Traffic interception
   #
   # !!! ADVICE: you should use Net::Libdnet::Tun instead
   #
   use Net::Libdnet qw(:tun);
   my $tun = dnet_tun_open('10.0.0.10', '192.168.0.10', 1500);
   my $buf = dnet_tun_recv($tun, 1500);
   # Do stuff with $buf
   dnet_tun_send($tun, $buf, length($buf));
   dnet_tun_close($tun);
   #
   # hash refs in dnet format
   #
   my $intf = {
      intf_alias_num   =&gt; 1,
      intf_mtu         =&gt; 1500,
      intf_len         =&gt; 112,
      intf_type        =&gt; 6,
      intf_name        =&gt; 'eth0',
      intf_dst_addr    =&gt; undef,
      intf_link_addr   =&gt; '00:11:22:33:44:55',
      intf_flags       =&gt; 49,
      intf_addr        =&gt; '10.100.0.10/24',
      intf_alias_addrs =&gt; [ 'fe80::211:2ff:fe33:4455/64' ]
   };
   my $arp = {
      arp_pa =&gt; '10.100.0.1',
      arp_ha =&gt; '11:22:33:44:55:66'
   };
   my $route = {
      route_gw  =&gt; '10.100.0.1',
      route_dst =&gt; '0.0.0.0/0'
   };
   my $fw = {
      fw_dir    =&gt; 2,
      fw_sport  =&gt; [ 0, 0 ],
      fw_dport  =&gt; [ 0, 0 ],
      fw_src    =&gt; '0.0.0.0/0',
      fw_dst    =&gt; '0.0.0.0/0',
      fw_proto  =&gt; 6,
      fw_device =&gt; 'eth0',
      fw_op     =&gt; 2
   };</code></pre><h2>DESCRIPTION</h2>
<p>Net::Libdnet provides a simplified, portable interface to several low-level networking routines, including network address manipulation, kernel arp cache and route table lookup and manipulation, network firewalling, network interface lookup and manipulation, network traffic interception via tunnel interfaces, and raw IP packet and Ethernet frame transmission. It is intended to complement the functionality provided by libpcap.</p>
<p>All the original and obsolete functions return <i>undef</i> and print a warning message to the standard error when a problem occurs. The obsolete functions are: <b>addr_cmp</b>, <b>addr_bcast</b>, <b>addr_net</b>, <b>arp_add</b>, <b>arp_delete</b>, <b>arp_get</b>, <b>intf_get</b>, <b>intf_get_src</b>, <b>intf_get_dst</b>, <b>route_add</b>, <b>route_delete</b>, <b>route_get</b>.</p>
<p>These obsolete functions will continue to work, to keep backward compatibility, but should not be used anymore. The new APIs should be preferred. There are two new APIs, one is the low-level one, matching libdnet functions, and the other one is a high-level API, matching a more Perl object oriented programming. This latest one is highly preferred.</p>
<p>Net::Libdnet module implements the low-level API. The high-level API is accessible by using the following modules: <b>Net::Libdnet::Intf</b>, <b>Net::Libdnet::Route</b>, <b>Net::Libdnet::Fw</b>, <b>Net::Libdnet::Arp</b>, <b>Net::Libdnet::Eth</b>, <b>Net::Libdnet::Ip</b> and <b>Net::Libdnet::Tun</b>.</p> <h2>WHAT IS IMPLEMENTED</h2>
<dl> 
<dt><b>Network addressing</b></dt> 
<dd>Nothing as of now.</dd> 
<dt><b>Address Resolution Protocol</b></dt> 
<dd>All functions: arp_open, arp_add, arp_delete, arp_get, arp_loop, arp_close.</dd> 
<dt><b>Binary buffers</b></dt> 
<dd>Nothing as of now.</dd> 
<dt><b>Ethernet</b></dt> 
<dd>All functions: eth_open, eth_get, eth_set, eth_send, eth_close.</dd> 
<dt><b>Firewalling</b></dt> 
<dd>All functions: fw_open, fw_add, fw_delete, fw_loop, fw_close.</dd> 
<dt><b>Network interface</b></dt> 
<dd>All functions: intf_open, intf_get_set, intf_get_dst, intf_set, intf_loop, intf_close.</dd> 
<dt><b>Internet Protocol</b></dt> 
<dd>All functions: ip_open, ip_checksum, ip_send, ip_close. <p>Except: ip_add_option.</p> </dd> 
<dt><b>Internet Protocol Version 6</b></dt> 
<dd>Nothing as of now.</dd> 
<dt><b>Random number generation</b></dt> 
<dd>Nothing as of now.</dd> 
<dt><b>Routing</b></dt> 
<dd>All functions: route_open, route_add, route_delete, route_get, route_loop, route_close.</dd> 
<dt><b>Tunnel interface</b></dt> 
<dd>All functions: tun_open, tun_fileno, tun_name, tun_send, tun_recv, tun_close.</dd>
</dl> <h2>SUBROUTINES</h2>
<dl> 
<dt><b>dnet_intf_open</b> ()</dt> 
<dd>Opens an interface handle. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_intf_get</b> (scalar, hashref)</dt> 
<dd>Takes an intf handle, and a hash ref in dnet format as parameters. Returns a hash in dnet format on success, undef on error.</dd> 
<dt><b>dnet_intf_get_src</b> (scalar, scalar)</dt> 
<dd>Takes an intf handle, and an IP address as parameters. Returns a hash in dnet format on success, undef on error.</dd> 
<dt><b>dnet_intf_get_dst</b> (scalar, scalar)</dt> 
<dd>Takes an intf handle, and an IP address as parameters. Returns a hash in dnet format on success, undef on error.</dd> 
<dt><b>dnet_intf_set</b> (scalar, scalar)</dt> 
<dd>Takes an intf handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_intf_loop</b> (scalar, subref, scalarref)</dt> 
<dd>Takes an intf handle, a subref, and a scalar ref as parameters. Returns 1 on success, undef on error. The subref will be called with an intf hash ref in dnet format, and the scalar ref as parameters.</dd> 
<dt><b>dnet_intf_close</b> (scalar)</dt> 
<dd>Takes an intf handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_route_open</b> ()</dt> 
<dd>Opens a route handle. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_route_add</b> (scalar, hashref)</dt> 
<dd>Takes a route handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_route_delete</b> (scalar, hashref)</dt> 
<dd>Takes a route handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_route_get</b> (scalar, hashref)</dt> 
<dd>Takes a route handle, and a hash ref in dnet format as parameters. Returns a hash ref in dnet format on success, undef on error.</dd> 
<dt><b>dnet_route_loop</b> (scalar, subref, scalarref)</dt> 
<dd>Takes a route handle, a subref, and a scalar ref as parameters. Returns 1 on success, undef on error. The subref will be called with a route hash ref in dnet format, and the scalar ref as parameters.</dd> 
<dt><b>dnet_route_close</b> (scalar)</dt> 
<dd>Takes a route handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_arp_open</b> ()</dt> 
<dd>Opens an arp handle. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_arp_add</b> (scalar, hashref)</dt> 
<dd>Takes an arp handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_arp_delete</b> (scalar, hashref)</dt> 
<dd>Takes an arp handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_arp_get</b> (scalar, hashref)</dt> 
<dd>Takes an arp handle, and a hash ref in dnet format as parameters. Returns a hash ref in dnet format on success, undef on error.</dd> 
<dt><b>dnet_arp_loop</b> (scalar, subref, scalarref)</dt> 
<dd>Takes an arp handle, a subref, and a scalar ref as parameters. Returns 1 on success, undef on error. The subref will be called with an arp hash ref in dnet format, and the scalar ref as parameters.</dd> 
<dt><b>dnet_arp_close</b> (scalar)</dt> 
<dd>Takes an arp handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_fw_open</b> ()</dt> 
<dd>Opens a fw handle. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_fw_add</b> (scalar, hashref)</dt> 
<dd>Takes a fw handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_fw_delete</b> (scalar, hashref)</dt> 
<dd>Takes a fw handle, and a hash ref in dnet format as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_fw_loop</b> (scalar, subref, scalarref)</dt> 
<dd>Takes a fw handle, a subref, and a scalar ref as parameters. Returns 1 on success, undef on error. The subref will be called with a fw hash ref in dnet format, and the scalar ref as parameters.</dd> 
<dt><b>dnet_fw_close</b> (scalar)</dt> 
<dd>Takes a fw handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_tun_open</b> (scalar, scalar, scalar)</dt> 
<dd>Creates a tunnel between src and dst IP addresses. Captured packets will have specified size. First argument is the source IP address, second the destination IP address, and the third is the cpature size. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_tun_fileno</b> (scalar)</dt> 
<dd>Takes a tun handle as parameter. Returns the file number on success, undef on error.</dd> 
<dt><b>dnet_tun_name</b> (scalar)</dt> 
<dd>Takes a tun handle as parameter. Returns the interface name on success, undef on error.</dd> 
<dt><b>dnet_tun_send</b> (scalar, scalar, scalar)</dt> 
<dd>Takes a tun handle, the raw data to send, and its size as parameters. Returns the number of bytes sent on success, undef on error.</dd> 
<dt><b>dnet_tun_recv</b> (scalar, scalar)</dt> 
<dd>Takes a tun handle, and the maximum size to read as parameters. Returns the read buffer on success, undef on error.</dd> 
<dt><b>dnet_tun_close</b> (scalar)</dt> 
<dd>Takes a tun handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_eth_open</b> (scalar)</dt> 
<dd>Opens an eth handle. Takes an interface name as parameter. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_eth_get</b> (scalar)</dt> 
<dd>Takes an eth handle as parameter. Returns the hardware address of currently opened eth handle on success, undef on error.</dd> 
<dt><b>dnet_eth_set</b> (scalar, scalar)</dt> 
<dd>Takes an eth handle, and the hardware address to set as parameters. Returns 1 on success, undef on error.</dd> 
<dt><b>dnet_eth_send</b> (scalar, scalar, scalar)</dt> 
<dd>Takes an eth handle, the raw data to send, and its size as parameters. Returns the number of bytes sent on success, undef on error.</dd> 
<dt><b>dnet_eth_close</b> (scalar)</dt> 
<dd>Takes an eth handle as parameter. Returns the handle on success, undef on error.</dd> 
<dt><b>dnet_ip_open</b> ()</dt> 
<dd>Opens an ip handle. Returns a handle on success, undef on error.</dd> 
<dt><b>dnet_ip_checksum</b> (scalar, scalar)</dt> 
<dd>Takes a raw IPv4 frame as the first parameter, and its size as a second parameter. It then updates the frame with the good checksum. Returns nothing.</dd> 
<dt><b>dnet_ip_send</b> (scalar, scalar, scalar)</dt> 
<dd>Takes an ip handle, the raw data to send, and its size as parameters. Returns the number of bytes sent on success, undef on error.</dd> 
<dt><b>dnet_ip_close</b> (scalar)</dt> 
<dd>Takes an ip handle as parameter. Returns the handle on success, undef on error.</dd>
</dl> <h2>OBSOLETE FUNCTIONS</h2>
<p>They should not be used anymore. You have been warned.</p>
<dl> 
<dt><b>addr_bcast</b></dt> 
 
<dt><b>addr_cmp</b></dt> 
 
<dt><b>addr_net</b></dt> 
 
<dt><b>arp_add</b></dt> 
 
<dt><b>arp_delete</b></dt> 
 
<dt><b>arp_get</b></dt> 
 
<dt><b>intf_get</b></dt> 
 
<dt><b>intf_get_dst</b></dt> 
 
<dt><b>intf_get_src</b></dt> 
 
<dt><b>route_add</b></dt> 
 
<dt><b>route_delete</b></dt> 
 
<dt><b>route_get</b></dt> 

</dl> <h2>CONSTANTS</h2>
<dl> 
<dt><b>DNET_ADDR_TYPE_NONE</b></dt> 
 
<dt><b>DNET_ADDR_TYPE_ETH</b></dt> 
 
<dt><b>DNET_ADDR_TYPE_IP</b></dt> 
 
<dt><b>DNET_ADDR_TYPE_IP6</b></dt> 
 
<dt><b>DNET_FW_OP_ALLOW</b></dt> 
 
<dt><b>DNET_FW_OP_BLOCK</b></dt> 
 
<dt><b>DNET_FW_DIR_IN</b></dt> 
 
<dt><b>DNET_FW_DIR_OUT</b></dt> 
 
<dt><b>DNET_INTF_TYPE_OTHER</b></dt> 
 
<dt><b>DNET_INTF_TYPE_ETH</b></dt> 
 
<dt><b>DNET_INTF_TYPE_LOOPBACK</b></dt> 
 
<dt><b>DNET_INTF_TYPE_TUN</b></dt> 
 
<dt><b>DNET_INTF_FLAG_UP</b></dt> 
 
<dt><b>DNET_INTF_FLAG_LOOPBACK</b></dt> 
 
<dt><b>DNET_INTF_FLAG_POINTOPOINT</b></dt> 
 
<dt><b>DNET_INTF_FLAG_NOARP</b></dt> 
 
<dt><b>DNET_INTF_FLAG_BROADCAST</b></dt> 
 
<dt><b>DNET_INTF_FLAG_MULTICAST</b></dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>You may distribute this module under the terms of the BSD license. See LICENSE file in the source distribution archive.</p>
<p>Copyright (c) 2004, Vlad Manilici</p>
<p>Copyright (c) 2008-2024, Patrice &lt;GomoR&gt; Auffret</p> <h2>SEE ALSO</h2>
<p><b>dnet</b>(3)</p>
