---
title: "VM::EC2::VPC::PeeringConnection::StateReason(3)"
name: "vm-ec2-vpc-peeringconnection-statereason"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-peeringconnection-statereason/"
description: "VM::EC2::VPC::PeeringConnection::StateReason – Virtual Private Cloud Peering Connection State Reason"
---

<p>VM::EC2::VPC::PeeringConnection::StateReason – Virtual Private Cloud Peering Connection State Reason</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2   = VM::EC2-&gt;new(...);
 my $pcx = $ec2-&gt;describe_vpc_peering_connections(-vpc_peering_connection_id=&gt;'pcx-12345678');
 my $status = $pcx-&gt;status;
 print $status-&gt;message,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC Peering Connection State Reason as returned in a VPC Peering Connection.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> code          -- The status code of the VPC peering connection
                  Valid values:
                    initiating-request | pending-acceptance | failed | expired |
                    provisioning | active | deleted | rejected
 message       -- A message that provides more information about the status,
                  if applicable
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate a string containing the code and message in format &quot;[code] message&quot;</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::VPC VM::EC2::VPC::PeeringConnection</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
