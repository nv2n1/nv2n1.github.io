---
title: "VM::EC2::VPC::PeeringConnection(3)"
name: "vm-ec2-vpc-peeringconnection"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-peeringconnection/"
description: "VM::EC2::VPC::PeeringConnection – Virtual Private Cloud Peering Connection"
---

<p>VM::EC2::VPC::PeeringConnection – Virtual Private Cloud Peering Connection</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2   = VM::EC2-&gt;new(...);
 my $pcx = $ec2-&gt;describe_vpc_peering_connections(-vpc_peering_connection_id=&gt;'pcx-12345678');
 my $status = $pcx-&gt;status;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC peering connection, and is returned by VM::EC2-&gt;<b>describe_vpc_peering_connections()</b>, <b>create_vpc_peering_connection()</b>, and <b>accept_vpc_peering_connection()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> vpcPeeringConnectionId    -- The ID of the VPC peering connection
 requesterVpcInfo          -- Information about the requester VPC
 accepterVpcInfo           -- Information about the accepter VPC
 status                    -- The status of the VPC peering connection
 expirationTime            -- The time that an unaccepted VPC peering
                              connection will expire
 tagSet                    -- Tags assigned to the resource.
</pre>
<p>The following convenience methods are provided:</p>

<pre> accept                    -- Accepts the peering connection request.
                              NOTE: must be in the 'pending-acceptance'
                              state to be successful
 reject                    -- Rejects the peering connection request.
                              NOTE: must be in the 'pending-acceptance'
                              state to be successful
 refresh                   -- Refreshes the object
 current_status            -- Refreshes the object and returns the
                              status.  Useful for checking status
                              after calling reject() or accept()
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the vpcPeeringConnectionId</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
