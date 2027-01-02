---
title: "VM::EC2::VPC::RouteTable(3)"
name: "vm-ec2-vpc-routetable"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-routetable/"
description: "VM::EC2::VPC::RouteTable – A VPC route table"
---

<p>VM::EC2::VPC::RouteTable -- A VPC route table</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2     = VM::EC2-&gt;new(...);
 my @tables  = $ec2-&gt;describe_route_tables;
 
 for my $rt (@tables) {
    print $rt-&gt;routeTableId,"\n",
          $rt-&gt;vpcId,"\n";
    my @routes = $rt-&gt;routes;
    my @associations = $rt-&gt;associations;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object supports the EC2 Virtual Private Cloud route table interface, and is used to control the routing of packets within and between subnets.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> routeTableId   -- the ID of the route table
 vpcId          -- The ID of the VPC the route table is in.
 routes         -- An array of VM::EC2::VPC::Route objects,
                   each describing a routing rule in the
                   table.
 associations   -- An array of VM::EC2::RouteTable::Association
                   objects, each describing the association 
                   between the route table and a subnet.
</pre>
<p>This class supports the VM::EC2 tagging interface. See VM::EC2::Generic for information.</p>
<p>In addition, this object supports the following convenience methods:</p>

<pre> vpc                            -- The VPC object for this route table.
 main                           -- Returns true if this is the VPC's current &quot;main&quot; 
                                   route table
 associate($subnet)             -- Associate the route table with a subnet ID or object.
 disassociate($subnet)          -- Disassociate the route table with a subnet ID or object.
 refresh                        -- Refreshes the object from its current state in EC2.
 create_route($dest=&gt;$target)   -- Create a route in the route table
 delete_route($dest)            -- Delete a route in the route table
 replace_route($dest=&gt;$target)  -- Replace a route in the route table
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the route table ID.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
