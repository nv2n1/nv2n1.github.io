---
title: "VM::EC2::REST::route_table(3)"
name: "vm-ec2-rest-route_table"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-route_table/"
description: "VM::EC2::REST::route_table"
---

<h2>NAME VM::EC2::REST::route_table - Create and manipulate VPC route tables</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods allow you to create and manipulate VPC route tables.</p>
<p>Implemented: <br/> AssociateRouteTable <br/> CreateRoute <br/> CreateRouteTable <br/> DeleteRoute <br/> DeleteRouteTable <br/> DescribeRouteTables <br/> DisassociateRouteTable <br/> ReplaceRoute <br/> ReplaceRouteTableAssociation</p>
<p>Unimplemented: <br/> (none)</p> <h3>$table = $ec2-&gt;create_route_table($vpc_id)</h3> <h3>$table = $ec2-&gt;create_route_table(-vpc_id=&gt;$id)</h3>
<p>This method creates a new route table within the given VPC and returns a VM::EC2::VPC::RouteTable object. By default, every route table includes a local route that enables traffic to flow within the VPC. You may add additional routes using <b>create_route()</b>.</p>
<p>This method can be called using a single argument corresponding to VPC ID for the new route table, or with the named argument form.</p>
<p>Required arguments:</p>

<pre> -vpc_id     A VPC ID or previously-created VM::EC2::VPC object.
</pre> <h3>$success = $ec2-&gt;delete_route_table($route_table_id)</h3> <h3>$success = $ec2-&gt;delete_route_table(-route_table_id=&gt;$id)</h3>
<p>This method deletes the indicated route table and all the route entries within it. It may not be called on the main route table, or if the route table is currently associated with a subnet.</p>
<p>The method can be called with a single argument corresponding to the route table's ID, or using the named form with argument -route_table_id.</p> <h3>@tables = $ec2-&gt;describe_route_tables(@route_table_ids)</h3> <h3>@tables = $ec2-&gt;describe_route_tables(\%filters)</h3> <h3>@tables = $ec2-&gt;describe_route_tables(-route_table_id=&gt; \@ids, -filter =&gt; \%filters);</h3>
<p>This method describes all or some of the route tables available to you. You may use the filter to restrict the search to a particular type of route table using one of the filters described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeRouteTables.html.</p>
<p>Some of the commonly used filters are:</p>

<pre> vpc-id                  ID of the VPC the route table is in.
 association.subnet-id   ID of the subnet the route table is
                          associated with.
 route.state             State of the route, either 'active' or 'blackhole'
 tag:&lt;key&gt;               Value of a tag
</pre> <h3>$associationId = $ec2-&gt;associate_route_table($subnet_id =&gt; $route_table_id)</h3> <h3>$associationId = $ec2-&gt;associate_route_table(-subnet_id =&gt; $id, -route_table_id =&gt; $id)</h3>
<p>This method associates a route table with a subnet. Both objects must be in the same VPC. You may use either string IDs, or VM::EC2::VPC::RouteTable and VM::EC2::VPC::Subnet objects.</p>
<p>On success, an associationID is returned, which you may use to disassociate the route table from the subnet later. The association ID can also be found by searching through the VM::EC2::VPC::RouteTable object.</p>
<p>Required arguments:</p>

<pre> -subnet_id      The subnet ID or a VM::EC2::VPC::Subnet object.
 -route_table_id The route table ID or a VM::EC2::VPC::RouteTable object.
</pre>
<p>It may be more convenient to call the VM::EC2::VPC::Subnet-&gt;<b>associate_route_table()</b> or VM::EC2::VPC::RouteTable-&gt;<b>associate_subnet()</b> methods, which are front ends to this method.</p> <h3>$success = $ec2-&gt;dissociate_route_table($association_id)</h3> <h3>$success = $ec2-&gt;dissociate_route_table(-association_id =&gt; $id)</h3>
<p>This method disassociates a route table from a subnet. You must provide the association ID (either returned from <b>associate_route_table()</b> or found among the <b>associations()</b> of a RouteTable object). You may use the short single-argument form, or the longer named argument form with the required argument -association_id.</p>
<p>The method returns true on success.</p> <h3>$new_association = $ec2-&gt;replace_route_table_association($association_id=&gt;$route_table_id)</h3> <h3>$new_association = $ec2-&gt;replace_route_table_association(-association_id =&gt; $id, -route_table_id =&gt; $id)</h3>
<p>This method changes the route table associated with a given subnet. You must pass the replacement route table ID and the association ID. To replace the main route table, use its association ID and the ID of the route table you wish to replace it with.</p>
<p>On success, a new associationID is returned.</p>
<p>Required arguments:</p>

