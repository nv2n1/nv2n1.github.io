---
title: "Ocsinventory::Agent::Backend::OS::Linux::Network::Networks(3)"
name: "ocsinventory-agent-backend-os-linux-network-networks"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsinventory-agent-backend-os-linux-network-networks/"
description: "OCSInventory::Agent::Backend::OS::Linux::Network::Networks – Network-related functions"
---

<p>OCSInventory::Agent::Backend::OS::Linux::Network::Networks – Network-related functions</p> <h2>DESCRIPTION</h2>
<p>This module retrieves network information.</p> <h2>FUNCTIONS</h2> <h3>getSpeed</h3>
<p>Returns the speed of the card.</p> <h3>getDuplex</h3>
<p>Returns duplex state of the card.</p> <h3>getMTU</h3>
<p>Returns the mtu of the card.</p> <h3>getStatus</h3>
<p>Returns the status of the card.</p> <h3>getMAC</h3>
<p>Returns the mac address.</p> <h3>getSubnetAddress($address, $mask)</h3>
<p>Returns the subnet address for IPv4.</p> <h3>getSubnetAddressIPv6($address, $mask)</h3>
<p>Returns the subnet address for IPv6.</p> <h3>getIPNetmask($prefix)</h3>
<p>Returns the network mask for IPv4.</p> <h3>getIPNetmaskV6($prefix)</h3>
<p>Returns the network mask for IPv6.</p> <h3>getslaves</h3>
<p>Returns if card has a bonding.</p> <h3>getIPRoute</h3>
<p>Returns the gateway defined int he ip config.</p> <h3>getRouteIfconfig</h3>
<p>Returns the gateway defined in the ip config.</p> <h3>isSameNetwork</h3>
<p>Returns true if both addresses belong to the same network, for IPv4.</p> <h3>isSameNetworkIPv6</h3>
<p>Returns true if both addresses belong to the same network, for IPv6.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 979:</dt> 
<dd>=back without =over</dd>
</dl>
