---
title: "VM::EC2::VPC::RouteTable::Association(3)"
name: "vm-ec2-vpc-routetable-association"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-routetable-association/"
description: "VM::EC2::VPC::RouteTable::Association – The association between a route table and a subnet"
---

<p>VM::EC2::VPC::RouteTable::Association -- The association between a route table and a subnet</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2     = VM::EC2-&gt;new(...);
 my $table  = $ec2-&gt;describe_route_tables('rtb-123456');
 my @associations = $table-&gt;associations;
 foreach my $a (@associations) {
       print $a-&gt;routeTableAssociationId,"\n",
             $a-&gt;routeTableId,"\n",
             $a-&gt;subnetid,"\n",
             $a-&gt;main,"\n";
}</code></pre><h2>DESCRIPTION</h2>
<p>This object describes the association between a EC2 Virtual Private Cloud routing table and a particular subnet. The special &quot;main&quot; route table, which is assigned to newly-created subnets by default, is designated by an association that returns a true value for the <b>main()</b> method.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> routeTableAssociationId -- An identifier representing this association.
 routeTableId            -- The ID of the associated route table.
 subnetId                -- The ID of the associated subnet.
 main                    -- Returns true if the associated route table is 
                            the VPC's main table.
</pre>
<p>In addition, the following convenience methods are provided:</p>

<pre> route_table       -- Return the VM::EC2::VPC::RouteTable object.
 subnet            -- Return the VM::EC2::VPC::Subnet object.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the routeTableAssociationId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::VPC::RouteTable VM::EC2::VPC::Subnet</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
