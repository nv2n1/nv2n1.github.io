---
title: "VM::EC2::VPC::Route(3)"
name: "vm-ec2-vpc-route"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-route/"
description: "VM::EC2::VPC::Route – An entry in a VPC routing table"
---

<p>VM::EC2::VPC::Route -- An entry in a VPC routing table</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2     = VM::EC2-&gt;new(...);
 my $table  = $ec2-&gt;describe_route_tables('rtb-123456');
 my @routes = $table-&gt;routes;
 foreach my $r (@routes) {
       print $r-&gt;destinationCidrBlock,"\n",
             $r-&gt;gatewayId,"\n",
             $r-&gt;instanceId,"\n",
             $r-&gt;instanceOwnerId,"\n",
             $r-&gt;networkInterfaceId,"\n",
             $r-&gt;state,"\n"
       my $target = $r-&gt;target,"\n";  # an instance, gateway or network interface object
}</code></pre><h2>DESCRIPTION</h2>
<p>This object supports the EC2 Virtual Private Cloud route interface, and is used to control the routing of packets within and between subnets. Each route has a destination CIDR address block, and a target gateway, instance or network interface that will receive packets whose destination matches the block. Routes are matched in order from the most specific to the most general.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> destinationCidrBlock -- The CIDR address block used in the destination
                         match. For example 0.0.0/0 for all packets.
 gatewayId            -- The ID of an internet gateway attached to your
                         VPC.
 instanceId           -- The ID of an instance in your VPC to act as the
                         destination for packets. Typically this will be
                         a NAT instance.
 instanceOwnerId      -- The account number of the owner of the instance.
 networkInterfaceId   -- The ID of an Elastic Network Interface to receive
                         packets matching the destination
 state                -- One of &quot;active&quot; or &quot;blackhole&quot;. The blackhole state
                         applies when the route's target isn't usable for
                         one reason or another.
</pre>
<p>In addition, the following convenience methods are provided:</p>

<pre> target       -- Return the target of the route. This method will return
                 a VM::EC2::Instance, VM::EC2::VPC::InternetGateway, or
                 VM::EC2::NetworkInterface object depending on the nature
                 of the target.
 instance     -- If an instance is the target, return the corresponding
                 VM::EC2::Instance object
 gateway      -- If a gateway is the target, return the corresponding
                 VM::EC2::VPC::InternetGateway object.
 network_interface -- If a network interface is the target, return the
                 corresponding VM::EC2::NetworkInterface object.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the destinationCidrBlock</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
