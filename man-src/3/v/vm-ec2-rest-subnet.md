---
title: "VM::EC2::REST::subnet(3)"
name: "vm-ec2-rest-subnet"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-subnet/"
description: "VM::EC2::REST::subnet"
---

<h2>NAME VM::EC2::REST::subnet - anage subnet objects and the routing among them</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods manage subnet objects and the routing among them. A VPC may have a single subnet or many, and routing rules determine whether the subnet has access to the internet (&quot;public&quot;), is entirely private, or is connected to a customer gateway device to form a Virtual Private Network (VPN) in which your home network's address space is extended into the Amazon VPC.</p>
<p>All instances in a VPC are located in one subnet or another. Subnets may be public or private, and are organized in a star topology with a logical router in the middle.</p>
<p>Although all these methods can be called from VM::EC2 objects, many are more conveniently called from the VM::EC2::VPC object family. This allows for steps that typically follow each other, such as creating a route table and associating it with a subnet, happen automatically. For example, this series of calls creates a VPC with a single subnet, creates an Internet gateway attached to the VPC, associates a new route table with the subnet and then creates a default route from the subnet to the Internet gateway.</p>

<pre> $vpc       = $ec2-&gt;create_vpc('10.0.0.0/16')     or die $ec2-&gt;error_str;
 $subnet1   = $vpc-&gt;create_subnet('10.0.0.0/24')  or die $vpc-&gt;error_str;
 $gateway   = $vpc-&gt;create_internet_gateway       or die $vpc-&gt;error_str;
 $routeTbl  = $subnet-&gt;create_route_table         or die $vpc-&gt;error_str;
 $routeTbl-&gt;create_route('0.0.0.0/0' =&gt; $gateway) or die $vpc-&gt;error_str;
</pre>
<p>Implemented: <br/> CreateSubnet <br/> DeleteSubnet <br/> DescribeSubnets</p>
<p>Unimplemented: <br/> (none)</p> <h3>$subnet = $ec2-&gt;create_subnet(-vpc_id=&gt;$id,-cidr_block=&gt;$block)</h3>
<p>This method creates a new subnet within the given VPC. Pass a VPC object or VPC ID, and a CIDR block string. If successful, the method will return a VM::EC2::VPC::Subnet object.</p>
<p>Required arguments:</p>

<pre> -vpc_id     A VPC ID or previously-created VM::EC2::VPC object.
 -cidr_block A CIDR block string in the form &quot;xx.xx.xx.xx/xx&quot;. The
             CIDR address must be within the CIDR block previously
             assigned to the VPC, and must not overlap other subnets
             in the VPC.
</pre>
<p>Optional arguments:</p>

<pre> -availability_zone  The availability zone for the instances launched
                     within this instance, either an availability zone
                     name, or a VM::EC2::AvailabilityZone object. If
                     this is not specified, then AWS chooses a zone for
                     you automatically.
</pre> <h3>$success = $ec2-&gt;delete_subnet($subnet_id)</h3> <h3>$success = $ec2-&gt;delete_subnet(-subnet_id=&gt;$id)</h3>
<p>This method deletes the indicated subnet. It may be called with a single argument consisting of the subnet ID, or a named argument form with the argument -subnet_id.</p> <h3>@subnets = $ec2-&gt;describe_subnets(@subnet_ids)</h3> <h3>@subnets = $ec2-&gt;describe_subnets(\%filters)</h3> <h3>@subnets = $ec2-&gt;describe_subnets(-subnet_id=&gt;$id, -filter =&gt; \%filters)</h3>
<p>This method returns a list of VM::EC2::VPC::Subnet objects. Called with no arguments, it returns all Subnets (not filtered by VPC Id). Pass a list of subnet IDs or a filter hashref in order to restrict the search.</p>
<p>Optional arguments:</p>

<pre> -subnet_id     Scalar or arrayref of subnet IDs.
 -filter        Hashref of filters.
</pre>
<p>Available filters are described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSubnets.html</p> <h3>$success = $ec2-&gt;modify_subnet_attribute(-subnet_id =&gt; $sub_id, -map_public_ip_on_launch =&gt; $boolean)</h3>
<p>Modifies a subnet attribute.</p>
<p>Required arguments:</p>

<pre> -subnet_id                 The ID of the subnet to modify.
 -map_public_ip_on_launch   Modifies the public IP addressing behavior for the
                            subnet. Specify true to indicate that instances
                            launched into the specified subnet should be
                            assigned a public IP address. If set to true, the
                            instance receives a public IP address only if the
                            instance is launched with a single, new network
                            interface with the device index of 0.
</pre>
<p>Returns true on success.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
