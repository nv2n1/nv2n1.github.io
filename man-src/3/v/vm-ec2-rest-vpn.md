---
title: "VM::EC2::REST::vpn(3)"
name: "vm-ec2-rest-vpn"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-vpn/"
description: "VM::EC2::REST::vpn"
---

<h2>NAME VM::EC2::REST::vpn - create and manage the connections of VPN to Amazon VPC</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods create and manage the connections of Virtual Private Network (VPN) to Amazon Virtual Private Clouds (VPC).</p>
<p>Implemented: <br/> CreateVpnConnection <br/> CreateVpnConnectionRoute <br/> DeleteVpnConnection <br/> DeleteVpnConnectionRoute <br/> DescribeVpnConnections</p>
<p>Unimplemented: <br/> (none)</p> <h3>@vpn_connections = $ec2-&gt;describe_vpn_connections(-vpn_connection_id=&gt;\@ids, -filter=&gt;\%filters);</h3> <h3>@vpn_connections = $ec2-&gt;describe_vpn_connections(@vpn_connection_ids)</h3> <h3>@vpn_connections = $ec2-&gt;describe_vpn_connections(%filters);</h3>
<p>Gives information about VPN connections</p>
<p>Returns a series of VM::EC2::VPC::VpnConnection objects.</p>
<p>Optional parameters are:</p>

<pre> -vpn_connection_id      ID of the connection(s) to return information on. 
                         This can be a string scalar, or an arrayref.
 -filter                 Tags and other filters to apply.
</pre>
<p>The filter argument is a hashreference in which the keys are the filter names, and the values are the match strings. Some filters accept wildcards.</p>
<p>There are a number of filters, which are listed in full at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVpnConnections.html</p>
<p>Here is a alpha-sorted list of filter names: customer-gateway-configuration, customer-gateway-id, state, tag-key, tag-value, tag:key, type, vpn-connection-id, vpn-gateway-id</p> <h3>$vpn_connection = $ec2-&gt;create_vpn_connection(-type =&gt;$type, -customer_gateway_id=&gt;$gtwy_id, -vpn_gateway_id =&gt;$vpn_id)</h3>
<p>Creates a new VPN connection between an existing virtual private gateway and a VPN customer gateway. The only supported connection type is ipsec.1.</p>
<p>Required Arguments:</p>

<pre> -customer_gateway_id        -- The ID of the customer gateway
 -vpn_gateway_id             -- The ID of the VPN gateway
</pre>
<p>Optional arguments: <br/> -type -- Default is the only currently available option: <br/> ipsec.1 (API 2012-06-15)</p>

<pre> -options_static_routes_only -- Indicates whether or not the VPN connection
                                requires static routes. If you are creating a VPN
                                connection for a device that does not support
                                BGP, you must specify this value as true.
 -static_routes_only         -- Alias for -options_static_routes_only
</pre>
<p>Returns a VM::EC2::VPC::VpnConnection object.</p> <h3>$success = $ec2-&gt;delete_vpn_connection(-vpn_connection_id=&gt;$vpn_id)</h3> <h3>$success = $ec2-&gt;delete_vpn_connection($vpn_id)</h3>
<p>Deletes a VPN connection. Use this if you want to delete a VPC and all its associated components. Another reason to use this operation is if you believe the tunnel credentials for your VPN connection have been compromised. In that situation, you can delete the VPN connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway. If you create a new VPN connection, you must reconfigure the customer gateway using the new configuration information returned with the new VPN connection ID.</p>
<p>Arguments:</p>

<pre> -vpn_connection_id       -- The ID of the VPN connection to delete
</pre>
<p>Returns true on successful deletion.</p> <h3>$success = $ec2-&gt;create_vpn_connection_route(-destination_cidr_block=&gt;$cidr, -vpn_connection_id =&gt;$id)</h3>
<p>Creates a new static route associated with a VPN connection between an existing virtual private gateway and a VPN customer gateway. The static route allows traffic to be routed from the virtual private gateway to the VPN customer gateway.</p>
<p>Arguments:</p>

<pre> -destination_cidr_block     -- The CIDR block associated with the local subnet
                                 of the customer data center.
 -vpn_connection_id           -- The ID of the VPN connection.
</pre>
<p>Returns true on successsful creation.</p> <h3>$success = $ec2-&gt;delete_vpn_connection_route(-destination_cidr_block=&gt;$cidr, -vpn_connection_id =&gt;$id)</h3>
<p>Deletes a static route associated with a VPN connection between an existing virtual private gateway and a VPN customer gateway. The static route allows traffic to be routed from the virtual private gateway to the VPN customer gateway.</p>
<p>Arguments:</p>

<pre> -destination_cidr_block     -- The CIDR block associated with the local subnet
                                 of the customer data center.
 -vpn_connection_id           -- The ID of the VPN connection.
</pre>
<p>Returns true on successsful deletion.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;. Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc. Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
