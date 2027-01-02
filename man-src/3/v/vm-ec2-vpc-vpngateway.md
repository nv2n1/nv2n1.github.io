---
title: "VM::EC2::VPC::VpnGateway(3)"
name: "vm-ec2-vpc-vpngateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-vpngateway/"
description: "VM::EC2::VPC::VpnGateway – Virtual Private Cloud VPN gateway"
---

<p>VM::EC2::VPC::VpnGateway – Virtual Private Cloud VPN gateway</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2   = VM::EC2-&gt;new(...);
 my $gtwy  = $ec2-&gt;describe_vpn_gateways(-vpn_gatway_id=&gt;'vgw-12345678');
 my $state = $gtwy-&gt;state;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC route, and is returned by VM::EC2-&gt;<b>describe_internet_gateways()</b> and -&gt;<b>create_internet_gateway()</b></p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> vpnGatewayId        -- The ID of the VPN gateway.
 state               -- The current state of the virtual private gateway.
                        Valid values: pending | available | deleting | deleted
 type                -- The type of VPN connection the virtual private gateway
                        supports (ipsec.1)
 availabilityZone    -- The Availability Zone where the virtual private gateway
                        was created as a L&lt;VM::EC2::AvailabilityZone&gt; object.
 attachments         -- A list of VPCs attached to the VPN gateway.
 tagSet              -- Tags assigned to the resource.
 zone                -- Alias for availabilityZone.
</pre>
<p>The following convenience methods are supported:</p>

<pre> attachments         --  Returns a series of L&lt;VM::EC2::VPC::VpnGateway::Attachment&gt;
                         objects
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the vpnGatewayId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::VpnGateway::Attachment</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
