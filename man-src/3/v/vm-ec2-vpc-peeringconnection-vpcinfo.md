---
title: "VM::EC2::VPC::PeeringConnection::VpcInfo(3)"
name: "vm-ec2-vpc-peeringconnection-vpcinfo"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-peeringconnection-vpcinfo/"
description: "VM::EC2::VPC::PeeringConnection::VpcInfo – Virtual Private Cloud Peering Connection VPC Information"
---

<p>VM::EC2::VPC::PeeringConnection::VpcInfo – Virtual Private Cloud Peering Connection VPC Information</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2   = VM::EC2-&gt;new(...);
 my $pcx = $ec2-&gt;describe_vpc_peering_connections(-vpc_peering_connection_id=&gt;'pcx-12345678');
 my $req_vpc = $pcx-&gt;requesterVpcInfo;
 my $acc_vpc = $pcx-&gt;accepterVpcInfo;
 print $req_vpc-&gt;vpcId,' requested to connect to ',$acc_vpc-&gt;vpcId,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents VPC Information from an Amazon EC2 VPC Peering Connection.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> vpcId         -- The ID of the VPC
 ownerId       -- The AWS account ID of the VPC owner
 cidrBlock     -- The CIDR block for the VPC
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the VpcId</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::VPC</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
