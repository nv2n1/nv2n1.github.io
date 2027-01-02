---
title: "VM::EC2::VPC::CustomerGateway(3)"
name: "vm-ec2-vpc-customergateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-customergateway/"
description: "VM::EC2::VPC::CustomerGateway – Object describing an Amazon EC2 Virtual Private Cloud customer gateway"
---

<p>VM::EC2::VPC::CustomerGateway – Object describing an Amazon EC2 Virtual Private Cloud customer gateway</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my $gtwy     = $ec2-&gt;describe_customer_gateways(-customer_gatway_id=&gt;'cgw-12345678');
 print $gtwy-&gt;ipAddress,"\n",
       $gtwy-&gt;state,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC route, and is returned by VM::EC2-&gt;<b>describe_customer_gateways()</b> and -&gt;<b>create_customer_gateway()</b></p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> customerGatewayId        -- The ID of the customer gateway.
 state                    -- The current state of the customer gateway.
                             Valid values: pending | available | deleting | deleted
 type                     -- The type of VPN connection the customer gateway
                             supports (ipsec.1).
 ipAddress                -- The Internet-routable IP address of the customer
                             gateway's outside interface.
 bgpAsn                   -- The customer gateway's Border Gateway Protocol (BGP) 
                             Autonomous System Number (ASN).
 tagSet                   -- Tags assigned to the resource.
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the customerGatewayId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