<pre> -association_id  The association ID
 -route_table_id   The route table ID or a M::EC2::VPC::RouteTable object.
</pre> <h3>$success = $ec2-&gt;create_route($route_table_id,$destination,$target)</h3> <h3>$success = $ec2-&gt;create_route(-route_table_id =&gt; $id, -destination_cidr_block =&gt; $block, -target=&gt;$target)</h3>
<p>This method creates a routing rule in a route table within a VPC. It takes three mandatory arguments consisting of the route table, the CIDR address block to match packet destinations against, and a target to route matching packets to. The target may be an internet gateway, a NAT instance, or a network interface ID.</p>
<p>Network packets are routed by matching their destination addresses against a CIDR block. For example, 0.0.0.0/0 matches all addresses, while 10.0.1.0/24 matches 10.0.1.* addresses. When a packet matches more than one rule, the most specific matching routing rule is chosen.</p>
<p>In the named argument form, the following arguments are recognized:</p>

<pre> -route_table_id    The ID of a route table, or a VM::EC2::VPC::RouteTable
                    object.
 -destination_cidr_block
                    The CIDR address block to match against packet destinations.
 -destination       A shorthand version of -destination_cidr_block.
 -target            The destination of matching packets. See below for valid
                    targets.
</pre>
<p>The -target value can be any one of the following:</p>

<pre> 1. A VM::EC2::VPC::InternetGateway object, or an internet gateway ID matching
    the regex /^igw-[0-9a-f]{8}$/
 2. A VM::EC2::Instance object, or an instance ID matching the regex
 /^i-[0-9a-f]{8}$/.
 3. A VM::EC2::NetworkInterface object, or a network interface ID
    matching the regex /^eni-[0-9a-f]{8}$/.
 4. A VM::EC2::VPC::PeeringConnection object, or a VPC peering connection ID
    matching the regex /^pcx-[0-9a-f]{8}$/.
</pre>
<p>On success, this method returns true.</p> <h3>$success = $ec2-&gt;delete_route($route_table_id,$destination_block)</h3>
<p>This method deletes a route in the specified routing table. The destination CIDR block is used to indicate which route to delete. On success, the method returns true.</p> <h3>$success = $ec2-&gt;replace_route($route_table_id,$destination,$target)</h3> <h3>$success = $ec2-&gt;replace_route(-route_table_id =&gt; $id, -destination_cidr_block =&gt; $block, -target=&gt;$target)</h3>
<p>This method replaces an existing routing rule in a route table within a VPC. It takes three mandatory arguments consisting of the route table, the CIDR address block to match packet destinations against, and a target to route matching packets to. The target may be an internet gateway, a NAT instance, or a network interface ID.</p>
<p>Network packets are routed by matching their destination addresses against a CIDR block. For example, 0.0.0.0/0 matches all addresses, while 10.0.1.0/24 matches 10.0.1.* addresses. When a packet matches more than one rule, the most specific matching routing rule is chosen.</p>
<p>In the named argument form, the following arguments are recognized:</p>

<pre> -route_table_id    The ID of a route table, or a VM::EC2::VPC::RouteTable
                    object.
 -destination_cidr_block
                    The CIDR address block to match against packet destinations.
 -destination       A shorthand version of -destination_cidr_block.
 -target            The destination of matching packets. See below for valid
                    targets.
</pre>
<p>The -target value can be any one of the following:</p>

<pre> 1. A VM::EC2::VPC::InternetGateway object, or an internet gateway ID matching
    the regex /^igw-[0-9a-f]{8}$/
 2. A VM::EC2::Instance object, or an instance ID matching the regex
 /^i-[0-9a-f]{8}$/.
 3. A VM::EC2::NetworkInterface object, or a network interface ID
    matching the regex /^eni-[0-9a-f]{8}$/.
 4. A VM::EC2::VPC::PeeringConnection object, or a VPC peering connection ID
    matching the regex /^pcx-[0-9a-f]{8}$/.
</pre>
<p>On success, this method returns true.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
