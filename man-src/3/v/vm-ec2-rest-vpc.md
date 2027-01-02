---
title: "VM::EC2::REST::vpc(3)"
name: "vm-ec2-rest-vpc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-vpc/"
description: "VM::EC2::REST::vpc"
---

<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>EC2 virtual private clouds (VPCs) provide facilities for creating tiered applications combining public and private subnetworks, and for extending your home/corporate network into the cloud.</p>
<p>Implemented: <br/> AcceptVpcPeeringConnection <br/> CreateVpc <br/> CreateVpcPeeringConnection <br/> DeleteVpc <br/> DeleteVpcPeeringConnection <br/> DescribeVpcPeeringConnections <br/> DescribeVpcs <br/> DescribeVpcAttribute <br/> ModifyVpcAttribute <br/> RejectVpcPeeringConnection</p>
<p>Unimplemented: <br/> (none)</p> <h3>$vpx = $ec2-&gt;accept_vpc_peering_connection(-vpc_peering_connection_id =&gt; $id)</h3> <h3>$vpx = $ec2-&gt;accept_vpc_peering_connection($id)</h3>
<p>Accepts a VPC peering connection request. To accept a request, the VPC peering connection must be in the pending-acceptance state, and the request must come from the owner of the peer VPC. Use describe_vpc_peering_connections(-filter =&gt; { 'status-code' =&gt; 'pending-acceptance' }) to view outstanding VPC peering connection requests.</p>
<p>Required arguments:</p>

<pre> -vpc_peering_connection_id    -- The ID of the VPC peering connection
</pre>
<p>Returns a VM::EC2::VPC::PeeringConnection object.</p> <h3>$vpc = $ec2-&gt;create_vpc(-cidr_block=&gt;$cidr,-instance_tenancy=&gt;$tenancy)</h3>
<p>Create a new VPC. This can be called with a single argument, in which case it is interpreted as the desired CIDR block, or</p>

<pre> $vpc = $ec2-&gt;$ec2-&gt;create_vpc('10.0.0.0/16') or die $ec2-&gt;error_str;
</pre>
<p>Or it can be called with named arguments.</p>
<p>Required arguments:</p>

<pre> -cidr_block         The Classless Internet Domain Routing address, in the
                     form xx.xx.xx.xx/xx. One or more subnets will be allocated
                     from within this block.
</pre>
<p>Optional arguments:</p>

<pre> -instance_tenancy   &quot;default&quot; or &quot;dedicated&quot;. The latter requests AWS to
                     launch all your instances in the VPC on single-tenant
                     hardware (at additional cost).
</pre>
<p>See http://docs.amazonwebservices.com/AmazonVPC/latest/UserGuide/VPC_Subnets.html for a description of the valid CIDRs that can be used with EC2.</p>
<p>On success, this method will return a new VM::EC2::VPC object. You can then use this object to create new subnets within the VPC:</p>

<pre> $vpc     = $ec2-&gt;create_vpc('10.0.0.0/16')    or die $ec2-&gt;error_str;
 $subnet1 = $vpc-&gt;create_subnet('10.0.0.0/24') or die $vpc-&gt;error_str;
 $subnet2 = $vpc-&gt;create_subnet('10.0.1.0/24') or die $vpc-&gt;error_str;
 $subnet3 = $vpc-&gt;create_subnet('10.0.2.0/24') or die $vpc-&gt;error_str;
</pre> <h3>$pcx = $ec2-&gt;create_vpc_peering_connection(-vpc_id =&gt; $vpc_id, -peer_vpc_id =&gt; $peer_id, -peer_owner_id =&gt; $owner_id)</h3>
<p>Requests a VPC peering connection between two VPCs: a requester VPC and a peer VPC with which to create the connection. The peer VPC can belong to another AWS account. The requester VPC and peer VPC must not have overlapping CIDR blocks.</p>
<p>The owner of the peer VPC must accept the peering request to activate the peering connection. The VPC peering connection request expires after seven days, after which it cannot be accepted or rejected.</p>
<p>Required arguments:</p>

<pre> -vpc_id           The ID of the requester VPC
 -peer_vpc_id      The ID of the VPC with which the peering connection is to be
                   made
</pre>
<p>Conditional arguments:</p>

<pre> -peer_owner_id    The AWS account ID of the owner of the peer VPC
                   Required if the peer VPC is not in the same account as the
                   requester VPC
