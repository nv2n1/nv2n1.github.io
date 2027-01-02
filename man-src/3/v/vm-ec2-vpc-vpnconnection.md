---
title: "VM::EC2::VPC::VpnConnection(3)"
name: "vm-ec2-vpc-vpnconnection"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-vpnconnection/"
description: "VM::EC2::VPC::VpnConnection – VPC VPN connection"
---

<p>VM::EC2::VPC::VpnConnection – VPC VPN connection</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2 = VM::EC2-&gt;new(...);
 my $vpn = $ec2-&gt;describe_vpn_connections(-vpn_connection_id=&gt;'vpn-12345678');
 my $state = $vpn-&gt;state;
 my $vpn_gateway = $vpn-&gt;vpn_gateway;
 my $customer_gateway = $vpn-&gt;customer_gateway;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC VPN connection, and is returned by VM::EC2-&gt;<b>describe_vpn_connections()</b></p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> vpnConnectionId              -- The ID of the VPN connection.
 state                        -- The current state of the VPN connection.
                                 Valid values: pending | available | deleting | deleted
 customerGatewayConfiguration -- Configuration information for the VPN connection's 
                                 customer gateway (in the native XML format). This 
                                 element is always present in the CreateVpnConnection
                                 response; however, it's present in the 
                                 DescribeVpnConnections response only if the VPN 
                                 connection is in the pending or available state.
 type                         -- The type of VPN connection (ipsec.1)
 customerGatewayId            -- ID of the customer gateway at your end of the VPN
                                 connection.
 vpnGatewayId                 -- ID of the virtual private gateway at the VPC end of 
                                 the VPN connection.
 tagSet                       -- Tags assigned to the resource.
 vgwTelemetry                 -- Information about the virtual private gateway.
 vpn_telemetry                -- Alias for vgwTelemetry
</pre>
<p>The following convenience methods are supported:</p>

<pre> vpn_gateway                  -- Returns a L&lt;VM::EC2::VPC::VpnGateway&gt; object
 customer_gateway             -- Returns a L&lt;VM::EC2::VPC::CustomerGateway&gt; object
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the vpnConnectionId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::CustomerGateway VM::EC2::VPC::VpnGateway</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
