---
title: "VM::EC2::REST::vpn_gateway(3)"
name: "vm-ec2-rest-vpn_gateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-vpn_gateway/"
description: "VM::EC2::REST::vpn_gateway"
---

<h2>NAME VM::EC2::REST::vpn_gateway - Create and manage Virtual Private Network Gateways</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods create and manage Virtual Private Network Gateways (VGW).</p>
<p>Implemented: <br/> AttachVpnGateway <br/> CreateVpnGateway <br/> DeleteVpnGateway <br/> DescribeVpnGateways <br/> DisableVgwRoutePropagation <br/> EnableVgwRoutePropagation</p>
<p>Unimplemented: <br/> (none)</p> <h3>@gtwys = $ec2-&gt;describe_vpn_gateways(-vpn_gateway_id=&gt;\@ids, -filter =&gt;\%filters)</h3> <h3>@gtwys = $ec2-&gt;describe_vpn_gateways(@vpn_gateway_ids)</h3> <h3>@gtwys = $ec2-&gt;describe_vpn_gateways(%filters)</h3>
<p>Provides information on VPN gateways.</p>
<p>Return a series of VM::EC2::VPC::VpnGateway objects. When called with no arguments, returns all VPN gateways. Pass a list of VPN gateway IDs or use the assorted filters to restrict the search.</p>
<p>Optional parameters are:</p>

<pre> -vpn_gateway_id         ID of the gateway(s) to return information on. 
                         This can be a string scalar, or an arrayref.
 -filter                 Tags and other filters to apply.
</pre>
<p>The filter argument is a hashreference in which the keys are the filter names, and the values are the match strings. Some filters accept wildcards.</p>
<p>There are a number of filters, which are listed in full at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVpnGateways.html</p>
<p>Here is a alpha-sorted list of filter names: attachment.state, attachment.vpc-id, availability-zone, state, tag-key, tag-value, tag:key, type, vpn-gateway-id</p> <h3>$vpn_gateway = $ec2-&gt;create_vpn_gateway(-type=&gt;$type)</h3> <h3>$vpn_gateway = $ec2-&gt;create_vpn_gateway($type)</h3> <h3>$vpn_gateway = $ec2-&gt;create_vpn_gateway</h3>
<p>Creates a new virtual private gateway. A virtual private gateway is the VPC-side endpoint for a VPN connection. You can create a virtual private gateway before creating the VPC itself.</p>

<pre> -type switch is optional as there is only one type as of API 2012-06-15
</pre>
<p>Returns a VM::EC2::VPC::VpnGateway object on success</p> <h3>$success = $ec2-&gt;delete_vpn_gateway(-vpn_gateway_id=&gt;$id);</h3> <h3>$success = $ec2-&gt;delete_vpn_gateway($id);</h3>
<p>Deletes a virtual private gateway. Use this when a VPC and all its associated components are no longer needed. It is recommended that before deleting a virtual private gateway, detach it from the VPC and delete the VPN connection. Note that it is not necessary to delete the virtual private gateway if the VPN connection between the VPC and data center needs to be recreated.</p>
<p>Arguments:</p>

<pre> -vpn_gateway_id    -- The ID of the VPN gateway to delete.
</pre>
<p>Returns true on successful deletion</p> <h3>$state = $ec2-&gt;attach_vpn_gateway(-vpn_gateway_id=&gt;$vpn_gtwy_id, -vpc_id =&gt;$vpc_id)</h3>
<p>Attaches a virtual private gateway to a VPC.</p>
<p>Arguments:</p>

<pre> -vpc_id          -- The ID of the VPC to attach the VPN gateway to
 -vpn_gateway_id  -- The ID of the VPN gateway to attach
</pre>
<p>Returns the state of the attachment, one of: <br/> attaching | attached | detaching | detached</p> <h3>$success = $ec2-&gt;detach_vpn_gateway(-vpn_gateway_id=&gt;$vpn_gtwy_id, -vpc_id =&gt;$vpc_id)</h3>
<p>Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the virtual private gateway (any attachments to the virtual private gateway are also described).</p>
<p>You must wait for the attachment's state to switch to detached before you can delete the VPC or attach a different VPC to the virtual private gateway.</p>
<p>Arguments:</p>

<pre> -vpc_id          -- The ID of the VPC to detach the VPN gateway from
 -vpn_gateway_id  -- The ID of the VPN gateway to detach
</pre>
<p>Returns true on successful detachment.</p> <h3>$success = $ec2-&gt;enable_vgw_route_propagation(-route_table_id=&gt;$rt_id, -gateway_id =&gt;$gtwy_id)</h3>
<p>Enables a virtual private gateway (VGW) to propagate routes to the routing tables of an Amazon VPC.</p>
<p>Arguments:</p>

<pre> -route_table_id        -- The ID of the routing table.
 -gateway_id            -- The ID of the virtual private gateway.
</pre>
<p>Returns true on successful enablement.</p> <h3>$success = $ec2-&gt;disable_vgw_route_propagation(-route_table_id=&gt;$rt_id, -gateway_id =&gt;$gtwy_id)</h3>
<p>Disables a virtual private gateway (VGW) from propagating routes to the routing tables of an Amazon VPC.</p>
<p>Arguments:</p>

<pre> -route_table_id        -- The ID of the routing table.
 -gateway_id            -- The ID of the virtual private gateway.
</pre>
<p>Returns true on successful disablement.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;. Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc. Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