</pre>
<p>Returns a VM::EC2::VPC::PeeringConnection object.</p> <h3>@vpc = $ec2-&gt;describe_vpcs(@vpc_ids)</h3> <h3>@vpc = $ec2-&gt;describe_vpcs(\%filter)</h3> <h3>@vpc = $ec2-&gt;describe_vpcs(-vpc_id=&gt;\@list,-filter=&gt;\%filter)</h3>
<p>Describe VPCs that you own and return a list of VM::EC2::VPC objects. Call with no arguments to return all VPCs, or provide a list of VPC IDs to return information on those only. You may also provide a filter list, or named argument forms.</p>
<p>Optional arguments:</p>

<pre> -vpc_id      A scalar or array ref containing the VPC IDs you want
              information on.
 -filter      A hashref of filters to apply to the query.
</pre>
<p>The filters you can use are described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVpcs.html</p> <h3>@vpx = $ec2-&gt;describe_vpc_peering_connections(@vpx_ids)</h3> <h3>@vpx = $ec2-&gt;describe_vpc_peering_connections(\%filter)</h3> <h3>@vpx = $ec2-&gt;describe_vpc_peering_connections(vpc_peering_connection_id=&gt;\@list,-filter=&gt;\%filter)</h3>
<p>Describes one or more of your VPC peering connections.</p>
<p>Optional arguments:</p>

<pre> -vpc_peering_connection_id    A scalar or array ref containing the VPC IDs you want
                               information on.
 -filter                       A hashref of filters to apply to the query.
</pre>
<p>The filters you can use are described at http://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVpcPeeringConnections.html</p>
<p>Returns a scalar or array of VM::EC2::VPC::PeeringConnection objects.</p> <h3>$success = $ec2-&gt;delete_vpc($vpc_id)</h3> <h3>$success = $ec2-&gt;delete_vpc(-vpc_id=&gt;$vpc_id)</h3>
<p>Delete the indicated VPC, returning true if successful.</p> <h3>$success = $ec2-&gt;delete_vpc_peering_connection(-vpc_peering_connection_id =&gt; $id)</h3> <h3>$success = $ec2-&gt;delete_vpc_peering_connection($id)</h3>
<p>Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the peer VPC can delete the VPC peering connection if it's in the 'active' state. The owner of the requester VPC can delete a VPC peering connection in the 'pending-acceptance' state.</p>
<p>Required arguments:</p>

<pre> -vpc_peering_connection_id    The ID of the VPC peering connection to delete
</pre>
<p>Returns true if the deletion was successful.</p> <h3>$attr = $ec2-&gt;describe_vpc_attribute(-vpc_id =&gt; $id, -attribute =&gt; $attr)</h3>
<p>Describes an attribute of the specified VPC.</p>
<p>Required arguments:</p>

<pre> -vpc_id                  The ID of the VPC.
 -attribute               The VPC attribute.
                          Valid values:
                          enableDnsSupport | enableDnsHostnames
</pre>
<p>Returns true if attribute is set.</p> <h3>$success = $ec2-&gt;modify_vpc_attribute(-vpc_id =&gt; $id, -enable_dns_support =&gt; $boolen, -enable_dns_hostnames =&gt; $boolean)</h3>
<p>Modify attributes of a VPC.</p>
<p>Required Arguments:</p>

<pre> -vpc_id                  The ID of the VPC.
</pre>
<p>One or more of the following arguments is required:</p>

<pre> -enable_dns_support      Specifies whether the DNS server provided
                          by Amazon is enabled for the VPC.
 -enable_dns_hostnames    Specifies whether DNS hostnames are provided
                          for the instances launched in this VPC. You
                          can only set this attribute to true if
                          -enable_dns_support is also true.
</pre>
<p>Returns true on success.</p> <h3>$success = $ec2-&gt;reject_vpc_peering_connection(-vpc_peering_connection_id =&gt; $id)</h3>
<p>Rejects a VPC peering connection request. The VPC peering connection must be in the 'pending-acceptance' state. Use describe_vpc_peering_connections(-filter =&gt; { 'status-code' =&gt; 'pending-acceptance' }) to view outstanding VPC peering connection requests.</p>
<p>Required arguments:</p>

<pre> -vpc_peering_connection_id    The ID of the VPC peering connection to delete
</pre>
<p>Returns true if the deletion was successful.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
